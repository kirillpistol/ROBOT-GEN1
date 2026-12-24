"""Regression tests for the bundled documentation viewer."""
import unittest
from gen1 import __version__
from gen1.document_library import document_catalog, read_document


class DocumentLibraryTest(unittest.TestCase):
    def test_catalog_has_unique_ids(self):
        catalog = document_catalog()
        self.assertEqual(len(catalog), 17)
        self.assertEqual(len({entry["id"] for entry in catalog}), len(catalog))
        self.assertTrue(all(set(e) == {"id", "title", "group"} for e in catalog))

    def test_all_catalog_documents_are_readable_text(self):
        for entry in document_catalog():
            with self.subTest(document=entry["id"]):
                result = read_document(entry["id"])
                self.assertEqual(result["title"], entry["title"])
                self.assertEqual(result["format"], "markdown_text")
                self.assertTrue(result["text"].startswith("# "))
                self.assertTrue(result["text"].strip())

    def test_draft_documents_present(self):
        for i in range(8):
            with self.subTest(document=i):
                result = read_document(f"fs-{i:03d}")
                self.assertIn("Draft for human review", result["text"])

    def test_release_matches_application_version(self):
        self.assertIn(f"release {__version__}", read_document("demo-release")["text"])

    def test_unknown_document_rejected(self):
        with self.assertRaises(ValueError):
            read_document("unknown")


if __name__ == "__main__":
    unittest.main()
