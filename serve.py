#!/usr/bin/env python3
"""Serve attacker page on :8911 and victim secret.png cross-origin on :8912
(no CORS headers). Open http://127.0.0.1:8911/attacker.html in Safari/STP."""
import http.server, threading, functools, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for port in (8911, 8912):
    srv = http.server.ThreadingHTTPServer(
        ("127.0.0.1", port),
        functools.partial(http.server.SimpleHTTPRequestHandler))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    print(f"serving on http://127.0.0.1:{port}/")
print("open http://127.0.0.1:8911/attacker.html")
threading.Event().wait()
