"""Local HTTP server for ARA 1630 (127.0.0.1 only)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import AGENT, PORT, VERB, analyze, demo
from .web import PAGE_HTML


def make_server(port=PORT):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _json(self, status, obj):
            body = json.dumps(obj).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/":
                body = PAGE_HTML.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            elif self.path == "/api/health":
                self._json(200, {"ok": True, "agente": AGENT, "porta": PORT})
            elif self.path == "/api/demo":
                self._json(200, demo())
            else:
                self._json(404, {"error": "not found"})

        def do_POST(self):
            if self.path not in ("/api/" + VERB, "/api/analyze"):
                self._json(404, {"error": "not found"})
                return
            length = min(int(self.headers.get("Content-Length") or 0), 1_000_000)
            try:
                doc = json.loads(self.rfile.read(length) or b"{}")
                self._json(200, analyze(doc))
            except (ValueError, json.JSONDecodeError) as e:
                self._json(400, {"error": str(e)})

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve():
    print(f"ARA 1630 at http://127.0.0.1:{PORT}")
    make_server().serve_forever()
