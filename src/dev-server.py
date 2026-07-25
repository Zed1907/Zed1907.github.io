#!/usr/bin/env python3
"""Local dev server: build once, rebuild on any change, serve ./dist.

Run from the project root:  python src/dev-server.py
Then open http://localhost:8000
"""
import http.server
import socketserver
import sys
import threading
import time
from functools import partial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import DIST, ROOT, build  # noqa: E402

PORT = 8000
WATCH = [ROOT / "src", ROOT / "posts", ROOT / "public", ROOT / "site.yaml"]


def _snapshot():
    stamps = {}
    for base in WATCH:
        if base.is_file():
            stamps[base] = base.stat().st_mtime
        elif base.exists():
            for p in base.rglob("*"):
                if p.is_file():
                    stamps[p] = p.stat().st_mtime
    return stamps


def _watch_loop():
    last = _snapshot()
    while True:
        time.sleep(0.5)
        cur = _snapshot()
        if cur != last:
            print("Change detected — rebuilding…")
            try:
                build()
            except Exception as exc:  # keep the server alive on template errors
                print("Build error:", exc)
            last = cur


def serve():
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(DIST))
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"Serving http://localhost:{PORT}  (Ctrl+C to stop)")
        httpd.serve_forever()


if __name__ == "__main__":
    build()
    threading.Thread(target=_watch_loop, daemon=True).start()
    serve()
