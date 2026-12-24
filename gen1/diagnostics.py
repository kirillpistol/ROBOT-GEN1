"""Diagnostic summaries for the local synthetic checklist application."""
from datetime import datetime, timezone

from gen1.startup import training_report


def _event(stage: str, message: str) -> dict[str, str]:
    return {
        "stage": stage,
        "message": message,
        "time": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
    }


def diagnose_training_check(role_id: str, case: str) -> dict:
    """Describe a single virtual check; never issue device commands."""
    events = [_event("requested", "Local training check requested.")]
    try:
        report = training_report(role_id, case)
    except (OSError, ValueError):
        events.append(_event("rejected", "Training profile or case could not be validated."))
        return {
            "status": "training_check_rejected",
            "mode": "synthetic_local_only",
            "diagnostics": {"state": "rejected", "events": events},
        }

    events.append(_event("validated", "Training documentation and fictional records checked."))
    complete = report["status"] == "virtual_inventory_complete"
    state = "complete" if complete else "incomplete"
    message = "Fictional checklist complete." if complete else "Missing fictional checklist entries."
    events.append(_event(state, message))
    return {**report, "diagnostics": {"state": state, "events": events}}
