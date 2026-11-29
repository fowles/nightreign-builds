"""HTTP server for the build workshop: a JSON API plus the static single-page app."""
import json
import mimetypes
import re
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from . import data, scoring_api

STATIC = Path(__file__).resolve().parent / "static"


class Cache:
    """Relics re-read only when the DB file changes."""

    def __init__(self):
        self.mtime = None
        self.relics = None

    def get(self):
        mtime = data.DB.stat().st_mtime
        if mtime != self.mtime:
            self.relics, self.mtime = data.load_relics(), mtime
        return self.relics


RELICS = Cache()


class Handler(BaseHTTPRequestHandler):
    server_version = "NightreignWorkshop/1"

    # ------------------------------------------------------------ responses

    def send_json(self, obj, status=HTTPStatus.OK):
        body = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_text(self, text, ctype="text/plain; charset=utf-8", status=HTTPStatus.OK):
        body = text.encode() if isinstance(text, str) else text
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def error(self, status, message):
        self.send_json({"error": message}, status)

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(length) or b"null")
        except json.JSONDecodeError:
            return None

    def log_message(self, fmt, *args):  # quieter than the default
        if not self.path.startswith("/api/") or "error" in fmt:
            super().log_message(fmt, *args)

    # ------------------------------------------------------------ routes

    def do_GET(self):
        url = urlparse(self.path)
        path = unquote(url.path)
        if path == "/api/relics":
            return self.send_json(RELICS.get())
        if path == "/api/builds":
            return self.send_json(data.list_builds())
        if path == "/api/nightfarers":
            return self.send_json(data.NIGHTFARERS)
        if path == "/api/scorers":
            nf = parse_qs(url.query).get("nightfarer", [None])[0]
            return self.send_json(scoring_api.scorers(nf))
        m = re.fullmatch(r"/api/vessels/(\w+)", path)
        if m:
            return self.send_json(data.load_vessels(m.group(1).capitalize()))
        m = re.fullmatch(r"/api/md/([a-z0-9-]+)", path)
        if m:
            text = data.read_md(m.group(1))
            if text is None:
                return self.error(HTTPStatus.NOT_FOUND, "no such build file")
            return self.send_text(text, "text/markdown; charset=utf-8")
        return self.static(path)

    def do_POST(self):
        url = urlparse(self.path)
        if url.path in ("/api/score", "/api/score/candidates"):
            req = self.read_json()
            if not isinstance(req, dict):
                return self.error(HTTPStatus.BAD_REQUEST, "expected a JSON object")
            try:
                if url.path == "/api/score":
                    return self.send_json(scoring_api.score(req.get("scorer"), req.get("loadout") or {}))
                return self.send_json(scoring_api.candidates(
                    req.get("scorer"), req.get("loadout") or {}, req.get("slot") or {}, req.get("ids") or []))
            except scoring_api.ScoreError as e:
                return self.error(HTTPStatus.BAD_REQUEST, str(e))
            except Exception as e:  # backstop: answer with JSON rather than drop the connection
                self.log_error("scoring failed: %r", e)
                return self.error(HTTPStatus.INTERNAL_SERVER_ERROR, f"scoring failed: {e}")
        if url.path == "/api/saved":
            build = self.read_json()
            if not isinstance(build, dict):
                return self.error(HTTPStatus.BAD_REQUEST, "expected a JSON object")
            overwrite = parse_qs(url.query).get("overwrite") == ["1"]
            bid, err = data.save_build(build, overwrite=overwrite)
            if err:
                return self.error(HTTPStatus.CONFLICT if "exists" in err else HTTPStatus.BAD_REQUEST, err)
            return self.send_json({"id": bid})
        return self.error(HTTPStatus.NOT_FOUND, "not found")

    def do_DELETE(self):
        m = re.fullmatch(r"/api/saved/([a-z0-9-]+)", urlparse(self.path).path)
        if m and data.delete_saved(m.group(1)):
            return self.send_json({"ok": True})
        return self.error(HTTPStatus.NOT_FOUND, "no such saved build")

    def static(self, path):
        if path == "/":
            path = "/index.html"
        target = (STATIC / path.lstrip("/")).resolve()
        if STATIC not in target.parents or not target.is_file():
            return self.error(HTTPStatus.NOT_FOUND, "not found")
        ctype = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype.endswith("javascript"):
            ctype += "; charset=utf-8"
        return self.send_text(target.read_bytes(), ctype)


def serve(host="127.0.0.1", port=8765):
    httpd = ThreadingHTTPServer((host, port), Handler)
    print(f"Nightreign workshop on http://{host}:{port}/")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
