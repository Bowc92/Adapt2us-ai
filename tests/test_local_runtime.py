import json
import os
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest.mock import patch
from adapt2us_ai.core import chat, local_models, local_request

MODELS = [
    {"id": "local", "recipe": "llamacpp", "downloaded": True, "labels": ["chat"]},
    {"id": "remote", "recipe": "cloud", "downloaded": True, "labels": ["chat"], "cloud_provider": "provider"},
    {"id": "missing", "recipe": "llamacpp", "downloaded": False, "labels": ["chat"]},
    {"id": "router", "recipe": "collection.router", "downloaded": True, "labels": ["chat"]},
]
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def reply(self, obj):
        raw = json.dumps(obj).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)
    def do_GET(self):
        self.server.calls.append(("GET", self.path))
        self.reply({"data": MODELS})
    def do_POST(self):
        self.server.calls.append(("POST", self.path))
        self.server.payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.reply({"choices": [{"message": {"content": "local reply"}}]})

class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.server.calls = []
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.env = patch.dict(os.environ, {"LEMONADE_PORT": str(self.server.server_port), "LEMONADE_API_KEY": ""})
        self.env.start()
    def tearDown(self):
        self.env.stop()
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
    def test_local_model_discovery(self):
        self.assertEqual(local_models(), ["local"])
        self.assertEqual(self.server.calls, [("GET", "/api/v1/models")])
    def test_chat_round_trip(self):
        result = chat([{"role": "user", "content": "Hello"}], "local")
        self.assertEqual(result["content"], "local reply")
        self.assertEqual(self.server.calls, [("GET", "/api/v1/models"), ("POST", "/api/v1/chat/completions")])
        self.assertFalse(self.server.payload["stream"])
    def test_cloud_and_missing_models_blocked(self):
        for name in ("remote", "missing", "router"):
            with self.assertRaises(ValueError):
                chat([{"role": "user", "content": "Hello"}], name)
        self.assertTrue(all(method == "GET" for method, _ in self.server.calls))
    def test_invalid_path_blocked(self):
        with self.assertRaises(ValueError):
            local_request("/pull")
        self.assertEqual(self.server.calls, [])
