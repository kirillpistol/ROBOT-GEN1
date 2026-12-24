# Local training history

Version 0.0.7 records compact summaries of manually requested, successfully
returned fictional startup and sample checks. Initially displayed examples,
rejected requests and failed requests are not recorded.

Each entry contains schema version, application version, UTC recording time,
check type, fictional role ID (startup only), training case and result. The
full rules, checklist and diagnostic payload are not stored.

The history is limited to 100 newest entries in browser localStorage for the
same origin. Open http://127.0.0.1:8765/history to view, filter, refresh or
clear it. Changing browser, hostname (localhost vs 127.0.0.1), port or browser
profile may show a different history. Clearing browser data also removes it.
Writes from concurrent tabs are not transactionally merged. If storage is
unavailable or invalid, the review and JSON download remain available.

This is not a durable audit log, hardware telemetry store, synchronization
service or safety record. No external service or real data is involved.
