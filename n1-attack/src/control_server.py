"""Interface HTTP para validacao experimental do Proxy."""

import argparse
import json

from http.server import BaseHTTPRequestHandler
from http.server import ThreadingHTTPServer


class ControlHandler(BaseHTTPRequestHandler):

    protocol_version = "HTTP/1.1"

    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def respond(self, status, payload):

        data = json.dumps(payload).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type", "application/json"
        )
        self.send_header(
            "Content-Length", str(len(data))
        )
        self.send_header("Connection", "close")
        self.end_headers()

        self.wfile.write(data)
        self.close_connection = True

    def do_GET(self):

        if self.path == "/health":
            self.respond(200, {"status": "ready"})
        else:
            self.respond(404, {"status": "not_found"})

    def do_POST(self):

        if self.path not in ("/message", "/batch"):
            self.respond(404, {"status": "not_found"})
            return

        try:
            length = int(
                self.headers.get("Content-Length", "0")
            )

            if not 0 < length <= 1048576:
                raise ValueError("Invalid content length")

            payload = json.loads(
                self.rfile.read(length)
            )

            if not isinstance(payload, dict):
                raise ValueError("Expected JSON object")

        except (ValueError, UnicodeError, TimeoutError):

            self.respond(
                400, {"status": "invalid_request"}
            )
            return

        if self.path == "/message":

            self.respond(200, {"action": "forward"})

        else:

            self.respond(200, {"status": "ok"})

    def log_message(self, format, *args):

        print("HTTP", format % args, flush=True)


def main():

    parser = argparse.ArgumentParser(
        description="Local HTTP validation server"
    )

    parser.add_argument(
        "--port", type=int, default=8080
    )

    args = parser.parse_args()

    server = ThreadingHTTPServer(
        ("127.0.0.1", args.port),
        ControlHandler,
    )

    print(
        f"CONTROL_SERVER_READY: {args.port}",
        flush=True,
    )

    try:
        server.serve_forever()
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
