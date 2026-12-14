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

from heartbeat_model import HeartbeatMonitor
from client import send_message

REFERENCE = ROOT / "n1-attack/reference"

EVIDENCE = (
    ROOT / "results/validation/n1-defenses/integrated-heartbeat"
)

OUTPUT = (
    ROOT / "results/metrics/n1-defenses/integrated-heartbeat.json"
)

TIMEOUT = 2.0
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

    time.sleep(0.5)

    assert receiver.poll() is None

    monitor = HeartbeatMonitor(TIMEOUT)

    started = time.monotonic()

    monitor.register(identifier, 0.0)

    send_message(
        "synthetic-heartbeat-client",
        recipient,
        identifier,
        port=9001,
    )

    acknowledged = False
    batch_observed = False
    late_delivery = False

    # A expiracao e verificada periodicamente.
    # O receiver continua ativo durante a observacao.

    deadline = started + 5.0

    while time.monotonic() < deadline:

        now = time.monotonic() - started

        monitor.check(now)

        if receiver.poll() is not None:

            log = (
                EVIDENCE / f"receiver-{scenario}.log"
            ).read_text(encoding="utf-8")

            batch_observed = (
                "Batch arrived" in log
                and identifier in log
            )

            if batch_observed:

                acknowledged = monitor.acknowledge(
                    identifier,
                    time.monotonic() - started,
                )

                late_delivery = not acknowledged

            break

        if identifier in monitor.expired:
            break

        time.sleep(POLL_INTERVAL)

    return {
        "scenario": scenario,
        "timeout_seconds": TIMEOUT,
        "poll_interval_seconds": POLL_INTERVAL,
        "batch_observed": batch_observed,
        "acknowledged": acknowledged,
        "late_delivery_observed": late_delivery,
        "expired": identifier in monitor.expired,
        "elapsed_seconds": time.monotonic() - started,
        "monitor_statistics": monitor.statistics(),
        "expiration": monitor.expired.get(identifier),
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

    # Um threshold unitario permite verificar
    # a entrega funcional sem depender de terceiros.

    mix = start(
        "mix",
        REFERENCE / "mix_server.py",
        "--host", "127.0.0.1",
        "--port", "9000",
        "--threshold", "1",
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

finally:
    stop_all()

summary = {
    "localhost_only": True,
    "synthetic_messages": True,
    "proxy_integration_evaluated": True,
    "mix_integration_evaluated": True,
    "threshold": 1,
    "periodic_monitoring": True,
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

print("INTEGRATED_HEARTBEAT_VALIDATED")
