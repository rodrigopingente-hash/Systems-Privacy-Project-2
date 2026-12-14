import json
import socket
import subprocess
import sys
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from client import send_message


class IntegrationTests(unittest.TestCase):

    def test_normal_delivery(self):

        with socket.socket() as reservation:
            reservation.bind(("127.0.0.1", 0))
            port = reservation.getsockname()[1]

        server = subprocess.Popen(
            [
                sys.executable,
                str(ROOT / "reference" / "mix_server.py"),
                "--host", "127.0.0.1",
                "--port", str(port),
                "--threshold", "5",
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        try:
            deadline = time.monotonic() + 10

            while True:
                if server.poll() is not None:
                    self.fail("Mix terminated unexpectedly")

                try:
                    with socket.create_connection(
                        ("127.0.0.1", port), timeout=0.2
                    ):
                        break
                except OSError:
                    if time.monotonic() >= deadline:
                        self.fail("Mix startup timeout")
                    time.sleep(0.1)

            with socket.create_connection(
                ("127.0.0.1", port), timeout=10
            ) as receiver:

                request = {
                    "type": "recv",
                    "recipient": "synthetic-recipient",
                }

                receiver.sendall(
                    (json.dumps(request) + "\n").encode()
                )

                time.sleep(0.3)

                expected = set()

                for index in range(5):
                    body = f"synthetic-message-{index}"
                    expected.add(body)

                    response = send_message(
                        f"synthetic-client-{index}",
                        "synthetic-recipient",
                        body,
                        port=port,
                    )

                    self.assertEqual(response["type"], "ok")

                with receiver.makefile("rb") as stream:
                    batch = json.loads(stream.readline())

                self.assertEqual(batch["type"], "batch")
                self.assertEqual(len(batch["messages"]), 5)

                actual = {
                    message["body"]
                    for message in batch["messages"]
                }

                self.assertEqual(actual, expected)

                self.assertTrue(all(
                    message["to"] == "synthetic-recipient"
                    for message in batch["messages"]
                ))

                print("TCP_DELIVERY_CONFIRMED: 5/5")

        finally:
            server.terminate()

            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()


if __name__ == "__main__":
    unittest.main()
