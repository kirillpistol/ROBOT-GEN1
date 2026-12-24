import unittest
from gen1.startup import load_profile, training_report, ProfileError, SUPPORTED_ROLES

class TrainingProfilesTest(unittest.TestCase):
    def test_fire_documentation(self):
        profile = load_profile("fire_safety_assistant")
        self.assertIn("Fire safety", profile.title)
        self.assertEqual(len(profile.rules), 4)

    def test_all_complete(self):
        for role_id in SUPPORTED_ROLES:
            with self.subTest(role=role_id):
                self.assertEqual(training_report(role_id, "complete")["status"],
                                 "virtual_inventory_complete")

    def test_all_missing(self):
        for role_id in SUPPORTED_ROLES:
            with self.subTest(role=role_id):
                self.assertEqual(training_report(role_id, "missing")["status"],
                                 "virtual_inventory_incomplete")

    def test_invalid_case(self):
        with self.assertRaises(ProfileError):
            training_report("fire_safety_assistant", "unknown")

    def test_fire_profile_read_only(self):
        report = training_report("fire_safety_assistant", "complete")
        self.assertEqual(report["mode"], "synthetic_local_only")
        self.assertEqual(len(report["checklist"]), 3)

if __name__ == "__main__":
    unittest.main()
