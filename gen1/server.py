"""Local role lab serving a small dashboard. Not a production backend."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from gen1.rolelab import DEFAULT_ROLE, ITEMS, Role, RoleError, evaluate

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
        if not self.valid_host():
            self.send_content(403, {"error": "Local demo host required"})
        elif self.path == "/":
            self.send_content(200, (ROOT / "web/index.html").read_bytes(), "text/html; charset=utf-8")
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
        print(f"GEN1 Role Lab — http://127.0.0.1:{PORT} (synthetic-only)")
        server.serve_forever()

if __name__ == "__main__":
    main()
