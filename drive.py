#!/usr/bin/env python3
"""Drive real Safari via safaridriver WebDriver, print PoC result."""
import json, time, urllib.request

BASE = "http://127.0.0.1:4444"

def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read() or b"{}")

session = call("POST", "/session", {"capabilities": {"alwaysMatch": {"browserName": "safari"}}})
sid = session["value"]["sessionId"]
print("session:", sid)
try:
    call("POST", f"/session/{sid}/url", {"url": "http://127.0.0.1:8911/attacker.html"})
    result = ""
    for _ in range(30):
        time.sleep(1)
        out = call("POST", f"/session/{sid}/execute/sync",
                   {"script": "return document.getElementById('out').textContent", "args": []})
        result = out.get("value") or ""
        if "CONTROL" in result:
            break
    ua = call("POST", f"/session/{sid}/execute/sync",
              {"script": "return navigator.userAgent", "args": []}).get("value")
    print("userAgent:", ua)
    print("=== POC RESULT ===")
    print(result)
    print("=== END ===")
finally:
    call("DELETE", f"/session/{sid}")
