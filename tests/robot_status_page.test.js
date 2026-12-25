"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

function setup() {
  function node(dataset = {}) {
    return {dataset, attrs: {}, events: {}, style: {}, textContent: "",
      setAttribute(key, value) { this.attrs[key] = value; },
      addEventListener(name, callback) { this.events[name] = callback; }};
  }
  const caseButtons = ["baseline", "review", "unavailable"].map(value => node({case: value}));
  const components = ["compute", "power", "upper", "lower"];
  const componentButtons = [...components, ...components].map(value => node({component: value}));
  const mirroredParts = components.map(value => node({part: value}));
  const elements = new Map();
  const document = {
    querySelectorAll(selector) {
      return {"[data-case]": caseButtons, "[data-component]": componentButtons,
              "[data-part]": mirroredParts}[selector];
    },
    getElementById(id) {
      if (!elements.has(id)) elements.set(id, node());
      return elements.get(id);
    }
  };
  const ctx = vm.createContext({document,
    fetch() { throw new Error("Status screen must not make requests"); }});
  const html = fs.readFileSync(path.join(__dirname, "../web/robot-status.html"), "utf8");
  vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], ctx);
  return {get: document.getElementById, caseButtons, componentButtons, mirroredParts};
}

test("baseline status displays the fixed sample and marks the selected component", () => {
  const {get, caseButtons, componentButtons} = setup();
  assert.equal(get("charge").textContent, "78%");
  assert.equal(get("temperature").textContent, "34 °C");
  assert.equal(get("battery-fill").style.width, "78%");
  assert.equal(get("component-name").textContent, "Power");
  assert.equal(caseButtons[0].attrs["aria-pressed"], "true");
  assert.equal(componentButtons[1].attrs["aria-pressed"], "true");
});

test("review example updates both component diagram and details", () => {
  const {get, caseButtons, componentButtons, mirroredParts} = setup();
  caseButtons[1].events.click();
  componentButtons[2].events.click();
  assert.equal(get("charge").textContent, "42%");
  assert.equal(get("component-name").textContent, "Upper assembly");
  assert.equal(get("component-state").textContent, "Review required");
  assert.equal(componentButtons[2].dataset.state, "review");
  assert.equal(componentButtons[6].attrs["aria-pressed"], "true");
  assert.equal(mirroredParts[2].dataset.state, "review");
});

test("unavailable readings display missing values rather than fabricated zeros", () => {
  const {get, caseButtons, componentButtons} = setup();
  caseButtons[2].events.click();
  for (const id of ["charge", "temperature", "speed", "runtime"]) {
    assert.equal(get(id).textContent, "—");
  }
  assert.equal(get("component-state").textContent, "Unknown");
  assert.ok(componentButtons.every(button => button.dataset.state === "unknown"));
});

test("returning to baseline restores the fixed data without external requests", () => {
  const {get, caseButtons} = setup();
  caseButtons[2].events.click();
  caseButtons[0].events.click();
  assert.equal(get("speed").textContent, "0.6 m/s");
  assert.equal(get("runtime").textContent, "2 h 15 m");
});
