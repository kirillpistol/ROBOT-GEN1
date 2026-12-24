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
  const entries = [
    {id: "demo-release", title: "Demonstration release", group: "Getting started"},
    {id: "fs-005", title: "Behavior rules", group: "Fire documentation drafts"},
  ];
  const ctx = vm.createContext({
    document: doc, URLSearchParams,
    fetch: async url => {
      requests.push(url);
      if (url === "/api/documents") return {ok: true, json: async () => entries};
      const id = new URLSearchParams(url.split("?")[1]).get("id");
      const entry = entries.find(e => e.id === id);
      return {ok: !fail && Boolean(entry), json: async () => ({
        ...entry, format: "markdown_text", text: "# " + entry.title + "\nLiteral <tag> content."
      })};
    }
  });
  const html = fs.readFileSync(path.join(__dirname, "../web/documentation.html"), "utf8");
  const ready = vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], ctx);
  return {get: doc.getElementById, ready, requests, fail: () => { fail = true; }};
}

test("catalog loads grouped documents and displays plain Markdown", async () => {
  const {get, ready, requests} = setup();
  await ready;
  assert.equal(get("document").children.length, 2);
  assert.deepEqual(requests, ["/api/documents", "/api/document?id=demo-release"]);
  assert.equal(get("title").textContent, "Demonstration release");
  assert.match(get("content").textContent, /Literal <tag> content/);
  assert.equal(get("open").disabled, false);
});

test("switching documents and failed loads clear prior content", async () => {
  const {get, ready, requests, fail} = setup();
  await ready;
  get("document").value = "fs-005";
  get("document").events.change();
  assert.equal(get("content").textContent, "Open the selected document.");
  await get("open").events.click();
  assert.equal(requests[2], "/api/document?id=fs-005");
  assert.equal(get("title").textContent, "Behavior rules");
  fail();
  await get("open").events.click();
  assert.equal(get("title").textContent, "Document preview");
  assert.equal(get("status").textContent, "Document unavailable.");
});
