#!/usr/bin/env python3
"""Shipcrawler OSINT Dashboard — Flask Application Factory."""

import os

from flask import Flask

# Bind address and port come from the environment so a deployment is never
# pinned to one machine's address. The default is loopback: reachable only from
# the host itself until you opt in. Set SHIPCRAWLER_BIND to your tailnet address
# (or 0.0.0.0 behind a firewall) to expose it.
BIND = os.environ.get("SHIPCRAWLER_BIND", "127.0.0.1")
PORT = int(os.environ.get("SHIPCRAWLER_PORT", "9091"))


def create_app():
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config["SECRET_KEY"] = os.urandom(24)
    app.config["TEMPLATES_AUTO_RELOAD"] = True

    # Register routes
    from routes.api import init_routes
    init_routes(app)

    return app


app = create_app()

if __name__ == "__main__":
    import socket

    print(f"  🚢 Shipcrawler OSINT Dashboard v7.4 (AI Agent)")
    print(f"  🌐 http://{BIND}:{PORT}")
    print(f"  🔒 Binding to {BIND}")
    print()

    # Enable TCP keepalive so stale connections don't hang forever
    from werkzeug.serving import make_server

    srv = make_server(BIND, PORT, app, threaded=True)
    srv.socket.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
    srv.socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, 30)
    srv.socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, 10)
    srv.socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT, 3)
    srv.serve_forever()
