"use strict";

// Export the successful, displayed fictional report without rerunning the check.
function downloadTrainingReport(kind, selection, report) {
  const statuses = kind === "startup"
    ? ["virtual_inventory_complete", "virtual_inventory_incomplete"]
    : kind === "samples" ? ["complete", "review_required"] : [];
  if (report?.mode !== "synthetic_local_only" || !statuses.includes(report.status)) {
    throw new Error("No validated training report to export.");
  }
  const timestamp = new Date().toISOString();
  const documentData = {
    schema_version: 1,
    application_version: "0.0.9",
    kind,
    created_at_utc: timestamp,
    selection,
    report
  };
  const blob = new Blob([JSON.stringify(documentData, null, 2) + "\n"], {
    type: "application/json"
  });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "gen1-" + kind + "-" + timestamp.replace(/[:.]/g, "-") + ".json";
  document.body.append(link);
  try {
    link.click();
  } finally {
    link.remove();
    // Give the browser time to consume the local object URL.
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
}
