"""Application composition root."""

from mbot_hisse_quant.config import load_config
from mbot_hisse_quant.interfaces.http.server import run_server


def main() -> None:
    run_server(load_config())


if __name__ == "__main__":
    main()
