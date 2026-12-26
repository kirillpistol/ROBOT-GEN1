"""Local role lab serving a small dashboard. Not a production backend."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from gen1.rolelab import DEFAULT_ROLE, ITEMS, Role, RoleError, evaluate
from gen1.startup import SUPPORTED_ROLES, load_profile
from gen1.diagnostics import diagnose_training_check
from gen1.sample_validation import sample_report
from gen1.fire_documentation_lab import evaluate_case, evaluate_all
from gen1.fire_lab_regression import run_regression
from gen1.document_library import document_catalog, read_document

PORT = 8765
MAX_BODY = 8192
ROOT = Path(__file__).resolve().parents[1]

class Handler(BaseHTTPRequestHandler):
    def send_content(self, code, payload, content_type="application/json"):
        data = payload if isinstance(payload, bytes) else json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def valid_host(self):
        return self.headers.get("Host") in {f"127.0.0.1:{PORT}", f"localhost:{PORT}"}

    def do_GET(self):
        # Shared chat links may append this exact tracking suffix to static pages.
        # Keep API request paths and their strict query checks unchanged.
        page_path = self.path.removesuffix("?utm_source=chatgpt.com")
        if not self.valid_host():
            self.send_content(403, {"error": "Local demo host required"})
        elif page_path == "/robot-status":
            self.send_content(200, (ROOT / "web/robot-status.html").read_bytes(),
                              "text/html; charset=utf-8")
        elif page_path == "/dashboard":
            self.send_content(200, (ROOT / "web/dashboard.html").read_bytes(),
                              "text/html; charset=utf-8")
        elif page_path == "/documentation":
            self.send_content(200, (ROOT / "web/documentation.html").read_bytes(),
                              "text/html; charset=utf-8")
        elif self.path == "/api/documents":
            self.send_content(200, document_catalog())
        elif urlsplit(self.path).path == "/api/document":
            try:
                query = parse_qs(urlsplit(self.path).query, strict_parsing=True)
                if set(query) != {"id"} or len(query["id"]) != 1:
                    raise ValueError("Invalid document selection")
                self.send_content(200, read_document(query["id"][0]))
            except ValueError:
                self.send_content(400, {"error": "Invalid document selection"})
            except OSError:
                self.send_content(404, {"error": "Bundled document unavailable"})
        elif page_path == "/":
            self.send_content(200, (ROOT / "web/index.html").read_bytes(), "text/html; charset=utf-8")
        elif page_path == "/startup":
            self.send_content(200, (ROOT / "web/startup.html").read_bytes(), "text/html; charset=utf-8")
        elif page_path == "/samples":
            self.send_content(200, (ROOT / "web/samples.html").read_bytes(),
                              "text/html; charset=utf-8")
        elif page_path == "/fire-docs-qa":
            self.send_content(200, (ROOT / "web/fire-docs-qa.html").read_bytes(),
                              "text/html; charset=utf-8")
        elif self.path == "/api/fire-docs-qa":
            self.send_content(200, run_regression())
        elif page_path == "/fire-docs":
            self.send_content(200, (ROOT / "web/fire-docs.html").read_bytes(),
                              "text/html; charset=utf-8")
        elif urlsplit(self.path).path == "/api/fire-docs-demo":
            try:
                query = parse_qs(urlsplit(self.path).query, strict_parsing=True)
                if set(query) != {"case"} or len(query["case"]) != 1:
                    raise ValueError("Invalid fictional documentation query")
                case = query["case"][0]
                self.send_content(200, evaluate_all() if case == "all" else evaluate_case(case))
            except ValueError:
                self.send_content(400, {"error": "Invalid fictional documentation case"})
        elif page_path == "/history":
            self.send_content(200, (ROOT / "web/history.html").read_bytes(),
                              "text/html; charset=utf-8")
        elif self.path == "/training-history.js":
            self.send_content(200, (ROOT / "web/training-history.js").read_bytes(),
                              "text/javascript; charset=utf-8")
        elif self.path == "/report-export.js":
            self.send_content(200, (ROOT / "web/report-export.js").read_bytes(),
                              "text/javascript; charset=utf-8")
        elif urlsplit(self.path).path == "/api/sample-demo":
            try:
                query = parse_qs(urlsplit(self.path).query, strict_parsing=True)
                if set(query) != {"case"} or len(query["case"]) != 1:
                    raise ValueError("Invalid sample query")
                self.send_content(200, sample_report(query["case"][0]))
            except ValueError:
                self.send_content(400, {"error": "Invalid demonstration case"})
        elif self.path == "/api/training-profiles":
            try:
                profiles = [load_profile(role_id) for role_id in sorted(SUPPORTED_ROLES)]
                self.send_content(200, [{"role_id": p.role_id, "title": p.title, "revision": p.revision}
                                       for p in profiles])
            except (OSError, ValueError):
                self.send_content(400, {"error": "A training profile could not be loaded"})
        elif urlsplit(self.path).path == "/api/startup-demo":
            try:
                query = parse_qs(urlsplit(self.path).query, strict_parsing=True)
                if set(query) != {"role", "case"} or any(len(v) != 1 for v in query.values()):
                    raise ValueError("Invalid training query")
                report = diagnose_training_check(query["role"][0], query["case"][0])
                code = 400 if report["status"] == "training_check_rejected" else 200
                self.send_content(code, report)
            except (OSError, ValueError):
                self.send_content(400, {"error": "Invalid training profile or case"})
        elif self.path == "/api/demo":
            self.send_content(200, {"role": DEFAULT_ROLE, "items": ITEMS, "mode": "synthetic-only"})
        else:
            self.send_content(404, {"error": "Not found"})

    def do_POST(self):
        if not self.valid_host() or self.headers.get("Origin") not in {f"http://127.0.0.1:{PORT}", f"http://localhost:{PORT}"}:
            self.send_content(403, {"error": "Local dashboard origin required"})
            return
        if self.path != "/api/evaluate":
            self.send_content(404, {"error": "Not found"})
            return
        try:
            if self.headers.get("Content-Type") != "application/json":
                raise ValueError("JSON request required")
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= MAX_BODY:
                raise ValueError("Invalid request size")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict) or set(data) != {"role", "operation", "review_checked"}:
                raise ValueError("Unexpected request schema")
            role = Role.load(data["role"])
            result = evaluate(role, data["operation"], review_checked=data["review_checked"])
            self.send_content(200, result)
        except (ValueError, RoleError, UnicodeDecodeError) as error:
            self.send_content(400, {"error": str(error)})

def main():
    with HTTPServer(("127.0.0.1", PORT), Handler) as server:
        print(f"GEN1 Role Lab — http://127.0.0.1:{PORT}/dashboard (synthetic-only)")
        server.serve_forever()

if __name__ == "__main__":
    main()
