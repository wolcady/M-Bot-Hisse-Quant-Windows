"""HTTP routes for the local UI and versioned API."""

import json
import logging
import mimetypes
from datetime import UTC, datetime
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse
from uuid import uuid4

from mbot_hisse_quant import __version__

LOGGER = logging.getLogger("mbot_hisse_quant.http")
UI_ROOT = Path(__file__).resolve().parents[4] / "ui"


class RequestHandler(BaseHTTPRequestHandler):
    server_version = "M-Bot-Hisse-Quant/0.1"

    def do_GET(self) -> None:
        self.request_id = uuid4().hex
        self.response_started = False
        try:
            self._dispatch_get()
        except (BrokenPipeError, ConnectionResetError):
            LOGGER.info("Client disconnected: %s", self.request_id)
        except Exception:
            LOGGER.exception("Request failed: %s", self.request_id)
            if not self.response_started:
                self._send_error(500, "internal_error", "Request failed.")

    def send_response(self, code: int, message: str | None = None) -> None:
        self.response_started = True
        super().send_response(code, message)

    def _dispatch_get(self) -> None:
        path = urlparse(self.path).path
        if path in {"/", "/ui"} or path.startswith("/ui/"):
            self._serve_ui(path)
            return
        if path == "/health":
            self._send_json(
                200,
                {
                    "api_version": "v1",
                    "service": "m-bot-hisse-quant",
                    "application_version": __version__,
                    "status": "ok",
                    "market_data": "not_connected",
                    "analysis": "not_implemented",
                    "timestamp": datetime.now(UTC).isoformat(),
                },
            )
            return
        if path == "/api/v1/status":
            self._send_json(
                200,
                {
                    "api_version": "v1",
                    "service": "m-bot-hisse-quant",
                    "capabilities": {
                        "market_analysis": "not_implemented",
                        "recommendations": "not_implemented",
                        "broker_orders": "out_of_scope",
                        "options": "out_of_scope",
                    },
                },
            )
            return
        if path == "/api":
            self._send_json(
                200,
                {
                    "service": "m-bot-hisse-quant",
                    "ui": "/",
                    "health": "/health",
                    "api_status": "/api/v1/status",
                },
            )
            return
        self._send_error(404, "not_found", "Resource not found.")

    def log_message(self, format_string: str, *args: object) -> None:
        LOGGER.info("%s - %s", self.address_string(), format_string % args)

    def _serve_ui(self, request_path: str) -> None:
        relative_path = (
            "index.html" if request_path in {"/", "/ui"} else request_path.removeprefix("/ui/")
        )
        ui_root = UI_ROOT.resolve()
        file_path = (ui_root / relative_path).resolve()
        if not file_path.is_relative_to(ui_root) or not file_path.is_file():
            self._send_error(404, "not_found", "Resource not found.")
            return

        content = file_path.read_bytes()
        media_type, _ = mimetypes.guess_type(file_path.name)
        if media_type is None:
            media_type = "application/octet-stream"
        if media_type.startswith("text/") or media_type in {
            "application/javascript",
            "image/svg+xml",
        }:
            media_type += "; charset=utf-8"

        self.send_response(200)
        self.send_header("Content-Type", media_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(content)

    def _send_error(self, status: int, code: str, message: str) -> None:
        self._send_json(
            status,
            {"error": code, "message": message, "request_id": self.request_id},
        )

    def _send_json(self, status_code: int, payload: dict[str, object]) -> None:
        content = json.dumps(payload, ensure_ascii=True).encode("ascii")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)
