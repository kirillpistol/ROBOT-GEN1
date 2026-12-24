import unittest

from gen1.sample_validation import sample_report


class SampleValidationTest(unittest.TestCase):
    def test_complete_records(self):
        report = sample_report("complete")
        self.assertEqual(report["status"], "complete")
        self.assertEqual(report["counts"], {"valid": 3, "missing": 0, "invalid": 0})

    def test_missing_record(self):
        report = sample_report("missing")
        self.assertEqual(report["status"], "review_required")
        self.assertEqual(report["counts"]["missing"], 1)
        self.assertIsNone(report["records"][1]["value"])

    def test_invalid_record(self):
        report = sample_report("invalid")
        self.assertEqual(report["counts"]["invalid"], 1)
        self.assertIsNone(report["records"][0]["value"])

    def test_unknown_case(self):
        with self.assertRaises(ValueError):
            sample_report("unknown")

    def test_synthetic_mode(self):
        self.assertEqual(sample_report("complete")["mode"], "synthetic_local_only")

    def test_independent_results(self):
        first = sample_report("complete")
        first["records"][0]["value"] = None
        self.assertIsNotNone(sample_report("complete")["records"][0]["value"])


if __name__ == "__main__":
    unittest.main()
