"""Minimal standard-library backend for the LoopForge x WMA full-stack demo."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


def health():
    # Seeded gap: the health endpoint does not report a healthy service yet.
    return {"status": "unavailable"}


def route(path):
    if path == "/api/health":
        return health()
    if path == "/":
        return {"message": "LoopForge WMA demo backend"}
    return {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        payload = route(self.path)
        body = json.dumps(payload).encode()
        self.send_response(404 if "error" in payload else 200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
