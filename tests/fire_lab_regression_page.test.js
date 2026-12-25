"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

function setup() {
  const elements = new Map(), downloads = [];
  let failedRequest = false, blob;
  const report = {
    mode: "synthetic_local_only", kind: "fire_documentation_qa",
    application_version: "0.1.1", matrix_revision: "0.2",
    generated_at_utc: "2026-01-01T00:00:00.000+00:00",
    summary: {total: 2, passed: 1, failed: 1},
    results: [
      {case: "SC-001", expected: "paperwork_complete", actual: "paperwork_complete",
       checks: {fixture_identity: true, expected_status: true}, passed: true},
      {case: "SC-002", expected: "paperwork_incomplete", actual: "paperwork_complete",
       checks: {fixture_identity: true, expected_status: false}, passed: false},
    ]
  };
  function element() {
    return {
      disabled: false, textContent: "", children: [], events: {},
      replaceChildren() { this.children = []; },
      append(...children) { this.children.push(...children); },
      addEventListener(name, callback) { this.events[name] = callback; },
      click() { downloads.push(this.download); },
      remove() {}
    };
  }
  const doc = {
    getElementById(id) {
      if (!elements.has(id)) elements.set(id, element());
      return elements.get(id);
    },
    createElement: element,
    body: element()
  };
  const ctx = vm.createContext({
    document: doc, Blob,
    URL: {createObjectURL(value) { blob = value; return "blob:test"; }, revokeObjectURL() {}},
    setTimeout(callback) { callback(); },
    fetch: async url => {
      assert.equal(url, "/api/fire-docs-qa");
      return {ok: !failedRequest, json: async () => report};
    }
  });
  const html = fs.readFileSync(path.join(__dirname, "../web/fire-docs-qa.html"), "utf8");
  vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], ctx);
  return {get: doc.getElementById, report, downloads, getBlob: () => blob,
          fail: () => { failedRequest = true; }};
}

test("renders actual PASS and FAIL and downloads the unchanged report", async () => {
  const {get, report, downloads, getBlob} = setup();
  await get("run").events.click();
  assert.equal(get("passed").textContent, 1);
  assert.equal(get("failed").textContent, 1);
  assert.match(get("status").textContent, /failures found/);
  const rows = get("results").children;
  assert.equal(rows[0].children[4].textContent, "PASS");
  assert.equal(rows[1].children[4].textContent, "FAIL");
  get("download").events.click();
  assert.equal(downloads.length, 1);
  assert.match(downloads[0], /^gen1-fire-docs-qa-.*\.json$/);
  assert.deepEqual(JSON.parse(await getBlob().text()), report);
});

test("a failed request disables obsolete report download", async () => {
  const {get, fail, downloads} = setup();
  await get("run").events.click();
  assert.equal(get("download").disabled, false);
  fail();
  await get("run").events.click();
  assert.equal(get("download").disabled, true);
  assert.equal(get("results").children.length, 0);
  get("download").events.click();
  assert.equal(downloads.length, 0);
});
