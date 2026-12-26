"""Inspect fixed fictional QA event recordings; no simulator or device connection."""
import argparse
import json

# These JSON strings describe software test-session events, not robot observations.
_START = '{"seq":1,"elapsed_ms":0,"event":"check_started"}'
_CHECK = '{"seq":2,"elapsed_ms":20,"event":"check_recorded"}'
_FINISH = '{"seq":3,"elapsed_ms":40,"event":"check_finished"}'


def _recording(*rows: str) -> str:
    return "[" + ",".join(rows) + "]"


_FIXTURES = {
    "complete": _recording(_START, _CHECK, _FINISH),
    "missing": _recording(_START, _FINISH),
    "duplicate": _recording(_START, _CHECK, _CHECK, _FINISH),
    "out_of_order": _recording(_START, _FINISH, _CHECK),
    "invalid": _recording(_START,
                          '{"seq":2,"elapsed_ms":true,"event":"check_recorded"}',
                          _FINISH),
    "truncated": _recording(_START, _CHECK),
    "malformed_json": "[" + _START + ",",
}
CASES = tuple(_FIXTURES)
_EVENTS = ("check_started", "check_recorded", "check_finished")


def recording_report(case: str) -> dict:
    """Return read-only quality findings for a named, bundled fixture."""
    if case not in CASES:
        raise ValueError("Unknown recording QA case.")
    issues = set()
    try:
        rows = json.loads(_FIXTURES[case])
    except json.JSONDecodeError:
        rows = []
        issues.add("malformed_json")

    seen = set()
    previous = None
    valid = 0
    for row in rows:
        if (type(row) is not dict or set(row) != {"seq", "elapsed_ms", "event"}
                or type(row["seq"]) is not int or row["seq"] not in (1, 2, 3)
                or type(row["elapsed_ms"]) is not int or row["elapsed_ms"] < 0
                or row["event"] != _EVENTS[row["seq"] - 1]):
            issues.add("invalid_record")
            continue
        seq, stamp = row["seq"], row["elapsed_ms"]
        valid += 1
        if seq in seen:
            issues.add("duplicate_sequence")
        if previous is not None and (seq < previous[0] or stamp < previous[1]):
            issues.add("out_of_order")
        seen.add(seq)
        previous = (seq, stamp)

    if seen != {1, 2, 3}:
        issues.add("missing_sequence")
    if 3 not in seen:
        issues.add("missing_finish")

    return {
        "schema_version": 1,
        "mode": "synthetic_local_only",
        "source": "bundled_qa_event_fixture",
        "case": case,
        "status": "complete" if not issues else "review_required",
        "row_count": len(rows),
        "valid_rows": valid,
        "issues": sorted(issues),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=(*CASES, "all"), default="all")
    args = parser.parse_args()
    reports = [recording_report(case) for case in
               (CASES if args.case == "all" else (args.case,))]
    print(json.dumps(reports, indent=2))


if __name__ == "__main__":
    main()
