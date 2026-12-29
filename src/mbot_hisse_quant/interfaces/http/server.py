"""Local HTTP server lifecycle."""

from http.server import ThreadingHTTPServer
import logging

from mbot_hisse_quant.config import AppConfig
from mbot_hisse_quant.interfaces.http.handler import RequestHandler


LOGGER = logging.getLogger("mbot_hisse_quant")


def run_server(config: AppConfig) -> None:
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
