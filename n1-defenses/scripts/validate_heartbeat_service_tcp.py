"""Validacao de disponibilidade TCP exclusivamente em localhost."""

import json
import socket
import socketserver
import statistics
import sys
import threading
import time

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "n1-defenses/src"))

from heartbeat_service import HeartbeatService


OUTPUT = (
    ROOT / "results/metrics/n1-defenses"
    / "heartbeat-service-tcp.json"
)

INTERVAL = 2.0
TIMEOUT = 1.0
POLL_INTERVAL = 0.05
DURATION = 7.8


class AvailabilityHandler(
    socketserver.StreamRequestHandler
):

    def handle(self):

        self.connection.settimeout(3)

        request = self.rfile.readline(1024)

        if not request.endswith(b"\n"):
            return

        message = json.loads(request)

        identifier = message["identifier"]

        if self.server.delay is None:
            return

        time.sleep(self.server.delay)

        response = (
            json.dumps({
                "ack": identifier
            }) + "\n"
        ).encode("utf-8")

        self.wfile.write(response)
        self.wfile.flush()


class AvailabilityServer(
    socketserver.ThreadingTCPServer
):

    daemon_threads = False
    block_on_close = True


class TCPTransport:

    def __init__(self, port):

        self.port = port

        self.executor = ThreadPoolExecutor(
            max_workers=4
        )

        self.pending = {}
        self.transfers = []

    def exchange(self, identifier):

        request = (
            json.dumps({
                "identifier": identifier
            }) + "\n"
        ).encode("utf-8")

        with socket.create_connection(
            ("127.0.0.1", self.port),
            timeout=3,
        ) as connection:

            connection.sendall(request)

            with connection.makefile("rb") as stream:

                response = stream.readline(1024)

        acknowledged = False

        if response:

            message = json.loads(response)

            acknowledged = (
                message.get("ack") == identifier
            )

            if not acknowledged:
                raise ValueError("Invalid acknowledgement")

        return {
            "identifier": identifier,
            "request_bytes": len(request),
            "response_bytes": len(response),
            "acknowledged": acknowledged,
        }

    def submit(self, identifier, now):

        self.pending[identifier] = (
            self.executor.submit(
                self.exchange,
                identifier,
            )
        )

    def poll(self, now):

        delivered = []

        for identifier, future in list(
            self.pending.items()
        ):

            if not future.done():
                continue

            result = future.result()

            self.transfers.append(result)

            del self.pending[identifier]

            if result["acknowledged"]:
                delivered.append(identifier)

        return delivered

    def close(self):

        self.executor.shutdown(wait=True)


def evaluate(name, delay):

    print(
        f"Running TCP scenario: {name}",
        flush=True,
    )

    with AvailabilityServer(
        ("127.0.0.1", 0),
        AvailabilityHandler,
    ) as server:

        server.delay = delay

        port = server.server_address[1]

        thread = threading.Thread(
            target=server.serve_forever,
            kwargs={"poll_interval": 0.05},
        )

        thread.start()

        transport = TCPTransport(port)

        try:

            service = HeartbeatService(
                interval=INTERVAL,
                timeout=TIMEOUT,
                poll_interval=POLL_INTERVAL,
            )

            result = service.run(
                DURATION,
                transport,
            )

            assert not transport.pending

        finally:

            transport.close()

            server.shutdown()

            thread.join(timeout=5)

            assert not thread.is_alive()

    stats = result["statistics"]

    assert stats["registered"] == 4
    assert stats["pending"] == 0
    assert len(transport.transfers) == 4

    if name == "normal":

        assert stats["completed"] == 4
        assert stats["alerts"] == 0

    elif name == "missing":

        assert stats["expired"] == 4
        assert stats["alerts"] == 4
        assert stats["late_deliveries"] == 0

    elif name == "late":

        assert stats["expired"] == 4
        assert stats["alerts"] == 4
        assert stats["late_deliveries"] == 4

    sent = {
        row["identifier"]: row["sent_at"]
        for row in result["emissions"]
    }

    latencies = [
        row["observed_at"]
        - sent[row["identifier"]]
        for row in result["deliveries"]
    ]

    detection = [
        row["detection_delay"]
        for row in result["alerts"]
    ]

    request_bytes = sum(
        row["request_bytes"]
        for row in transport.transfers
    )

    response_bytes = sum(
        row["response_bytes"]
        for row in transport.transfers
    )

    summary = {
        "scenario": name,
        "statistics": stats,
        "request_bytes": request_bytes,
        "response_bytes": response_bytes,
        "total_application_bytes": (
            request_bytes + response_bytes
        ),
        "mean_delivery_latency_ms": (
            statistics.mean(latencies) * 1000
            if latencies else None
        ),
        "mean_detection_delay_ms": (
            statistics.mean(detection) * 1000
            if detection else None
        ),
        "maximum_detection_delay_ms": (
            max(detection) * 1000
            if detection else None
        ),
        "server_stopped": True,
        "transport_stopped": True,
        "transfers": transport.transfers,
        "service_result": result,
    }

    print(json.dumps({
        key: value
        for key, value in summary.items()
        if key not in (
            "transfers", "service_result"
        )
    }, indent=2), flush=True)

    return summary


def main():

    results = [
        evaluate("normal", 0.25),
        evaluate("missing", None),
        evaluate("late", 1.5),
    ]

    summary = {
        "localhost_only": True,
        "real_tcp_transport": True,
        "real_monotonic_clock": True,
        "autonomous_execution": True,
        "interval_seconds": INTERVAL,
        "timeout_seconds": TIMEOUT,
        "poll_interval_seconds": POLL_INTERVAL,
        "scenarios_passed": len(results),
        "total_heartbeats": sum(
            row["statistics"]["registered"]
            for row in results
        ),
        "total_alerts": sum(
            row["statistics"]["alerts"]
            for row in results
        ),
        "total_application_bytes": sum(
            row["total_application_bytes"]
            for row in results
        ),
        "mix_integration_evaluated": False,
        "attack_mitigation_demonstrated": False,
        "results": results,
    }

    assert summary["total_heartbeats"] == 12
    assert summary["total_alerts"] == 8

    with OUTPUT.open("x", encoding="utf-8") as file:

        json.dump(
            summary,
            file,
            indent=2,
            allow_nan=False,
        )

        file.write("\n")

    print("AUTONOMOUS_TCP_HEARTBEAT_VALIDATED")


if __name__ == "__main__":
    main()
