"""Check the independent training documentation package."""
from pathlib import Path
import unittest

DOCS = Path(__file__).resolve().parents[1] / "docs" / "fire-safety"


class FireDocumentationTest(unittest.TestCase):
    def test_all_draft_documents_present(self):
        for filename in ("README.md", "DOCUMENT_REGISTER.md", "DOCUMENT_REVIEW.md",
                         "TRAINING_FORMS.md", "CHANGE_CONTROL.md"):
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


if __name__ == "__main__":
    unittest.main()
