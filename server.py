"""Serve the bundled synthetic report on localhost. Live demo data is read-only."""
import argparse
import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from report import ROOT, report


class Handler(BaseHTTPRequestHandler):
    """Serve only the documented local demo resources."""

    def do_GET(self) -> None:
        """Return service status, the computed report or the rendered dashboard."""
        route = urlsplit(self.path).path
        if route == "/health":
            data, mime = b'{"status":"ok"}', "application/json"
        elif route in {"/report", "/forecast"} and (
            route == "/report" or (ROOT / "forecast-api.flag").exists()
        ):
            _, rows, metrics = report(ROOT / "data/observations.csv")
            data = json.dumps({"metrics": metrics, "rows": rows}).encode()
            mime = "application/json"
        elif route == "/":
            data = (ROOT / "docs/dashboard.html").read_bytes()
            mime = "text/html; charset=utf-8"
        else:
            self.send_error(HTTPStatus.NOT_FOUND)
            return
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8000, type=int)
    args = parser.parse_args()
    with ThreadingHTTPServer((args.host, args.port), Handler) as httpd:
        httpd.serve_forever()
