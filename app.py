"""Development entry point for the KrishiRakshak prototype."""

from __future__ import annotations

import os

from krishi_rakshak import create_app

app = create_app()


if __name__ == "__main__":
    host = os.getenv("KRISHI_HOST", "127.0.0.1")
    port = int(os.getenv("KRISHI_PORT", "8000"))
    debug = os.getenv("KRISHI_DEBUG", "0").strip().lower() in {"1", "true", "yes"}
    print(f"KrishiRakshak is running at http://{host}:{port}")
    app.run(host=host, port=port, debug=debug)
