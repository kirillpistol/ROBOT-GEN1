# Local training report exports

Version 0.0.6 adds an explicit JSON download to the startup and sample pages.

1. Open the local dashboard at http://127.0.0.1:8765/startup or /samples.
2. Select a fictional training case and run the review.
3. Select **Download JSON report**. The browser saves a JSON file using its download settings.

The file contains schema version 1, the application release, report kind, UTC export
timestamp, the selected training case (and role ID for startup), and the displayed
report. The original diagnostic event times are preserved. No new check is started
by the export button.

Incomplete fictional records can be exported for review. Changing the selection,
running a new check, or encountering a failed request invalidates the previous
export until another successful review completes.

There is no upload, external service, report import, or server-side report directory.
Version 0.0.7 adds a separate browser-only summary history; full reports are not stored there. Exported files contain only locally displayed training
data. They are demonstration results, not hardware readiness or safety certificates.

## Verification

Run the standard Python regression checks:

```bash
python -m unittest discover -s tests -v
```

With Node.js installed, the optional JavaScript checks verify the exported JSON
snapshot, file name, and rejection of unsupported reports using a simulated DOM:

```bash
node --test tests/report_export.test.js
```
