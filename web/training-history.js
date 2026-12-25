"use strict";

const TRAINING_HISTORY_KEY = "gen1.training-history.v1";
const TRAINING_HISTORY_LIMIT = 100;
const TRAINING_HISTORY_ROLES = ["fire_safety_assistant", "inventory_assistant", "lab_assistant"];

function validTrainingHistoryEntry(entry) {
  if (!entry || typeof entry !== "object" || Array.isArray(entry) ||
      Object.keys(entry).length !== 7 ||
      entry.schema_version !== 1 || !["0.0.7", "0.0.8", "0.0.9", "0.1.0", "0.1.1", "0.1.2", "0.1.3", "0.1.4"].includes(entry.application_version) ||
      typeof entry.recorded_at_utc !== "string" ||
      !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$/.test(entry.recorded_at_utc) ||
      !Number.isFinite(Date.parse(entry.recorded_at_utc))) {
    return false;
  }
  if (entry.kind === "startup") {
    return TRAINING_HISTORY_ROLES.includes(entry.role) &&
      ((entry.case === "complete" && entry.status === "virtual_inventory_complete") ||
       (entry.case === "missing" && entry.status === "virtual_inventory_incomplete"));
  }
  return entry.kind === "samples" && entry.role === null &&
    ((entry.case === "complete" && entry.status === "complete") ||
     (["missing", "invalid"].includes(entry.case) && entry.status === "review_required"));
}

function readTrainingHistory(storage = localStorage) {
  const raw = storage.getItem(TRAINING_HISTORY_KEY);
  if (raw === null) return [];
  // Reject malformed data rather than silently discarding an existing history.
  if (raw.length > 65536) throw new Error("Training history exceeds its size limit.");
  const entries = JSON.parse(raw);
  if (!Array.isArray(entries) || entries.length > TRAINING_HISTORY_LIMIT ||
      !entries.every(validTrainingHistoryEntry)) {
    throw new Error("Invalid training history.");
  }
  return entries;
}

function recordTrainingHistory(kind, selection, report, storage = localStorage) {
  if (report?.mode !== "synthetic_local_only") {
    throw new Error("Only fictional training outcomes can be recorded.");
  }
  // Store a small fixed summary, not the document or raw report.
  const entry = {
    schema_version: 1,
    application_version: "0.1.4",
    recorded_at_utc: new Date().toISOString(),
    kind,
    role: kind === "startup" ? selection.role : null,
    case: selection.case,
    status: report.status
  };
  if (!validTrainingHistoryEntry(entry)) throw new Error("Invalid training outcome.");
  const entries = [entry, ...readTrainingHistory(storage)].slice(0, TRAINING_HISTORY_LIMIT);
  storage.setItem(TRAINING_HISTORY_KEY, JSON.stringify(entries));
  return entry;
}

function clearTrainingHistory(storage = localStorage) {
  storage.removeItem(TRAINING_HISTORY_KEY);
}
