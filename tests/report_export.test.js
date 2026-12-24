"use strict";

// Optional JavaScript checks using Node's built-in test runner.
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

function setup() {
  const calls = [];
  let blob;
  const link = {
    click() { calls.push("click"); },
    remove() { calls.push("remove"); }
  };
  const ctx = vm.createContext({
    Blob,
    URL: {
      createObjectURL(value) { blob = value; return "blob:local-test"; },
      revokeObjectURL(value) { calls.push(value); }
    },
    document: {
      createElement(tag) { assert.equal(tag, "a"); return link; },
      body: {append(value) { assert.equal(value, link); }}
    },
    setTimeout(callback) { callback(); }
  });
  const source = fs.readFileSync(path.join(__dirname, "../web/report-export.js"), "utf8");
  vm.runInContext(source, ctx);
  return {download: ctx.downloadTrainingReport, link, calls, getBlob: () => blob};
}

for (const [kind, selection, status] of [
  ["startup", {role: "lab_assistant", case: "complete"}, "virtual_inventory_complete"],
  ["startup", {role: "lab_assistant", case: "missing"}, "virtual_inventory_incomplete"],
  ["samples", {case: "complete"}, "complete"],
  ["samples", {case: "invalid"}, "review_required"]
]) {
  test(kind + ": " + status, async () => {
    const report = {mode: "synthetic_local_only", status, events: [{time: "2026-01-01T00:00:00Z"}]};
    const {download, link, calls, getBlob} = setup();
    download(kind, selection, report);
    const envelope = JSON.parse(await getBlob().text());
    assert.equal(envelope.schema_version, 1);
    assert.equal(envelope.application_version, "0.0.6");
    assert.equal(envelope.kind, kind);
    assert.ok(envelope.created_at_utc.endsWith("Z"));
    assert.deepEqual(envelope.selection, selection);
    assert.deepEqual(envelope.report, report);
    assert.equal(getBlob().type, "application/json");
    assert.match(link.download, /^gen1-(startup|samples)-[0-9TZ-]+\.json$/);
    assert.deepEqual(calls, ["click", "remove", "blob:local-test"]);
  });
}

test("rejected and non-training results cannot be downloaded", () => {
  const {download, calls} = setup();
  assert.throws(() => download("startup", {}, {mode: "synthetic_local_only", status: "training_check_rejected"}));
  assert.throws(() => download("samples", {}, {mode: "hardware", status: "complete"}));
  assert.throws(() => download("unknown", {}, {mode: "synthetic_local_only", status: "complete"}));
  assert.throws(() => download("samples", {}, null));
  assert.throws(() => download("startup", {}, {mode: "synthetic_local_only", status: "complete"}));
  assert.deepEqual(calls, []);
});
