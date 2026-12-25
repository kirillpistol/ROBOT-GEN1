"""Regression tests for the bundled documentation viewer."""
import unittest
from gen1 import __version__
from gen1.document_library import document_catalog, read_document


class DocumentLibraryTest(unittest.TestCase):
    def test_catalog_has_unique_ids(self):
        catalog = document_catalog()
        self.assertEqual(len(catalog), 47)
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

    def test_all_gress_documents_are_in_catalog(self):
        from gen1.document_library import DOCS_ROOT, DOCUMENTS
        expected = {str(path.relative_to(DOCS_ROOT)).replace(chr(92), "/")
                    for path in (DOCS_ROOT / "engineering").rglob("*.md")}
        registered = {filename for key, _, _, filename in DOCUMENTS
                      if key.startswith("gress-")}
        self.assertEqual(len(expected), 26)
        self.assertEqual(expected, registered)

    def test_gress_approval_and_evidence_are_distinct(self):
        approval = read_document("gress-approval")["text"]
        evidence = read_document("gress-qa-baseline")["text"]
        self.assertIn("APPROVED", approval)
        self.assertIn("96/96 PASS", evidence)
        self.assertIn("20/20 PASS", evidence)

    def test_greenvla_reference_is_documentation_only(self):
        result = read_document("greenvla-reference")
        self.assertIn("2a2439cc1fb8c5e7bb03b0e61aa91f1b32152d00", result["text"])
        self.assertIn("No model runtime", result["text"])
        self.assertEqual(result["format"], "markdown_text")

    def test_upstream_and_container_records(self):
        upstream = read_document("upstream-materials")["text"]
        container = read_document("container-qa")["text"]
        self.assertIn("2b56daef02d71b7a97ad14fab6e1df1210a2be43", upstream)
        self.assertIn("not itself a training dataset", upstream)
        self.assertIn("does not launch GreenSim", container)
        self.assertIn("Container execution is not yet verified", container)

    def test_release_matches_application_version(self):
        self.assertIn(f"release {__version__}", read_document("demo-release")["text"])

    def test_unknown_document_rejected(self):
        with self.assertRaises(ValueError):
            read_document("unknown")


if __name__ == "__main__":
    unittest.main()
