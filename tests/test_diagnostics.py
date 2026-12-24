import unittest
from unittest.mock import patch

from gen1.diagnostics import diagnose_training_check


class DiagnosticsTest(unittest.TestCase):
    def test_complete_run(self):
        report = diagnose_training_check("fire_safety_assistant", "complete")
        self.assertEqual(report["diagnostics"]["state"], "complete")
        self.assertEqual([x["stage"] for x in report["diagnostics"]["events"]],
                         ["requested", "validated", "complete"])
        self.assertEqual(report["mode"], "synthetic_local_only")

    def test_incomplete_run(self):
        report = diagnose_training_check("inventory_assistant", "missing")
        self.assertEqual(report["diagnostics"]["state"], "incomplete")
        self.assertEqual(report["diagnostics"]["events"][-1]["stage"], "incomplete")

    def test_rejected_role(self):
        report = diagnose_training_check("unknown", "complete")
        self.assertEqual(report["status"], "training_check_rejected")
        self.assertNotIn("checklist", report)
        self.assertEqual(report["diagnostics"]["state"], "rejected")

    def test_rejected_case(self):
        report = diagnose_training_check("lab_assistant", "unknown")
        self.assertEqual(report["diagnostics"]["state"], "rejected")

    def test_missing_document(self):
        with patch("gen1.diagnostics.training_report", side_effect=OSError("private path")):
            report = diagnose_training_check("lab_assistant", "complete")
        self.assertEqual(report["diagnostics"]["state"], "rejected")
        self.assertNotIn("private path", str(report))

    def test_independent_reports(self):
        first = diagnose_training_check("lab_assistant", "complete")
        second = diagnose_training_check("lab_assistant", "complete")
        self.assertIsNot(first["diagnostics"]["events"], second["diagnostics"]["events"])

    def test_events_have_utc_time(self):
        report = diagnose_training_check("lab_assistant", "complete")
        for event in report["diagnostics"]["events"]:
            self.assertTrue(event["time"].endswith("+00:00"))


if __name__ == "__main__":
    unittest.main()
