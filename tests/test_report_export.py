"""HTTP regression checks for the local JSON download interface."""
import threading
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

    def test_existing_sample_api(self):
        with self.get("/api/sample-demo?case=invalid") as response:
            self.assertIn(b'"mode": "synthetic_local_only"', response.read())

    def test_existing_startup_api(self):
        with self.get("/api/startup-demo?role=lab_assistant&case=missing") as response:
            self.assertIn(b'"status": "virtual_inventory_incomplete"', response.read())


if __name__ == "__main__":
    unittest.main()
