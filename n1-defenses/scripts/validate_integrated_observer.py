"""Monitorizacao funcional de mensagens sinteticas em localhost."""

import json
import socket
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "n1-defenses/src"))
sys.path.insert(0, str(ROOT / "n1-attack/src"))

from heartbeat_observer import HeartbeatObserver
from client import send_message

REFERENCE = ROOT / "n1-attack/reference"

EVIDENCE = (
    ROOT / "results/validation/n1-defenses/integrated-observer"
)

OUTPUT = (
    ROOT / "results/metrics/n1-defenses/integrated-observer.json"
)

TIMEOUT = 5.0
POLL_INTERVAL = 0.05

EVIDENCE.mkdir(parents=True, exist_ok=False)

processes = []
handles = []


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

    raise TimeoutError(f"Porta indisponivel: {port}")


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


def evaluate(scenario):

    recipient = f"synthetic-heartbeat-{scenario}"
    identifier = f"HEARTBEAT-{scenario}"

    receiver = start(
        f"receiver-{scenario}",
        REFERENCE / "receiver.py",
        "--name", recipient,
        "--show-all",
    )

    registration_deadline = time.monotonic() + 10

    while time.monotonic() < registration_deadline:

        assert receiver.poll() is None

        mix_log = (
            EVIDENCE / "mix.log"
        ).read_text(encoding="utf-8")

        if (
            f"Waiter registered for recipient={recipient}"
            in mix_log
        ):
            break

        time.sleep(POLL_INTERVAL)

    else:
        raise TimeoutError("Receiver registration timeout")

    observer = HeartbeatObserver(TIMEOUT)

    started = time.monotonic()

    observer.register(identifier, started)

    send_message(
        "synthetic-heartbeat-client",
        recipient,
        identifier,
        port=9001,
    )

    for index in range(4):

        send_message(
            f"synthetic-test-sender-{index}",
            recipient,
            f"FUNCTIONAL-TEST-{index}",
            port=9001,
        )

    status = None
    batch_observed = False
    delivery_latency = None

    deadline = started + TIMEOUT + 3.0

    while time.monotonic() < deadline:

        observer.poll(time.monotonic())

        if receiver.poll() is not None:

            assert receiver.returncode == 0

            log = (
                EVIDENCE / f"receiver-{scenario}.log"
            ).read_text(encoding="utf-8")

            assert "5 messages total" in log
            assert "5 addressed to you" in log

            assert log.count(identifier) == 1

            for index in range(4):
                assert log.count(
                    f"FUNCTIONAL-TEST-{index}"
                ) == 1

            batch_observed = True

            now = time.monotonic()

            status = observer.observe_delivery(
                identifier, now
            )

            delivery_latency = now - started

            break

        time.sleep(POLL_INTERVAL)

    return {
        "scenario": scenario,
        "batch_observed": batch_observed,
        "acknowledged": status == "normal",
        "expired": identifier in observer.monitor.expired,
        "delivery_status": status,
        "delivery_latency_seconds": delivery_latency,
        "messages_submitted": 5,
        "timeout_seconds": TIMEOUT,
        "poll_interval_seconds": POLL_INTERVAL,
        "monitor_statistics": observer.statistics(),
        "alerts": list(observer.alerts.values()),
        "late_deliveries": observer.late_deliveries,
    }


for port in (8080, 9000, 9001):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", port))

try:

    control = start(
        "control",
        ROOT / "n1-attack/src/control_server.py",
        "--port", "8080",
    )

    wait_port(control, 8080)

    # Threshold de referencia para o teste funcional.

    mix = start(
        "mix",
        REFERENCE / "mix_server.py",
        "--host", "127.0.0.1",
        "--port", "9000",
        "--threshold", "5",
    )

    wait_port(mix, 9000)

    proxy = start(
        "proxy",
        REFERENCE / "proxy.py",
        "--attack-url", "http://127.0.0.1:8080",
        "--fail-closed",
    )

    wait_port(proxy, 9001)

    normal = evaluate("normal")

    assert normal["batch_observed"]
    assert normal["acknowledged"]
    assert not normal["expired"]
    assert normal["monitor_statistics"]["alerts"] == 0
    assert normal["monitor_statistics"]["completed"] == 1

finally:
    stop_all()

summary = {
    "localhost_only": True,
    "synthetic_messages": True,
    "proxy_integration_evaluated": True,
    "mix_integration_evaluated": True,
    "threshold": 5,
    "periodic_monitoring": True,
    "heartbeat_observer_integrated": True,
    "scenarios_passed": 1,
    "attack_evaluated": False,
    "attack_mitigation_demonstrated": False,
    "all_processes_stopped": all(
        p.poll() is not None for p in processes
    ),
    "results": [normal],
}

with OUTPUT.open("x", encoding="utf-8") as file:
    json.dump(
        summary,
        file,
        indent=2,
        allow_nan=False,
    )

print(json.dumps(summary, indent=2))

print("INTEGRATED_OBSERVER_VALIDATED")
