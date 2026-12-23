import json
import unittest
from gen1.startup import (
    Profile, ProfileError, PROFILE_DIR, EXAMPLE_INVENTORY,
    load_profile, check_inventory, _unique_pairs,
)

class StartupTest(unittest.TestCase):
    def setUp(self):
        self.raw = json.loads((PROFILE_DIR / "lab_assistant.json").read_text(encoding="utf-8"))
        self.profile = load_profile("lab_assistant")

    def test_load_document(self):
        self.assertEqual(self.profile.role_id, "lab_assistant")
        self.assertEqual(len(self.profile.rules), 3)

    def test_complete(self):
        report = check_inventory(self.profile, EXAMPLE_INVENTORY)
        self.assertEqual(report["status"], "virtual_inventory_complete")
        self.assertEqual(report["mode"], "synthetic_local_only")

    def test_missing(self):
        result = check_inventory(self.profile, {"sample_tray": 1, "foam_cube": 1})
        self.assertEqual(result["status"], "virtual_inventory_incomplete")
        self.assertEqual(sum(row["missing"] for row in result["checklist"]), 3)

    def test_second_role(self):
        profile = load_profile("inventory_assistant")
        self.assertEqual(check_inventory(profile, EXAMPLE_INVENTORY)["status"], "virtual_inventory_complete")

    def test_unknown_profile(self):
        with self.assertRaises(ProfileError):
            load_profile("../other")

    def test_unknown_item(self):
        with self.assertRaises(ProfileError):
            Profile.validate({**self.raw, "required_items": {"unknown-item": 1}})

    def test_other_role_item(self):
        with self.assertRaises(ProfileError):
            Profile.validate({**self.raw, "required_items": {"notebook": 1}})

    def test_invalid_quantity(self):
        with self.assertRaises(ProfileError):
            Profile.validate({**self.raw, "required_items": {"foam_cube": -1}})

    def test_bool_quantity(self):
        with self.assertRaises(ProfileError):
            check_inventory(self.profile, {"foam_cube": True})

    def test_empty_rules(self):
        with self.assertRaises(ProfileError):
            Profile.validate({**self.raw, "rules": []})

    def test_schema_version(self):
        with self.assertRaises(ProfileError):
            Profile.validate({**self.raw, "schema_version": 2})

    def test_extra_field(self):
        with self.assertRaises(ProfileError):
            Profile.validate({**self.raw, "extra": "test"})

    def test_duplicate_fields(self):
        with self.assertRaises(ProfileError):
            json.loads('{"key":1,"key":2}', object_pairs_hook=_unique_pairs)

    def test_rules_are_display_text_only(self):
        report = check_inventory(self.profile, EXAMPLE_INVENTORY)
        self.assertEqual(report["rules_for_review"], self.raw["rules"])

    def test_rules_change_does_not_change_operation(self):
        profile = Profile.validate({**self.raw, "rules": ["Training note"]})
        a = check_inventory(self.profile, EXAMPLE_INVENTORY)
        b = check_inventory(profile, EXAMPLE_INVENTORY)
        self.assertEqual(a["checklist"], b["checklist"])

if __name__ == "__main__":
    unittest.main()
