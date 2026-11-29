#!/usr/bin/env python3
"""Local server for the Python learning UI.

Listens on every interface so a forwarded port can reach it. Student programs
run through runner.run_python.
"""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from lessons import lesson_by_id, public_lessons
from runner import outputs_match, run_python

STATIC_ROOT = Path(__file__).with_name("static").resolve()
MAX_BODY_BYTES = 32_000
HOST = os.environ.get("HOST", "0.0.0.0")

CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".svg": "image/svg+xml",
}


def static_file(url_path):
    """Resolve a URL path to a file inside static/, or None."""
    relative = url_path.lstrip("/")
    if relative in ("", "index.html"):
        candidate = STATIC_ROOT / "index.html"
    else:
        candidate = (STATIC_ROOT / relative).resolve()
    try:
        candidate.relative_to(STATIC_ROOT)
    except ValueError:
        return None
    if candidate.is_file():
        return candidate
    return None


class Handler(BaseHTTPRequestHandler):
    server_version = "PythonLab/1.0"

    def log_message(self, fmt, *args):
        sys_stderr = __import__("sys").stderr
        sys_stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def _send(self, status, body, content_type, extra_headers=None):
        payload = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if extra_headers:
            for key, value in extra_headers:
                self.send_header(key, value)
        self.end_headers()
        self.wfile.write(payload)

    def _send_json(self, status, payload):
        self._send(status, json.dumps(payload), "application/json; charset=utf-8")

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length < 0 or length > MAX_BODY_BYTES:
            return None, "The request is too large."
        raw = self.rfile.read(length) if length else b""
        try:
            data = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return None, "Send a JSON object."
        if not isinstance(data, dict):
            return None, "Send a JSON object."
        return data, None

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/lessons":
            lessons = public_lessons()
            self._send_json(
                200,
                {"lessons": lessons, "count": len(lessons)},
            )
            return
        if path == "/api/health":
            self._send_json(200, {"ok": True})
            return

        asset = static_file(path)
        if asset is None:
            self._send(404, "Not found\n", "text/plain; charset=utf-8")
            return
        content_type = CONTENT_TYPES.get(asset.suffix, "application/octet-stream")
        self._send(200, asset.read_bytes(), content_type)

    def do_POST(self):
        path = urlparse(self.path).path
        if path not in ("/api/run", "/api/check"):
            self._send_json(404, {"error": "Not found"})
            return
        data, error = self._read_json()
        if error:
            self._send_json(400, {"error": error})
            return

        code = data.get("code", "")
        if path == "/api/run":
            result = run_python(code)
            self._send_json(200, result)
            return

        lesson = lesson_by_id(str(data.get("lesson_id", "")))
        if lesson is None:
            self._send_json(404, {"error": "Unknown lesson."})
            return
        result = run_python(code)
        passed = result["ok"] and outputs_match(result["stdout"], lesson["expected"])
        self._send_json(
            200,
            {
                "passed": passed,
                "expected": lesson["expected"],
                "stdout": result["stdout"],
                "stderr": result["stderr"],
                "ok": result["ok"],
                "timed_out": result["timed_out"],
            },
        )


def main():
    port = int(os.environ.get("PORT", "8765"))
    httpd = ThreadingHTTPServer((HOST, port), Handler)
    print(f"Learn Python listening on {HOST}:{port}", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.", flush=True)
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
