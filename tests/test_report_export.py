"""HTTP regression checks for the local JSON download interface."""
import threading
import json
import unittest
from http.server import HTTPServer
from urllib.error import HTTPError
from urllib.request import urlopen
from unittest.mock import patch

from gen1 import server


class ReportExportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.http = HTTPServer(("127.0.0.1", 0), server.Handler)
        cls.port = cls.http.server_address[1]
        cls.port_patch = patch.object(server, "PORT", cls.port)
        cls.port_patch.start()
        cls.thread = threading.Thread(target=cls.http.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.http.shutdown()
        cls.http.server_close()
        cls.thread.join(timeout=3)
        cls.port_patch.stop()

    def get(self, path):
        return urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=3)

    def test_export_script(self):
        with self.get("/report-export.js") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.headers.get_content_type(), "text/javascript")
            self.assertIn(b"downloadTrainingReport", response.read())

    def test_startup_export_initially_disabled(self):
        with self.get("/startup") as response:
            page = response.read()
        self.assertIn(b'src="/report-export.js"', page)
        self.assertIn(b'id="export" disabled', page)

    def test_samples_export_initially_disabled(self):
        with self.get("/samples") as response:
            page = response.read()
        self.assertIn(b'src="/report-export.js"', page)
        self.assertIn(b'id="export" disabled', page)

    def test_no_server_report_directory(self):
        with self.assertRaises(HTTPError) as error:
            self.get("/reports")
        self.assertEqual(error.exception.code, 404)

    def test_history_page(self):
        with self.get("/history") as response:
            page = response.read()
        self.assertIn(b'src="/training-history.js"', page)
        self.assertIn(b'Last 100 manually requested', page)

    def test_history_script(self):
        with self.get("/training-history.js") as response:
            self.assertEqual(response.headers.get_content_type(), "text/javascript")
            self.assertIn(b"recordTrainingHistory", response.read())

    def test_history_links_on_training_pages(self):
        for url in ("/startup", "/samples"):
            with self.get(url) as response:
                self.assertIn(b'href="/history"', response.read())

    def test_fire_documentation_page(self):
        with self.get("/fire-docs") as response:
            self.assertIn(b"All eight cards", response.read())

    def test_fire_documentation_batch(self):
        with self.get("/api/fire-docs-demo?case=all") as response:
            report = json.load(response)
        self.assertEqual(len(report["reports"]), 8)
        self.assertEqual(report["reports"][0]["status"], "paperwork_complete")

    def test_fire_documentation_single(self):
        with self.get("/api/fire-docs-demo?case=SC-004") as response:
            report = json.load(response)
        self.assertEqual(report["status"], "conflict_recorded")

    def test_fire_documentation_rejects_invalid_query(self):
        for query in ("", "case=missing", "case=SC-001&case=SC-002",
                      "case=SC-001&extra=value", "case="):
            with self.subTest(query=query), self.assertRaises(HTTPError) as error:
                self.get("/api/fire-docs-demo?" + query)
            self.assertEqual(error.exception.code, 400)

    def test_fire_documentation_regression_page(self):
        with self.get("/fire-docs-qa") as response:
            self.assertIn(b"Run all tests", response.read())

    def test_fire_documentation_regression_report(self):
        with self.get("/api/fire-docs-qa") as response:
            report = json.load(response)
        self.assertEqual(report["summary"], {"total": 8, "passed": 8, "failed": 0})
        self.assertEqual(report["kind"], "fire_documentation_qa")

    def test_dashboard_links_to_existing_pages(self):
        with self.get("/dashboard") as response:
            page = response.read()
        for destination in ("/robot-status", "/", "/startup", "/samples", "/fire-docs",
                            "/fire-docs-qa", "/history", "/documentation"):
            with self.subTest(destination=destination):
                self.assertIn(f'href="{destination}"'.encode(), page)
                with self.get(destination) as response:
                    self.assertEqual(response.status, 200)

    def test_static_pages_accept_shared_link_suffix(self):
        for path in ("/", "/dashboard", "/startup", "/samples", "/robot-status",
                     "/fire-docs", "/fire-docs-qa", "/history", "/documentation"):
            with self.subTest(path=path):
                with self.get(path) as plain, self.get(path + "?utm_source=chatgpt.com") as tagged:
                    self.assertEqual(tagged.status, 200)
                    self.assertEqual(tagged.read(), plain.read())

    def test_shared_link_suffix_does_not_change_api_or_unknown_path(self):
        for path, code in (("/unknown?utm_source=chatgpt.com", 404),
                           ("/api/documents?utm_source=chatgpt.com", 404),
                           ("/api/document?id=fs-005&utm_source=chatgpt.com", 400),
                           ("/dashboard?unexpected=1", 404)):
            with self.subTest(path=path), self.assertRaises(HTTPError) as error:
                self.get(path)
            self.assertEqual(error.exception.code, code)

    def test_document_library_catalog(self):
        with self.get("/api/documents") as response:
            catalog = json.load(response)
        self.assertEqual(len(catalog), 47)
        self.assertIn("fs-005", [entry["id"] for entry in catalog])

    def test_document_library_preview(self):
        with self.get("/api/document?id=fs-005") as response:
            report = json.load(response)
        self.assertEqual(report["format"], "markdown_text")
        self.assertIn("Draft for human review", report["text"])

    def test_gress_document_is_read_only_text(self):
        with self.get("/api/document?id=gress-approval") as response:
            document = json.load(response)
        self.assertEqual(document["format"], "markdown_text")
        self.assertIn("APPROVED", document["text"])

    def test_document_library_rejects_unknown_selection(self):
        for query in ("", "id=unknown", "id=fs-005&id=fs-006", "id=fs-005&extra=value"):
            with self.subTest(query=query), self.assertRaises(HTTPError) as error:
                self.get("/api/document?" + query)
            self.assertEqual(error.exception.code, 400)

    def test_robot_status_page_has_source_label(self):
        with self.get("/robot-status") as response:
            page = response.read()
        self.assertIn(b"Robot Status", page)
        self.assertIn(b"Hardware disconnected", page)
        self.assertIn(b"Physical condition", page)

    def test_existing_sample_api(self):
        with self.get("/api/sample-demo?case=invalid") as response:
            self.assertIn(b'"mode": "synthetic_local_only"', response.read())

    def test_existing_startup_api(self):
        with self.get("/api/startup-demo?role=lab_assistant&case=missing") as response:
            self.assertIn(b'"status": "virtual_inventory_incomplete"', response.read())


if __name__ == "__main__":
    unittest.main()
