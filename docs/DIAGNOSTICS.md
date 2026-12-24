# Local training diagnostics

The v0.0.4 diagnostic module records one local virtual checklist review.

- requested: a demonstration check was requested.
- validated: the training document and fictional records were checked.
- complete: all expected fictional entries were present.
- incomplete: at least one fictional entry was missing.
- rejected: the requested profile or case could not be validated.

The report includes UTC timestamps and a short message for each event.
It describes the application check only; it is not a hardware state,
an operational permission, a readiness certificate or a safety controller.

The browser displays events for the current review. No durable event
store, physical monitoring or external service is connected.
