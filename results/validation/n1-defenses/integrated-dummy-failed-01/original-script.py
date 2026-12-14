"""Validação funcional integrada em localhost."""

import json
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

REFERENCE = ROOT / "n1-attack/reference"
SOURCE = ROOT / "n1-attack/src"

EVIDENCE = ROOT / "results/validation/n1-defenses/integrated-dummy"
OUTPUT = ROOT / "results/metrics/n1-defenses/integrated-dummy.json"

EVIDENCE.mkdir(parents=True, exist_ok=False)

processes = []
handles = []

opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)

def check_port(port):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", port))

def start(name, script, *args):
    log = (EVIDENCE / f"{name}.log").open("xb")
    handles.append(log)

    process = subprocess.Popen(
        [sys.executable, "-u", str(script), *args],
        stdout=log,
        stderr=subprocess.STDOUT,
        cwd=ROOT,
    )

    processes.append(process)
    return process

def wait_port(process, port):
    deadline = time.monotonic() + 10

    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(
                f"Processo terminou: {port}"
            )

        try:
            with socket.create_connection(
                ("127.0.0.1", port),
                timeout=0.2,
            ):
                return

        except OSError:
            time.sleep(0.1)

    raise TimeoutError(f"Porta indisponível: {port}")

def stop_all():
    for process in reversed(processes):
        if process.poll() is None:
            process.terminate()

            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)

    for handle in handles:
        handle.close()

for port in (8080, 9000, 9001):
    check_port(port)

try:
    control = start(
        "control",
        SOURCE / "control_server.py",
        "--port", "8080",
    )

    wait_port(control, 8080)

    with opener.open(
        "http://127.0.0.1:8080/health",
        timeout=3,
    ) as response:
        assert response.status == 200

    mix = start(
        "mix",
        ROOT / "n1-defenses/src/defensive_mix.py",
        "--host", "127.0.0.1",
        "--port", "9000",
        "--threshold", "5",
        "--dummy-count", "2",
    )

    wait_port(mix, 9000)

    proxy = start(
        "proxy",
        REFERENCE / "proxy.py",
        "--attack-url", "http://127.0.0.1:8080",
        "--fail-closed",
    )

    wait_port(proxy, 9001)

    receiver = start(
        "receiver",
        REFERENCE / "receiver.py",
        "--name", "synthetic-recipient",
        "--show-all",
    )

    time.sleep(0.5)

    assert receiver.poll() is None

    messages = [
        f"CONTROL-MESSAGE-{i}"
        for i in range(1, 6)
    ]

    accepted = 0

    with (EVIDENCE / "client.log").open("x") as log:
        for i, body in enumerate(messages, 1):
            result = subprocess.run(
                [
                    sys.executable,
                    str(SOURCE / "client.py"),
                    "--from", f"synthetic-sender-{i}",
                    "--to", "synthetic-recipient",
                    "--body", body,
                    "--port", "9001",
                ],
                capture_output=True,
                text=True,
                timeout=10,
            )

            log.write(result.stdout)
            log.write(result.stderr)

            assert result.returncode == 0
            accepted += 1

    assert receiver.wait(timeout=10) == 0

    time.sleep(0.5)

    assert control.poll() is None
    assert proxy.poll() is None
    assert mix.poll() is None

    received_log = (
        EVIDENCE / "receiver.log"
    ).read_text(encoding="utf-8")

    received = sum(
        body in received_log
        for body in messages
    )

    assert accepted == 5
    assert received == 5
    assert "7 messages total" in received_log
    assert "5 addressed to you" in received_log
    assert received_log.count("synthetic-test-message") == 2

finally:
    stop_all()

summary = {
    "localhost_only": True,
    "synthetic_messages": True,
    "control_server_active": True,
    "proxy_fail_closed": True,
    "messages_accepted": accepted,
    "distinct_expected_bodies_observed": received,
    "threshold": 5,
    "configured_dummy_count": 2,
    "functional_integration_validated": True,
    "batch_size_observed": 7,
    "dummy_messages_observed": 2,
    "message_overhead_percent": 40.0,
    "all_processes_stopped": all(
        p.poll() is not None for p in processes
    ),
    "attack_evaluated": False,
    "attack_mitigation_demonstrated": False,
}

with OUTPUT.open("x", encoding="utf-8") as file:
    json.dump(summary, file, indent=2)

print(json.dumps(summary, indent=2))
print("INTEGRATED_DUMMY_VALIDATED")
