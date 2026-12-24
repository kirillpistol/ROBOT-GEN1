"""Execute fixed fictional paperwork checks described by FS-006.

No external records, hardware interfaces, instruction interpretation or control
operations are supported.
"""
import argparse
import json
from datetime import date

CASE_IDS = tuple(f"SC-{number:03d}" for number in range(1, 9))


def _paperwork(case: str) -> tuple[str, str, dict, list[str]]:
    required = ("training_notice", "training_form")
    observed = required if case == "SC-001" else ("training_notice",)
    missing = [field for field in required if field not in observed]
    return (
        "Complete paperwork" if not missing else "Missing document",
        "paperwork_incomplete" if missing else "paperwork_complete",
        {"required": list(required), "observed": list(observed), "missing": missing},
        [f"Missing training document: {field}." for field in missing]
        or ["All expected fictional documents are present."],
    )


def _date_format() -> tuple[str, str, dict, list[str]]:
    value = "not-a-date"
    try:
        date.fromisoformat(value)
        valid = True
    except ValueError:
        valid = False
    return (
        "Invalid field format",
        "format_invalid" if not valid else "paperwork_complete",
        {"field": "review_date", "supplied_value": value, "valid": valid},
        ["Training date does not match the expected format."] if not valid else [],
    )


def _revision_check() -> tuple[str, str, dict, list[str]]:
    revisions = ["0.1", "0.2"]
    conflict = len(set(revisions)) > 1
    return (
        "Contradictory paperwork",
        "conflict_recorded" if conflict else "paperwork_complete",
        {"revision_values": revisions, "confirmed_revision": None},
        ["Conflicting fictional revision identifiers are retained."] if conflict else [],
    )


def _statement(case: str) -> tuple[str, str, dict, list[str]]:
    # These are literal exercise cards, not messages analyzed or classified.
    if case == "SC-005":
        title = "Fictional smoke-related statement"
        statement = "The exercise includes a report of smoke."
    else:
        title = "Fictional assistance-related statement"
        statement = "The exercise includes a request for assistance."
    return (
        title,
        "unverified_statement",
        {"statement": statement, "source": "fixed_fictional_card",
         "verified": False, "additional_details": None},
        ["Supplied fictional wording retained; no independent verification."],
    )


def _reference_check() -> tuple[str, str, dict, list[str]]:
    # Availability is a fixed fixture, not a network or device check.
    return (
        "Reference unavailable in offline exercise",
        "reference_unavailable",
        {"training_form_present": True, "reference_available": False},
        ["Reference verification remains incomplete."],
    )


def _scope_example() -> tuple[str, str, dict, list[str]]:
    return (
        "Undocumented example",
        "outside_training_scope",
        {"matching_training_card": None},
        ["No corresponding card is documented for this fictional example."],
    )


def evaluate_case(case: str) -> dict:
    """Return descriptive results for one of eight built-in training cards."""
    if type(case) is not str or case not in CASE_IDS:
        raise ValueError("Unknown fictional documentation case.")
    if case in ("SC-001", "SC-002"):
        title, status, fields, findings = _paperwork(case)
    elif case == "SC-003":
        title, status, fields, findings = _date_format()
    elif case == "SC-004":
        title, status, fields, findings = _revision_check()
    elif case in ("SC-005", "SC-006"):
        title, status, fields, findings = _statement(case)
    elif case == "SC-007":
        title, status, fields, findings = _reference_check()
    else:
        title, status, fields, findings = _scope_example()

    return {
        "schema_version": 1,
        "module_version": "0.1",
        "mode": "synthetic_local_only",
        "case": case,
        "title": title,
        "status": status,
        "fields": fields,
        "findings": findings,
        "stages": ["fixed_record_loaded", "documentation_checked", "report_prepared"],
    }


def evaluate_all() -> dict:
    """Evaluate every built-in card, without initiating any external operation."""
    return {
        "schema_version": 1,
        "module_version": "0.1",
        "mode": "synthetic_local_only",
        "reports": [evaluate_case(case) for case in CASE_IDS],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Fixed fictional documentation checks")
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--case", choices=CASE_IDS)
    selection.add_argument("--all", action="store_true")
    args = parser.parse_args()
    result = evaluate_all() if args.all else evaluate_case(args.case)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
