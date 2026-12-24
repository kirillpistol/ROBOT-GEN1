"""GEN1 startup checklist. No hardware commands: virtual civil training inventory."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

PROFILE_DIR = Path(__file__).resolve().parents[1] / "profiles"
MAX_PROFILE_BYTES = 16384
# Closed catalog of inert virtual items. No runtime plug-ins.
CATALOG = {
    "sample_tray": "Training tray",
    "foam_cube": "Foam cube",
    "calibration_card": "Training calibration card",
    "label_sheet": "Label sheet",
    "notebook": "Notebook",
    "safety_notice": "Training safety notice",
    "incident_form": "Training incident report form",
}
SUPPORTED_ROLES = {
    "lab_assistant": {"sample_tray", "foam_cube", "calibration_card"},
    "inventory_assistant": {"label_sheet", "notebook", "sample_tray"},
    "fire_safety_assistant": {"safety_notice", "incident_form", "notebook"},
}
EXAMPLE_INVENTORY = {
    "sample_tray": 1, "foam_cube": 3, "calibration_card": 1,
    "label_sheet": 1, "notebook": 1, "safety_notice": 1, "incident_form": 1,
}

class ProfileError(ValueError):
    """Invalid virtual profile or inventory."""

def _unique_pairs(pairs: list[tuple]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ProfileError(f"Duplicate field: {key}")
        result[key] = value
    return result

def _text(value: Any, label: str, limit: int = 400) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ProfileError(f"Invalid field: {label}")
    if any(ord(c) < 32 for c in value):
        raise ProfileError(f"Invalid control character: {label}")
    return value.strip()

def _counts(value: Any, allowed: set[str], *, positive: bool) -> dict[str, int]:
    if not isinstance(value, dict) or set(value) - allowed:
        raise ProfileError("Unknown training items in the list.")
    for key, amount in value.items():
        if type(amount) is not int or not (int(positive) <= amount <= 100):
            raise ProfileError(f"Invalid quantity: {key}")
    return dict(value)

@dataclass(frozen=True)
class Profile:
    role_id: str
    title: str
    revision: str
    purpose: str
    rules: tuple[str, ...]
    required_items: tuple[tuple[str, int], ...]

    @classmethod
    def validate(cls, raw: Any) -> Profile:
        keys = {"schema_version", "role_id", "title", "revision", "purpose", "rules", "required_items"}
        if not isinstance(raw, dict) or set(raw) != keys:
            raise ProfileError("Profile does not conform to schema version 1.")
        if type(raw["schema_version"]) is not int or raw["schema_version"] != 1:
            raise ProfileError("Unsupported schema version.")
        role_id = _text(raw["role_id"], "role_id", 40)
        if role_id not in SUPPORTED_ROLES:
            raise ProfileError("Unsupported training role.")
        rules = raw["rules"]
        if not isinstance(rules, list) or not 1 <= len(rules) <= 30:
            raise ProfileError("A list of 1–30 text rules is required.")
        validated_rules = tuple(_text(rule, "rules") for rule in rules)
        if len(set(validated_rules)) != len(validated_rules):
            raise ProfileError("Rules must be unique.")
        required = _counts(raw["required_items"], SUPPORTED_ROLES[role_id], positive=True)
        if not required:
            raise ProfileError("Empty checklist.")
        return cls(role_id, _text(raw["title"], "title", 100),
                   _text(raw["revision"], "revision", 40),
                   _text(raw["purpose"], "purpose"), validated_rules,
                   tuple(sorted(required.items())))

def load_profile(role_id: str) -> Profile:
    """Load a checked JSON document from the fixed local profile directory."""
    if role_id not in SUPPORTED_ROLES:
        raise ProfileError("Unsupported training role.")
    with (PROFILE_DIR / f"{role_id}.json").open("rb") as f:
        data = f.read(MAX_PROFILE_BYTES + 1)
    if len(data) > MAX_PROFILE_BYTES:
        raise ProfileError("Profile document exceeds the size limit.")
    profile = Profile.validate(json.loads(data.decode("utf-8"), object_pairs_hook=_unique_pairs))
    if profile.role_id != role_id:
        raise ProfileError("Profile ID does not match the selected role.")
    return profile

def check_inventory(profile: Profile, inventory: Any) -> dict:
    """Compare virtual quantities, without invoking rules or hardware."""
    observed = _counts(inventory, set(CATALOG), positive=False)
    rows = []
    for key, expected in profile.required_items:
        actual = observed.get(key, 0)
        rows.append({"item": CATALOG[key], "required": expected, "observed": actual,
                     "missing": max(0, expected - actual)})
    complete = not any(row["missing"] for row in rows)
    return {
        "mode": "synthetic_local_only",
        "role": profile.title,
        "revision": profile.revision,
        "purpose": profile.purpose,
        "documentation_loaded": True,
        "rules_for_review": list(profile.rules),
        "checklist": rows,
        "status": "virtual_inventory_complete" if complete else "virtual_inventory_incomplete",
    }

def training_report(role_id: str, case: str) -> dict:
    if case not in {"complete", "missing"}:
        raise ProfileError("Unknown training case.")
    profile = load_profile(role_id)
    inventory = dict(EXAMPLE_INVENTORY)
    if case == "missing":
        missing_key = profile.required_items[0][0]
        inventory[missing_key] = 0
    return check_inventory(profile, inventory)

def main() -> int:
    parser = argparse.ArgumentParser(description="GEN1 virtual training inventory check")
    parser.add_argument("--role", choices=SUPPORTED_ROLES, default="lab_assistant")
    parser.add_argument("--case", choices=("complete", "missing"), default="complete")
    args = parser.parse_args()
    try:
        report = training_report(args.role, args.case)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["status"] == "virtual_inventory_complete" else 2
    except (OSError, ValueError) as error:
        print(json.dumps({"status": "profile_rejected", "error": str(error)}, ensure_ascii=False))
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
