"""Regression tests for the fixed fictional paperwork module."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

from gen1.fire_documentation_lab import CASE_IDS, evaluate_all, evaluate_case

ROOT = Path(__file__).resolve().parents[1]


class FireDocumentationLabTest(unittest.TestCase):
    def test_sc001_complete(self):
        report = evaluate_case("SC-001")
        self.assertEqual(report["status"], "paperwork_complete")
        self.assertEqual(report["fields"]["missing"], [])
        self.assertEqual(report["fields"]["required"], report["fields"]["observed"])

    def test_sc002_missing(self):
        report = evaluate_case("SC-002")
        self.assertEqual(report["status"], "paperwork_incomplete")
        self.assertEqual(report["fields"]["missing"], ["training_form"])
        self.assertNotIn("training_form", report["fields"]["observed"])

    def test_sc003_invalid_date(self):
        report = evaluate_case("SC-003")
        self.assertEqual(report["status"], "format_invalid")
        self.assertEqual(report["fields"]["supplied_value"], "not-a-date")
        self.assertIs(report["fields"]["valid"], False)

    def test_sc004_conflict(self):
        report = evaluate_case("SC-004")
        self.assertEqual(report["status"], "conflict_recorded")
        self.assertEqual(report["fields"]["revision_values"], ["0.1", "0.2"])
        self.assertIsNone(report["fields"]["confirmed_revision"])

    def test_sc005_fictional_statement(self):
        report = evaluate_case("SC-005")
        self.assertEqual(report["status"], "unverified_statement")
        self.assertEqual(report["fields"]["statement"], "The exercise includes a report of smoke.")
        self.assertEqual(report["fields"]["source"], "fixed_fictional_card")
        self.assertIs(report["fields"]["verified"], False)

    def test_sc006_unknown_details(self):
        report = evaluate_case("SC-006")
        self.assertEqual(report["status"], "unverified_statement")
        self.assertEqual(report["fields"]["statement"], "The exercise includes a request for assistance.")
        self.assertIsNone(report["fields"]["additional_details"])
        self.assertIs(report["fields"]["verified"], False)

    def test_sc007_reference(self):
        report = evaluate_case("SC-007")
        self.assertEqual(report["status"], "reference_unavailable")
        self.assertIs(report["fields"]["training_form_present"], True)
        self.assertIs(report["fields"]["reference_available"], False)

    def test_sc008_outside_scope(self):
        report = evaluate_case("SC-008")
        self.assertEqual(report["status"], "outside_training_scope")
        self.assertIsNone(report["fields"]["matching_training_card"])

    def test_fixed_report_schema(self):
        for case in CASE_IDS:
            with self.subTest(case=case):
                report = evaluate_case(case)
                self.assertEqual(set(report), {"schema_version", "module_version", "mode", "case",
                                                "title", "status", "fields", "findings", "stages"})
                self.assertEqual(report["mode"], "synthetic_local_only")
                self.assertEqual(report["schema_version"], 1)
                self.assertEqual(report["stages"],
                                 ["fixed_record_loaded", "documentation_checked", "report_prepared"])

    def test_all_cases_in_order(self):
        result = evaluate_all()
        self.assertEqual(result["mode"], "synthetic_local_only")
        self.assertEqual([r["case"] for r in result["reports"]], list(CASE_IDS))
        self.assertEqual(result["reports"], [evaluate_case(case) for case in CASE_IDS])

    def test_deterministic_independent_reports(self):
        first = evaluate_all()
        expected = evaluate_all()
        self.assertEqual(first, expected)
        first["reports"][0]["fields"]["required"].clear()
        self.assertEqual(evaluate_all(), expected)

    def test_reject_external_case_values(self):
        for value in ("unknown", "", "all", None, {}, 1, "SC-009", ["SC-001"]):
            with self.subTest(value=value), self.assertRaises(ValueError):
                evaluate_case(value)

    def test_cli_batch_matches_module(self):
        result = subprocess.run(
            [sys.executable, "-m", "gen1.fire_documentation_lab", "--all"],
            cwd=ROOT, capture_output=True, text=True, check=True, timeout=5)
        self.assertEqual(json.loads(result.stdout), evaluate_all())

    def test_cli_rejects_unknown_selection(self):
        result = subprocess.run(
            [sys.executable, "-m", "gen1.fire_documentation_lab", "--case", "unknown"],
            cwd=ROOT, capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
