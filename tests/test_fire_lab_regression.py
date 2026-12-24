"""Tests for the independent fixed-fixture QA runner."""
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest
from unittest.mock import patch

from gen1.fire_documentation_lab import evaluate_case
from gen1.fire_lab_regression import EXPECTED, run_regression, main

ROOT = Path(__file__).resolve().parents[1]


class FireLabRegressionTest(unittest.TestCase):
    def test_expectations_match_document_matrix(self):
        matrix = (ROOT / "docs/fire-safety/SCENARIO_REVIEW_MATRIX.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| ST-\d{3} \| (SC-\d{3}) \| [^|]+\| (\w+) \| Planned \|", matrix, re.MULTILINE)
        self.assertEqual(tuple(rows), EXPECTED)
        self.assertIn("Revision 0.2", matrix)

    def test_all_cases_pass(self):
        report = run_regression()
        self.assertEqual(report["summary"], {"total": 8, "passed": 8, "failed": 0})
        self.assertEqual(report["mode"], "synthetic_local_only")
        self.assertEqual(report["application_version"], "0.1.0")
        self.assertTrue(report["generated_at_utc"].endswith("+00:00"))
        for row in report["results"]:
            self.assertEqual(row["expected"], row["actual"])
            self.assertEqual(len(row["checks"]), 4)
            self.assertTrue(all(row["checks"].values()))
            self.assertTrue(row["passed"])

    def test_status_mismatch_fails_only_affected_case(self):
        def changed(case):
            result = evaluate_case(case)
            if case == "SC-002":
                result["status"] = "paperwork_complete"
            return result
        with patch("gen1.fire_lab_regression.evaluate_case", side_effect=changed):
            report = run_regression()
        self.assertEqual(report["summary"], {"total": 8, "passed": 7, "failed": 1})
        row = report["results"][1]
        self.assertFalse(row["checks"]["expected_status"])
        self.assertFalse(row["passed"])

    def test_wrong_report_mode_fails_schema(self):
        def changed(case):
            result = evaluate_case(case)
            if case == "SC-001":
                result["mode"] = "unsupported"
            return result
        with patch("gen1.fire_lab_regression.evaluate_case", side_effect=changed):
            row = run_regression()["results"][0]
        self.assertFalse(row["checks"]["report_schema"])
        self.assertFalse(row["passed"])

    def test_inconsistent_second_result_fails_repeatability(self):
        calls = {}
        def changed(case):
            calls[case] = calls.get(case, 0) + 1
            result = evaluate_case(case)
            if case == "SC-001" and calls[case] == 2:
                result["title"] = "Changed fictional title"
            return result
        with patch("gen1.fire_lab_regression.evaluate_case", side_effect=changed):
            report = run_regression()
        self.assertFalse(report["results"][0]["checks"]["repeatable_result"])
        self.assertEqual(report["summary"]["failed"], 1)

    def test_failed_evaluation_continues_remaining_cases(self):
        def changed(case):
            if case == "SC-003":
                raise RuntimeError("internal detail")
            return evaluate_case(case)
        with patch("gen1.fire_lab_regression.evaluate_case", side_effect=changed):
            report = run_regression()
        self.assertEqual(report["summary"]["failed"], 1)
        self.assertIsNone(report["results"][2]["actual"])
        self.assertNotIn("internal detail", json.dumps(report))
        self.assertTrue(report["results"][-1]["passed"])

    def test_cli_success(self):
        proc = subprocess.run([sys.executable, "-m", "gen1.fire_lab_regression"],
                              cwd=ROOT, capture_output=True, text=True, timeout=5)
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(json.loads(proc.stdout)["summary"]["passed"], 8)

    def test_cli_exit_code_on_failure(self):
        with patch("gen1.fire_lab_regression.run_regression",
                   return_value={"summary": {"failed": 1}}), patch("sys.argv", ["qa"]), patch("builtins.print"):
            self.assertEqual(main(), 1)


if __name__ == "__main__":
    unittest.main()
