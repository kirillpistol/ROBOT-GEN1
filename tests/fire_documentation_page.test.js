"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

function setup() {
  const elements = new Map(), requests = [];
  let fail = false;
  function element() {
    return {
      value: "", disabled: false, textContent: "", children: [], events: {},
      replaceChildren() { this.children = []; },
      append(...children) { this.children.push(...children); },
      addEventListener(name, callback) { this.events[name] = callback; }
    };
  }
  const doc = {
    getElementById(id) {
      if (!elements.has(id)) elements.set(id, element());
      return elements.get(id);
    },
    createElement: element
  };
  doc.getElementById("case").value = "all";
  const sample = n => ({
    mode: "synthetic_local_only", case: "SC-00" + n, title: "Fictional example",
    status: "paperwork_complete"
  });
  const ctx = vm.createContext({
    document: doc, URLSearchParams,
    fetch: async url => {
      requests.push(url);
      const chosen = new URLSearchParams(url.split("?")[1]).get("case");
      return {
        ok: !fail,
        json: async () => chosen === "all"
          ? {mode: "synthetic_local_only", reports: Array.from({length: 8}, (_, i) => sample(i + 1))}
          : sample(Number(chosen.slice(-1)))
      };
    }
  });
  const html = fs.readFileSync(path.join(__dirname, "../web/fire-docs.html"), "utf8");
  vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], ctx);
  return {get: doc.getElementById, requests, fail: () => { fail = true; }};
}

test("all fictional reports render following an explicit check", async () => {
  const {get, requests} = setup();
  assert.equal(get("results").children.length, 0);
  await get("run").events.click();
  assert.equal(requests[0], "/api/fire-docs-demo?case=all");
  assert.equal(get("results").children.length, 8);
  assert.match(get("status").textContent, /Returned 8/);
  assert.equal(get("run").disabled, false);
});

test("changing a case or failing a request clears the prior display", async () => {
  const {get, requests, fail} = setup();
  await get("run").events.click();
  get("case").value = "SC-003";
  get("case").events.change();
  assert.equal(get("results").children.length, 0);
  await get("run").events.click();
  assert.equal(requests[1], "/api/fire-docs-demo?case=SC-003");
  assert.equal(get("results").children.length, 1);
  fail();
  await get("run").events.click();
  assert.equal(get("results").children.length, 0);
  assert.match(get("status").textContent, /Unable to evaluate/);
});
