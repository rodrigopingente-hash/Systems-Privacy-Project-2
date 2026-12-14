"""Validacao TCP local do mix com mensagens sinteticas."""

import json
import socket
import subprocess
import sys
import time

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

LOGS = ROOT / "results/validation/n1-defenses/tcp"

LOGS.mkdir(exist_ok=False)

METRICS = ROOT / "results/metrics/n1-defenses"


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
                ("127.0.0.1", port),
                timeout=0.2,
            ):
                return

        except OSError:

            time.sleep(0.05)

    raise TimeoutError("Server unavailable")


def encode(message):

    return (
        json.dumps(message) + "\n"
    ).encode("utf-8")


def evaluate(dummy_count):

    port = temporary_port()

    originals = [
        f"synthetic-message-{i}"
        for i in range(5)
    ]

    log_path = LOGS / f"mix-{dummy_count}.log"

    with log_path.open("xb") as log:

        process = subprocess.Popen(
            [
                sys.executable,
                str(
                    ROOT
                    / "n1-defenses/src/defensive_mix.py"
                ),
                "--port", str(port),
                "--threshold", "5",
                "--dummy-count", str(dummy_count),
            ],
            stdout=log,
            stderr=subprocess.STDOUT,
        )

        try:

            wait_ready(process, port)

            with socket.create_connection(
                ("127.0.0.1", port),
                timeout=5,
            ) as receiver:

                receiver.settimeout(5)

                receiver.sendall(encode({
                    "type": "recv",
                    "recipient": "synthetic-recipient",
                }))

                # Margem para registo do recetor.
                time.sleep(0.3)

                for body in originals:

                    with socket.create_connection(
                        ("127.0.0.1", port),
                        timeout=5,
                    ) as sender:

                        sender.settimeout(5)

                        sender.sendall(encode({
                            "type": "send",
                            "from": "synthetic-sender",
                            "to": "synthetic-recipient",
                            "body": body,
                        }))

                        with sender.makefile("rb") as stream:

                            response = json.loads(
                                stream.readline(65536)
                            )

                        assert response["type"] == "ok"

                with receiver.makefile("rb") as stream:

                    response = json.loads(
                        stream.readline(1048576)
                    )

                assert response["type"] == "batch"

                messages = response["messages"]

                legitimate = [
                    message["body"]
                    for message in messages
                    if not message.get("artificial", False)
                ]

                artificial = [
                    message
                    for message in messages
                    if message.get("artificial", False)
                ]

                assert sorted(legitimate) == sorted(originals)

                assert len(artificial) == dummy_count

                assert len(messages) == 5 + dummy_count

                result = {
                    "dummy_count": dummy_count,
                    "original_sent": 5,
                    "original_received": len(legitimate),
                    "artificial_received": len(artificial),
                    "batch_size": len(messages),
                    "overhead_percent": (
                        100 * dummy_count / 5
                    ),
                    "tcp_delivery_validated": True,
                }

        finally:

            process.terminate()

            try:

                process.wait(timeout=5)

            except subprocess.TimeoutExpired:

                process.kill()
                process.wait(timeout=5)

    result["server_stopped"] = (
        process.poll() is not None
    )

    return result


def main():

    results = [
        evaluate(0),
        evaluate(2),
    ]

    summary = {
        "scenarios": results,
        "scenarios_passed": len(results),
        "localhost_only": True,
        "proxy_integration_evaluated": False,
        "heartbeat_evaluated": False,
        "attack_evaluated": False,
    }

    with (
        METRICS / "defensive-tcp.json"
    ).open("x", encoding="utf-8") as stream:

        json.dump(summary, stream, indent=2)

        stream.write("\n")

    print(json.dumps(summary, indent=2))

    print("DEFENSIVE_TCP_VALIDATED")


if __name__ == "__main__":
    main()
