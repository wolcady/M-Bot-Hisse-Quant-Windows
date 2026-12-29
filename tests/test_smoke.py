"""Local service smoke tests."""

import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import urlopen

from mbot_hisse_quant.interfaces.http.handler import RequestHandler


class ServiceSmokeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), RequestHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def test_health(self):
        with urlopen(self.base + "/health", timeout=5) as response:
            payload = json.load(response)
        self.assertEqual(payload["status"], "ok")
        self.assertEqual(payload["market_data"], "not_connected")

    def test_status(self):
        with urlopen(self.base + "/api/v1/status", timeout=5) as response:
            payload = json.load(response)
        self.assertEqual(payload["capabilities"]["broker_orders"], "out_of_scope")

    def test_ui(self):
        with urlopen(self.base + "/", timeout=5) as response:
            self.assertIn(b"prototype/v0.33/prototype.html", response.read())
        with urlopen(self.base + "/ui/prototype/v0.33/prototype.html", timeout=5) as response:
            self.assertEqual(response.status, 200)

    def test_unknown_route(self):
        with self.assertRaises(HTTPError) as context:
            urlopen(self.base + "/missing", timeout=5)
        self.assertEqual(context.exception.code, 404)
        context.exception.close()
