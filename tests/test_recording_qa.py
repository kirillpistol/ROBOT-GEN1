"""Regression checks for the fixed, offline QA event fixtures."""
import json
import subprocess
import sys
import unittest

from gen1.recording_qa import CASES, recording_report


class RecordingQATest(unittest.TestCase):
    def test_complete(self):
        report = recording_report("complete")
        self.assertEqual(report["status"], "complete")
        self.assertEqual(report["row_count"], 3)
        self.assertEqual(report["valid_rows"], 3)
        self.assertEqual(report["issues"], [])

    def test_missing(self):
        self.assertEqual(recording_report("missing")["issues"], ["missing_sequence"])

    def test_duplicate(self):
        self.assertEqual(recording_report("duplicate")["issues"], ["duplicate_sequence"])

    def test_out_of_order(self):
        self.assertEqual(recording_report("out_of_order")["issues"], ["out_of_order"])

    def test_invalid_type(self):
        self.assertEqual(recording_report("invalid")["issues"],
                         ["invalid_record", "missing_sequence"])

    def test_truncated(self):
        self.assertEqual(recording_report("truncated")["issues"],
                         ["missing_finish", "missing_sequence"])

    def test_malformed_json(self):
        self.assertIn("malformed_json", recording_report("malformed_json")["issues"])

    def test_source_and_status(self):
        for case in CASES:
            with self.subTest(case=case):
                report = recording_report(case)
                self.assertEqual(report["mode"], "synthetic_local_only")
                self.assertEqual(report["source"], "bundled_qa_event_fixture")
                self.assertEqual(report["status"],
                                 "complete" if case == "complete" else "review_required")

    def test_unknown_case(self):
        with self.assertRaises(ValueError):
            recording_report("external.json")

    def test_independent_results(self):
        report = recording_report("missing")
        report["issues"].clear()
        self.assertEqual(recording_report("missing")["issues"], ["missing_sequence"])

    def test_cli_all(self):
        proc = subprocess.run([sys.executable, "-m", "gen1.recording_qa", "--case", "all"],
                              check=True, capture_output=True, text=True)
        self.assertEqual([report["case"] for report in json.loads(proc.stdout)], list(CASES))


if __name__ == "__main__":
    unittest.main()
