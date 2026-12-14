"""Validacao de heartbeat num servico TCP sintetico local."""

import json
import socket
import socketserver
import sys
import threading
import time

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(
    0, str(ROOT / "n1-defenses/src")
)

from heartbeat_model import HeartbeatMonitor


TIMEOUT = 1.0


class SyntheticHandler(socketserver.StreamRequestHandler):

    def handle(self):

        self.connection.settimeout(3)

        request = json.loads(
            self.rfile.readline(4096)
        )

        scenario = request["scenario"]

        if scenario == "missing":

            return

        if scenario == "late":

            time.sleep(1.5)

        response = {
            "identifier": request["identifier"],
            "status": "ack",
        }

        self.wfile.write(
            (json.dumps(response) + "\n").encode()
        )


def evaluate(port, scenario):

    monitor = HeartbeatMonitor(TIMEOUT)

    identifier = f"synthetic-{scenario}"

    started = time.monotonic()

    monitor.register(identifier, 0.0)

    response_received = False
    acknowledged = False

    with socket.create_connection(
        ("127.0.0.1", port),
        timeout=3,
    ) as connection:

        connection.settimeout(3)

        connection.sendall(
            (json.dumps({
                "identifier": identifier,
                "scenario": scenario,
            }) + "\n").encode()
        )

        with connection.makefile("rb") as stream:

            response = stream.readline(4096)

        if response:

            received = time.monotonic() - started

            message = json.loads(response)

            assert message["identifier"] == identifier

            assert message["status"] == "ack"

            response_received = True

            acknowledged = monitor.acknowledge(
                identifier, received
            )

        else:

            remaining = (
                TIMEOUT
                - (time.monotonic() - started)
            )

            if remaining > 0:

                time.sleep(remaining)

            monitor.check(
                time.monotonic() - started
            )

    elapsed = time.monotonic() - started

    expired = identifier in monitor.expired

    assert acknowledged == (scenario == "normal")

    assert expired == (scenario != "normal")

    return {
        "scenario": scenario,
        "timeout_seconds": TIMEOUT,
        "elapsed_seconds": elapsed,
        "response_received": response_received,
        "acknowledged": acknowledged,
        "expired": expired,
        "monitor_statistics": monitor.statistics(),
    }


def main():

    with socketserver.TCPServer(
        ("127.0.0.1", 0),
        SyntheticHandler,
    ) as server:

        port = server.server_address[1]

        thread = threading.Thread(
            target=server.serve_forever,
            daemon=True,
        )

        thread.start()

        try:

            results = [
                evaluate(port, scenario)
                for scenario in (
                    "normal",
                    "missing",
                    "late",
                )
            ]

        finally:

            server.shutdown()
            thread.join(timeout=5)

        assert not thread.is_alive()

    summary = {
        "scenarios_passed": len(results),
        "localhost_only": True,
        "real_tcp_transport": True,
        "synthetic_service": True,
        "proxy_integration_evaluated": False,
        "mix_integration_evaluated": False,
        "attack_evaluated": False,
        "results": results,
    }

    output = (
        ROOT
        / "results/metrics/n1-defenses/heartbeat-tcp.json"
    )

    with output.open("x", encoding="utf-8") as stream:

        json.dump(
            summary,
            stream,
            indent=2,
            allow_nan=False,
        )

        stream.write("\n")

    print(json.dumps(summary, indent=2))

    print("HEARTBEAT_TCP_VALIDATED")


if __name__ == "__main__":
    main()
