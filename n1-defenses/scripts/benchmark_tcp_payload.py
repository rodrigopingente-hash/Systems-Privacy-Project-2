import json
import math
import socket
import statistics
import threading
import time

from pathlib import Path

REPETITIONS = 30

OUTPUT = Path(
    "results/metrics/n1-defenses/"
    "tcp-payload-benchmark.json"
)


def receive_exact(sock, size):
    data = bytearray()

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise ConnectionError("Incomplete payload")

        data.extend(chunk)

    return bytes(data)


def evaluate(size):
    payload = b"x" * size
    errors = []

    with socket.socket() as server:
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        server.settimeout(5)

        port = server.getsockname()[1]

        def worker():
            try:
                conn, _ = server.accept()

                with conn:
                    conn.settimeout(5)
                    received = receive_exact(conn, size)

                    if received != payload:
                        raise ValueError("Payload mismatch")

                    conn.sendall(b"OK")

            except Exception as exc:
                errors.append(str(exc))

        thread = threading.Thread(target=worker)
        thread.start()

        try:
            with socket.create_connection(
                ("127.0.0.1", port),
                timeout=5,
            ) as client:

                start = time.monotonic_ns()

                client.sendall(payload)
                response = receive_exact(client, 2)

                elapsed = time.monotonic_ns() - start

                assert response == b"OK"

        finally:
            thread.join(timeout=6)

        if thread.is_alive() or errors:
            raise RuntimeError(errors)

    return {
        "payload_bytes": size,
        "ack_bytes": 2,
        "application_bytes": size + 2,
        "round_trip_ms": elapsed / 1_000_000,
        "delivery_confirmed": True,
    }


def summarize(rows):
    values = sorted(
        row["round_trip_ms"] for row in rows
    )

    return {
        "repetitions": len(rows),
        "confirmed_deliveries": sum(
            row["delivery_confirmed"] for row in rows
        ),
        "mean_ms": statistics.mean(values),
        "median_ms": statistics.median(values),
        "stdev_ms": statistics.stdev(values),
        "minimum_ms": min(values),
        "maximum_ms": max(values),
        "p95_ms": values[
            math.ceil(0.95 * len(values)) - 1
        ],
        "application_bytes_per_trial": (
            rows[0]["application_bytes"]
        ),
    }


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)

    rows = []

    for repetition in range(REPETITIONS):
        order = (
            (316, 460)
            if repetition % 2 == 0
            else (460, 316)
        )

        for size in order:
            row = evaluate(size)
            row["repetition"] = repetition + 1
            rows.append(row)

    summary = {
        str(size): summarize([
            row for row in rows
            if row["payload_bytes"] == size
        ])
        for size in (316, 460)
    }

    assert len(rows) == 60
    assert all(
        row["delivery_confirmed"] for row in rows
    )

    result = {
        "evaluation_type": "local_tcp_payload_benchmark",
        "localhost_only": True,
        "total_trials": len(rows),
        "mix_protocol_evaluated": False,
        "security_effectiveness_evaluated": False,
        "summary": summary,
        "trials": rows,
    }

    with OUTPUT.open("x", encoding="utf-8") as file:
        json.dump(
            result,
            file,
            indent=2,
            allow_nan=False,
        )
        file.write("\n")

    print(json.dumps(summary, indent=2))
    print("TCP_PAYLOAD_BENCHMARK_OK")


if __name__ == "__main__":
    main()
