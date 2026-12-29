"""Local service smoke tests."""

import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from unittest.mock import patch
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
            body = response.read()
            self.assertIn(b"/ui/demo.html", body)
            self.assertNotIn(b"<iframe", body)
        with urlopen(self.base + "/ui/demo.html", timeout=5) as response:
            body = response.read()
            self.assertIn(b"prototype/v0.33/prototype.html", body)
            self.assertIn(b"GERCEK VERI DEGIL", body)
        with urlopen(self.base + "/ui/prototype/v0.33/prototype.html", timeout=5) as response:
            self.assertEqual(response.status, 200)

    def test_ui_assets(self):
        assets = {
            "superboard.css": {"text/css"},
            "superboard.js": {"text/javascript", "application/javascript"},
        }
        for name, media_types in assets.items():
            with self.subTest(asset=name):
                url = self.base + "/ui/prototype/v0.33/" + name
                with urlopen(url, timeout=5) as response:
                    self.assertEqual(response.status, 200)
                    self.assertIn(response.headers.get_content_type(), media_types)
                    self.assertTrue(response.read())

    def test_runtime_modules(self):
        for name in ("api.js", "service-state.js"):
            with self.subTest(module=name):
                with urlopen(self.base + "/ui/runtime/" + name, timeout=5) as response:
                    self.assertIn(
                        response.headers.get_content_type(),
                        {"text/javascript", "application/javascript"},
                    )
                    self.assertTrue(response.read())

    def test_ui_missing_asset(self):
        with self.assertRaises(HTTPError) as context:
            urlopen(self.base + "/ui/missing.css", timeout=5)
        self.assertEqual(context.exception.code, 404)
        context.exception.close()

    def test_ui_path_boundary(self):
        with self.assertRaises(HTTPError) as context:
            urlopen(self.base + "/ui/../pyproject.toml", timeout=5)
        self.assertEqual(context.exception.code, 404)
        context.exception.close()

    def test_unknown_route(self):
        with self.assertRaises(HTTPError) as context:
            urlopen(self.base + "/missing", timeout=5)
        self.assertEqual(context.exception.code, 404)
        with context.exception as response:
            payload = json.load(response)
        self.assertEqual(payload["error"], "not_found")
        self.assertEqual(len(payload["request_id"]), 32)

    def test_internal_error_isolated(self):
        with patch.object(RequestHandler, "_dispatch_get", side_effect=RuntimeError("private")):
            with self.assertRaises(HTTPError) as context:
                urlopen(self.base + "/health", timeout=5)
            self.assertEqual(context.exception.code, 500)
            with context.exception as response:
                payload = json.load(response)
            self.assertEqual(payload["error"], "internal_error")
            self.assertNotIn("private", json.dumps(payload))
        with urlopen(self.base + "/health", timeout=5) as response:
            self.assertEqual(response.status, 200)
