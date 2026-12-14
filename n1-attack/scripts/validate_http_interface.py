"""Validacao local da interface HTTP com dados sinteticos."""

import json
import subprocess
import sys
import time
import urllib.request
import urllib.error

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

LOGS = ROOT / "results/validation/lab8/http-interface"

LOGS.mkdir(exist_ok=False)

BASE = "http://127.0.0.1:8080"

opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)


def request(path, payload=None, raw=None):

    data = None

    if payload is not None:
        data = json.dumps(payload).encode("utf-8")

    if raw is not None:
        data = raw

    req = urllib.request.Request(
        BASE + path,
        data=data,
        headers={"Content-Type": "application/json"},
    )

    try:
        with opener.open(req, timeout=2) as response:
            return response.status, json.loads(
                response.read()
            )

    except urllib.error.HTTPError as response:
        with response:
            return response.code, json.loads(
                response.read()
            )


def main():

    results = []

    with (LOGS / "control.log").open("x") as log:

        process = subprocess.Popen(
            [
                sys.executable,
                "-u",
                str(ROOT / "n1-attack/src/control_server.py"),
                "--port", "8080",
            ],
            stdout=log,
            stderr=subprocess.STDOUT,
        )

        try:

            ready = False

            for _ in range(30):

                if process.poll() is not None:
                    raise RuntimeError(
                        "Control server terminated"
                    )

                try:
                    ready = request("/health") == (
                        200, {"status": "ready"}
                    )

                    if ready:
                        break

                except (OSError, urllib.error.URLError):
                    pass

                time.sleep(0.2)

            assert ready

            cases = [
                (
                    "health",
                    "/health",
                    None,
                    None,
                    200,
                    {"status": "ready"},
                ),
                (
                    "normal_message",
                    "/message",
                    {"body": "synthetic-test"},
                    None,
                    200,
                    {"action": "forward"},
                ),
                (
                    "batch_notification",
                    "/batch",
                    {"batch_number": 1, "messages": []},
                    None,
                    200,
                    {"status": "ok"},
                ),
                (
                    "invalid_json",
                    "/message",
                    None,
                    b"invalid-json",
                    400,
                    {"status": "invalid_request"},
                ),
                (
                    "invalid_object",
                    "/message",
                    None,
                    b"[]",
                    400,
                    {"status": "invalid_request"},
                ),
                (
                    "unknown_endpoint",
                    "/unknown",
                    {},
                    None,
                    404,
                    {"status": "not_found"},
                ),
            ]

            for name, path, payload, raw, code, body in cases:

                actual_code, actual_body = request(
                    path, payload, raw
                )

                assert actual_code == code, name
                assert actual_body == body, name

                results.append({
                    "test": name,
                    "http_status": actual_code,
                    "passed": True,
                })

                print(f"PASS: {name}")

        finally:

            if process.poll() is None:

                process.terminate()

                try:
                    process.wait(timeout=5)

                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)

    result = {
        "tests_passed": len(results),
        "tests_total": 6,
        "results": results,
        "server_stopped": process.poll() is not None,
        "attack_evaluated": False,
        "proxy_integration_evaluated": False,
    }

    output = (
        ROOT / "results/metrics/lab8/http-interface.json"
    )

    with output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
