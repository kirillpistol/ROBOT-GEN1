"""Read-only validation of fixed fictional laboratory records."""

from math import isfinite

FIELDS = (
    ("sample_a", "Optical sample", "demo units"),
    ("sample_b", "Thermal sample", "demo units"),
    ("sample_c", "Reference sample", "demo units"),
)

CASES = ("complete", "missing", "invalid")


def sample_report(case: str) -> dict:
    """Compare fixed local fixtures without collecting or controlling hardware."""
    if case not in CASES:
        raise ValueError("Unknown demonstration case.")

    records = {"sample_a": 42.0, "sample_b": 18.5, "sample_c": 7.0}
    if case == "missing":
        del records["sample_b"]
    elif case == "invalid":
        records["sample_a"] = "invalid"

    rows = []
    for key, label, units in FIELDS:
        value = records.get(key)
        if key not in records:
            status = "missing"
        elif type(value) not in (int, float) or not isfinite(value):
            status = "invalid"
        else:
            status = "valid"
        rows.append({
            "label": label,
            "units": units,
            "value": value if status == "valid" else None,
            "status": status,
        })

    counts = {status: sum(row["status"] == status for row in rows)
              for status in ("valid", "missing", "invalid")}
    return {
        "mode": "synthetic_local_only",
        "case": case,
        "status": "complete" if counts["valid"] == len(rows) else "review_required",
        "counts": counts,
        "records": rows,
    }
