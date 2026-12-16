"""Functional end-to-end latency test on localhost."""

import json
import math
import socket
import statistics
import subprocess
import sys
import time

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

OUTPUT = ROOT / (
    "results/metrics/n1-defenses/e2e-latency.json"
)

EVIDENCE = ROOT / (
    "results/validation/n1-defenses/e2e-latency"
)

REPETITIONS = 10
THRESHOLD = 5


def encode(message):
    return (json.dumps(message) + "\n").encode()


def temporary_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def wait_ready(process, port):
    deadline = time.monotonic() + 5

    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError("Server terminated")

        try:
            with socket.create_connection(
                ("127.0.0.1", port), timeout=0.2
            ):
                return
        except OSError:
            time.sleep(0.05)

    raise TimeoutError("Server unavailable")


def evaluate(trial, dummy_count):
    port = temporary_port()

    originals = [
        f"functional-{trial}-{index}"
        for index in range(THRESHOLD)
    ]

    log_path = EVIDENCE / (
        f"trial-{trial:02d}-dummy-{dummy_count}.log"
    )

    sent_at = {}
    accepted_at = {}

    with log_path.open("xb") as log:
        process = subprocess.Popen(
            [
                sys.executable,
                "-u",
                str(ROOT / "n1-defenses/src/defensive_mix.py"),
                "--port", str(port),
                "--threshold", str(THRESHOLD),
                "--dummy-count", str(dummy_count),
            ],
            stdout=log,
            stderr=subprocess.STDOUT,
        )

        try:
            wait_ready(process, port)

            with socket.create_connection(
                ("127.0.0.1", port), timeout=5
            ) as receiver:

                receiver.sendall(encode({
                    "type": "recv",
                    "recipient": "synthetic-recipient",
                }))

                time.sleep(0.3)

                for body in originals:
                    with socket.create_connection(
                        ("127.0.0.1", port), timeout=5
                    ) as sender:

                        payload = encode({
                            "type": "send",
                            "from": "synthetic-sender",
                            "to": "synthetic-recipient",
                            "body": body,
                        })

                        sent_at[body] = time.monotonic_ns()

                        sender.sendall(payload)

                        with sender.makefile("rb") as stream:
                            response = json.loads(
                                stream.readline(65536)
                            )

                        accepted_at[body] = time.monotonic_ns()

                        assert response["type"] == "ok"

                with receiver.makefile("rb") as stream:
                    raw_batch = stream.readline(1048576)
                    received_at = time.monotonic_ns()

                response = json.loads(raw_batch)

                assert response["type"] == "batch"

                messages = response["messages"]

                legitimate = [
                    msg["body"] for msg in messages
                    if not msg.get("artificial", False)
                ]

                artificial = [
                    msg for msg in messages
                    if msg.get("artificial", False)
                ]

                assert sorted(legitimate) == sorted(originals)
                assert len(artificial) == dummy_count

                samples = [
                    {
                        "message": body,
                        "acceptance_ms": (
                            accepted_at[body] - sent_at[body]
                        ) / 1e6,
                        "batch_receipt_ms": (
                            received_at - sent_at[body]
                        ) / 1e6,
                    }
                    for body in originals
                ]

        finally:
            process.terminate()

            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)

    return {
        "trial": trial,
        "dummy_count": dummy_count,
        "legitimate_received": len(legitimate),
        "artificial_received": len(artificial),
        "batch_application_bytes": len(raw_batch),
        "samples": samples,
        "server_stopped": process.poll() is not None,
    }


def summarize(values):
    ordered = sorted(values)

    return {
        "count": len(values),
        "mean_ms": statistics.mean(values),
        "median_ms": statistics.median(values),
        "stdev_ms": statistics.stdev(values),
        "minimum_ms": min(values),
        "maximum_ms": max(values),
        "p95_ms": ordered[
            math.ceil(0.95 * len(values)) - 1
        ],
    }


def main():
    assert not OUTPUT.exists()

    EVIDENCE.mkdir(parents=True, exist_ok=False)

    results = []

    for trial in range(1, REPETITIONS + 1):
        conditions = (0, 2) if trial % 2 else (2, 0)

        for dummy_count in conditions:
            row = evaluate(trial, dummy_count)
            results.append(row)

            print(
                f"Trial {trial:02d} "
                f"dummy={dummy_count}: OK",
                flush=True,
            )

    summary = {}

    for dummy_count in (0, 2):
        rows = [
            row for row in results
            if row["dummy_count"] == dummy_count
        ]

        samples = [
            sample for row in rows
            for sample in row["samples"]
        ]

        assert len(rows) == REPETITIONS
        assert len(samples) == REPETITIONS * THRESHOLD

        summary[str(dummy_count)] = {
            "trials": len(rows),
            "legitimate_received": sum(
                row["legitimate_received"] for row in rows
            ),
            "artificial_received": sum(
                row["artificial_received"] for row in rows
            ),
            "acceptance": summarize([
                sample["acceptance_ms"]
                for sample in samples
            ]),
            "batch_receipt": summarize([
                sample["batch_receipt_ms"]
                for sample in samples
            ]),
            "mean_batch_application_bytes": statistics.mean(
                row["batch_application_bytes"]
                for row in rows
            ),
        }

    assert all(row["server_stopped"] for row in results)

    report = {
        "localhost_only": True,
        "synthetic_messages": True,
        "threshold": THRESHOLD,
        "total_trials": len(results),
        "proxy_evaluated": False,
        "security_effectiveness_evaluated": False,
        "receipt_measurement": "application_batch_read",
        "summary": summary,
        "results": results,
    }

    with OUTPUT.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2, allow_nan=False)
        file.write("\n")

    print(json.dumps(summary, indent=2))
    print("E2E_LATENCY_VALIDATED")


if __name__ == "__main__":
    main()
