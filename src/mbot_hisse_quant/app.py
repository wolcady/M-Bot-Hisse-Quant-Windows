"""Minimal versioned local service shell for Phase 1."""

from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import logging
from urllib.parse import urlparse

from mbot_hisse_quant import __version__
from mbot_hisse_quant.config import load_config


LOGGER = logging.getLogger("mbot_hisse_quant")


class RequestHandler(BaseHTTPRequestHandler):
    server_version = "M-Bot-Hisse-Quant/0.1"

    def do_GET(self) -> None:
        path = urlparse(self.path).path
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
                    "timestamp": datetime.now(timezone.utc).isoformat(),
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
        if path == "/":
            self._send_json(
                200,
                {
                    "service": "m-bot-hisse-quant",
                    "message": "Local service shell is running.",
                    "health": "/health",
                    "api_status": "/api/v1/status",
                },
            )
            return
        self._send_json(404, {"error": "not_found"})

    def log_message(self, format_string: str, *args: object) -> None:
        LOGGER.info("%s - %s", self.address_string(), format_string % args)

    def _send_json(self, status_code: int, payload: dict[str, object]) -> None:
        content = json.dumps(payload, ensure_ascii=True).encode("ascii")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)


def main() -> None:
    config = load_config()
    logging.basicConfig(
        level=config.log_level,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    server = ThreadingHTTPServer((config.host, config.port), RequestHandler)
    LOGGER.info("Local service listening at http://%s:%s", config.host, config.port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        LOGGER.info("Shutdown requested.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
