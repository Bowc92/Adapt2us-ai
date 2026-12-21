"""Minimal staging adapter server for Workspace/Cortex calls.
Local Lemonade only. No remote fallback. No production claims.
Requires ADAPT2US_AI_ADAPTER_TOKEN env for simple bearer check in staging.
"""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import chat, local_models

TOKEN = os.environ.get("ADAPT2US_AI_ADAPTER_TOKEN", "")
PORT = int(os.environ.get("ADAPT2US_AI_ADAPTER_PORT", "13306"))

class AdapterHandler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        if self.path != "/api/v1/chat":
            return self._send(404, {"error": "not-found"})
        auth = self.headers.get("Authorization", "")
        if not TOKEN or auth != f"Bearer {TOKEN}":
            return self._send(401, {"error": "unauthorized"})
        length = int(self.headers.get("Content-Length", 0))
        if length > 100_000:
            return self._send(413, {"error": "too-large"})
        try:
            payload = json.loads(self.rfile.read(length))
            result = chat(payload.get("messages", []), payload.get("model", ""))
            self._send(200, result)
        except Exception as e:
            self._send(400, {"error": str(e)})

    def do_GET(self):
        if self.path == "/api/v1/models":
            auth = self.headers.get("Authorization", "")
            if not TOKEN or auth != f"Bearer {TOKEN}":
                return self._send(401, {"error": "unauthorized"})
            try:
                self._send(200, {"models": local_models()})
            except Exception as e:
                self._send(503, {"error": str(e)})
        else:
            self._send(404, {"error": "not-found"})

def main():
    if not TOKEN:
        raise SystemExit("ADAPT2US_AI_ADAPTER_TOKEN required for staging adapter")
    server = HTTPServer(("127.0.0.1", PORT), AdapterHandler)
    print(f"ADAPT2US AI staging adapter on http://127.0.0.1:{PORT}")
    server.serve_forever()

if __name__ == "__main__":
    main()
