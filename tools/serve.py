#!/usr/bin/env python3
"""Static server for the game + a POST /shot/<name>.png sink.

Screenshotting through the browser extension needs the Chrome window focused;
this lets the page hand its canvas straight back to disk instead.
"""
import os, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.join(ROOT, "shots")


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def do_POST(self):
        if not self.path.startswith("/shot/"):
            self.send_error(404)
            return
        name = os.path.basename(self.path)
        if not name.endswith(".png"):
            self.send_error(400, "png only")
            return
        n = int(self.headers.get("Content-Length", 0))
        os.makedirs(SHOTS, exist_ok=True)
        with open(os.path.join(SHOTS, name), "wb") as f:
            f.write(self.rfile.read(n))
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(b"ok")

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5183
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
