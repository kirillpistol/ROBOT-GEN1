"""Compare the fixed fictional paperwork fixtures with the FS-007 test matrix."""
import argparse
import json
from datetime import datetime, timezone

from gen1 import __version__
from gen1.fire_documentation_lab import evaluate_case

# Independent expected values from FS-007, revision 0.2.
EXPECTED = (
    ("SC-001", "paperwork_complete"),
    ("SC-002", "paperwork_incomplete"),
    ("SC-003", "format_invalid"),
    ("SC-004", "conflict_recorded"),
    ("SC-005", "unverified_statement"),
    ("SC-006", "unverified_statement"),
    ("SC-007", "reference_unavailable"),
    ("SC-008", "outside_training_scope"),
)
KNOWN_STATUSES = frozenset(status for _, status in EXPECTED)
REPORT_FIELDS = frozenset({
    "schema_version", "module_version", "mode", "case", "title",
    "status", "fields", "findings", "stages",
})


def _check_fixture(case: str, expected: str) -> dict:
    checks = {
        "fixture_identity": False,
        "report_schema": False,
        "expected_status": False,
        "repeatable_result": False,
    }
    actual = None
    try:
        report = evaluate_case(case)
        if isinstance(report, dict):
            status = report.get("status")
            if isinstance(status, str) and status in KNOWN_STATUSES:
                actual = status
            checks["fixture_identity"] = report.get("case") == case
            checks["report_schema"] = (
                set(report) == REPORT_FIELDS
                and type(report.get("schema_version")) is int
                and report["schema_version"] == 1
                and report.get("module_version") == "0.1"
                and report.get("mode") == "synthetic_local_only"
                and isinstance(report.get("fields"), dict)
                and isinstance(report.get("title"), str)
                and isinstance(report.get("findings"), list)
                and all(isinstance(item, str) for item in report["findings"])
                and report.get("stages") == [
                    "fixed_record_loaded", "documentation_checked", "report_prepared"
                ]
            )
            checks["expected_status"] = actual == expected
            checks["repeatable_result"] = report == evaluate_case(case)
    except Exception:
        # Keep implementation failure details out of the public QA report.
        checks["repeatable_result"] = False
    return {
        "case": case,
        "expected": expected,
        "actual": actual,
        "checks": checks,
        "passed": all(checks.values()),
    }


def run_regression() -> dict:
    """Execute only the built-in documentation regression suite."""
    results = [_check_fixture(case, expected) for case, expected in EXPECTED]
    passed = sum(row["passed"] for row in results)
    return {
        "schema_version": 1,
        "application_version": __version__,
        "matrix_revision": "0.2",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
        "mode": "synthetic_local_only",
        "kind": "fire_documentation_qa",
        "summary": {"total": len(results), "passed": passed, "failed": len(results) - passed},
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run fixed fictional paperwork regression")
    parser.parse_args()
    report = run_regression()
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["summary"]["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
