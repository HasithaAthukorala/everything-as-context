#!/usr/bin/env python3
"""Run the whole system without Docker: the API on :8000 and, on :8080, the console,
/stories.json and an /api/ proxy. Mirrors infra/nginx.conf. Stop with Ctrl+C.

Needs: pip install -r services/notes-service/requirements.txt
"""
import http.server
import os
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "http://127.0.0.1:8000"
PORT = int(os.environ.get("PORT", "8080"))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.join(ROOT, "console"), **kwargs)

    def translate_path(self, path):
        if path.split("?")[0] == "/stories.json":
            return os.path.join(ROOT, "e2e", "stories.json")
        return super().translate_path(path)

    def proxy(self):
        length = int(self.headers.get("Content-Length") or 0)
        request = urllib.request.Request(
            API + self.path[len("/api"):],
            data=self.rfile.read(length) if length else None,
            method=self.command,
            headers={k: v for k, v in self.headers.items() if k.lower() in ("content-type", "authorization")},
        )
        try:
            response = urllib.request.urlopen(request)
        except urllib.error.HTTPError as error:
            response = error
        body = response.read()
        self.send_response(response.status if hasattr(response, "status") else response.code)
        self.send_header("Content-Type", response.headers.get("Content-Type", "application/json"))
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.proxy() if self.path.startswith("/api/") else super().do_GET()

    def do_POST(self):
        self.proxy() if self.path.startswith("/api/") else self.send_error(405)

    def log_message(self, *args):
        pass


def main():
    api = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--port", "8000", "--log-level", "warning"],
        cwd=os.path.join(ROOT, "services", "notes-service"),
    )
    try:
        print(f"Console: http://localhost:{PORT}   API: http://localhost:{PORT}/api")
        http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        api.terminate()


if __name__ == "__main__":
    main()
