"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

function setup() {
  const values = new Map();
  const storage = {
    getItem: key => values.has(key) ? values.get(key) : null,
    setItem: (key, value) => values.set(key, value),
    removeItem: key => values.delete(key)
  };
  const ctx = vm.createContext({localStorage: storage});
  vm.runInContext(fs.readFileSync(path.join(__dirname, "../web/training-history.js"), "utf8"), ctx);
  return {storage, read: ctx.readTrainingHistory, record: ctx.recordTrainingHistory,
          clear: ctx.clearTrainingHistory, key: "gen1.training-history.v1"};
}

const complete = {mode: "synthetic_local_only", status: "complete"};
const missing = {mode: "synthetic_local_only", status: "virtual_inventory_incomplete"};

test("empty local history", () => {
  const {read} = setup();
  assert.equal(read().length, 0);
});

test("stores only fixed summary fields and keeps newest entry first", () => {
  const {record, read} = setup();
  record("startup", {role: "lab_assistant", case: "missing"}, {...missing, rules_for_review: ["draft"]});
  record("samples", {case: "complete"}, {...complete, records: [{value: 42}]});
  const entries = read();
  assert.equal(entries.length, 2);
  assert.equal(entries[0].kind, "samples");
  assert.equal(entries[0].role, null);
  assert.equal(entries[1].role, "lab_assistant");
  assert.equal(entries[1].status, "virtual_inventory_incomplete");
  assert.equal(entries[1].application_version, "0.1.4");
  assert.ok(entries[0].recorded_at_utc.endsWith("Z"));
  assert.equal(Object.keys(entries[0]).length, 7);
  assert.ok(!("records" in entries[0]) && !("rules_for_review" in entries[1]));
});

test("limited to 100 newest entries", () => {
  const {record, read} = setup();
  record("startup", {role: "lab_assistant", case: "missing"}, missing);
  for (let i = 0; i < 100; i++) record("samples", {case: "complete"}, complete);
  assert.equal(read().length, 100);
  assert.ok(read().every(entry => entry.kind === "samples"));
});

test("invalid arguments and unsupported outcomes are rejected without writes", () => {
  const {record, read} = setup();
  assert.throws(() => record("samples", {case: "missing"}, complete));
  assert.throws(() => record("startup", {role: "unknown", case: "missing"}, missing));
  assert.throws(() => record("samples", {case: "complete"}, {...complete, mode: "hardware"}));
  assert.throws(() => record("startup", {role: "lab_assistant", case: "missing"},
    {...missing, status: "training_check_rejected"}));
  assert.equal(read().length, 0);
});

test("malformed history is not overwritten", () => {
  const {record, read, storage, key} = setup();
  for (const raw of ["{", "{}", '[{"status":"complete"}]', "x".repeat(65537)]) {
    storage.setItem(key, raw);
    assert.throws(() => read());
    assert.throws(() => record("samples", {case: "complete"}, complete));
    assert.equal(storage.getItem(key), raw);
  }
});

test("clear removes only the training history key", () => {
  const {record, read, clear, storage} = setup();
  storage.setItem("other", "preserve");
  record("samples", {case: "complete"}, complete);
  clear();
  assert.equal(read().length, 0);
  assert.equal(storage.getItem("other"), "preserve");
});

test("storage failure is surfaced to the caller", () => {
  const {record} = setup();
  const failing = {getItem: () => null, setItem: () => { throw new Error("quota"); }};
  assert.throws(() => record("samples", {case: "complete"}, complete, failing));
});

test("samples page records manual reviews, not its initial example or a failed request", async () => {
  const values = new Map(), elements = new Map();
  function element() {
    return {
      value: "", disabled: false, textContent: "", children: [], events: {},
      replaceChildren() { this.children = []; },
      append(child) { this.children.push(child); },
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
  doc.getElementById("case").value = "complete";
  let fail = false;
  const ctx = vm.createContext({
    document: doc,
    URLSearchParams,
    localStorage: {
      getItem: key => values.get(key) ?? null,
      setItem: (key, value) => values.set(key, value)
    },
    fetch: async () => ({
      ok: !fail,
      json: async () => ({
        ...complete, counts: {valid: 3, missing: 0, invalid: 0}, records: []
      })
    })
  });
  const dir = path.join(__dirname, "../web");
  vm.runInContext(fs.readFileSync(path.join(dir, "training-history.js"), "utf8"), ctx);
  const html = fs.readFileSync(path.join(dir, "samples.html"), "utf8");
  await vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], ctx);
  assert.equal(ctx.readTrainingHistory().length, 0);
  assert.equal(doc.getElementById("export").disabled, false);
  await doc.getElementById("review").events.click();
  assert.equal(ctx.readTrainingHistory().length, 1);
  assert.match(doc.getElementById("export-status").textContent, /summary saved/);
  fail = true;
  await doc.getElementById("review").events.click();
  assert.equal(ctx.readTrainingHistory().length, 1);
  assert.equal(doc.getElementById("export").disabled, true);
});

test("prior v0.0.7 through v0.1.3 entries remain readable after update", () => {
  const {record, read, storage, key} = setup();
  const saved = record("samples", {case: "complete"}, complete);
  storage.setItem(key, JSON.stringify([{...saved, application_version: "0.1.3"}, {...saved, application_version: "0.1.2"}, {...saved, application_version: "0.1.1"}, {...saved, application_version: "0.1.0"}, {...saved, application_version: "0.0.9"}, {...saved, application_version: "0.0.8"}, {...saved, application_version: "0.0.7"}]));
  assert.equal(read()[0].application_version, "0.1.3");
  record("samples", {case: "complete"}, complete);
  assert.deepEqual(Array.from(read(), entry => entry.application_version), ["0.1.4", "0.1.3", "0.1.2", "0.1.1", "0.1.0", "0.0.9", "0.0.8", "0.0.7"]);
});
