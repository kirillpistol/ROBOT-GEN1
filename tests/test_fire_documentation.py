"""Check the independent training documentation package."""
from pathlib import Path
import unittest
import re

DOCS = Path(__file__).resolve().parents[1] / "docs" / "fire-safety"


class FireDocumentationTest(unittest.TestCase):
    def test_all_draft_documents_present(self):
        for filename in ("README.md", "DOCUMENT_REGISTER.md", "DOCUMENT_REVIEW.md",
                         "TRAINING_FORMS.md", "CHANGE_CONTROL.md", "BEHAVIOR_RULES.md",
                         "SITUATION_CARDS.md", "SCENARIO_REVIEW_MATRIX.md"):
            with self.subTest(filename=filename):
                self.assertIn("Draft for human review", (DOCS / filename).read_text(encoding="utf-8"))

    def test_separate_from_runtime(self):
        text = (DOCS / "README.md").read_text(encoding="utf-8")
        self.assertIn("not interpreted as executable rules", text)
        self.assertIn("No compliance", text)

    def test_register_does_not_claim_verified_requirements(self):
        text = (DOCS / "DOCUMENT_REGISTER.md").read_text(encoding="utf-8")
        self.assertIn("No external standard or legal", text)
        self.assertIn("Not reviewed", text)

    def test_situation_cards_traceable_to_rulebook(self):
        rules = (DOCS / "BEHAVIOR_RULES.md").read_text(encoding="utf-8")
        cards = (DOCS / "SITUATION_CARDS.md").read_text(encoding="utf-8")
        defined = set(re.findall(r"^\| (BR-\d{3}) \|", rules, re.MULTILINE))
        referenced = set(re.findall(r"BR-\d{3}", cards))
        self.assertEqual(len(defined), 10)
        self.assertEqual(referenced, defined)

    def test_each_situation_has_planned_review(self):
        cards = (DOCS / "SITUATION_CARDS.md").read_text(encoding="utf-8")
        matrix = (DOCS / "SCENARIO_REVIEW_MATRIX.md").read_text(encoding="utf-8")
        defined = set(re.findall(r"^## (SC-\d{3})", cards, re.MULTILINE))
        tested = set(re.findall(r"^\| ST-\d{3} \| (SC-\d{3}) \|", matrix, re.MULTILINE))
        self.assertEqual(len(defined), 8)
        self.assertEqual(defined, tested)
        self.assertEqual(matrix.count("| Planned |"), 8)


if __name__ == "__main__":
    unittest.main()
