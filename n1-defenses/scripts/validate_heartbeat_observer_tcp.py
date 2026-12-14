"""Validacao defensiva de disponibilidade em TCP localhost."""

import json
import socket
import sys
import time
import threading
import statistics

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(
    0, str(ROOT / "n1-defenses/src")
)

from heartbeat_observer import HeartbeatObserver

TIMEOUT = 1.0
POLL_INTERVAL = 0.05
REPETITIONS = 10

OUTPUT = (
    ROOT / "results/metrics/n1-defenses/"
    "heartbeat-observer-tcp.json"
)

SCENARIOS = {
    "normal": 0.2,
    "missing": None,
    "late": 1.5,
}


def evaluate(scenario, delay, repetition):

    identifier = f"{scenario}-{repetition}"

    observer = HeartbeatObserver(TIMEOUT)

    server_errors = []
    worker = None
    status = None
    received_at = None
    alerts = []

    with socket.socket(
        socket.AF_INET, socket.SOCK_STREAM
    ) as listener:

        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        listener.settimeout(3.0)

        address = listener.getsockname()

        def service():

            try:

                connection, _ = listener.accept()

                with connection:

                    connection.settimeout(3.0)

                    with connection.makefile("rb") as stream:

                        request = stream.readline()

                    if request != b"HEARTBEAT\n":
                        raise ValueError("Invalid request")

                    if delay is None:

                        time.sleep(2.0)
                        return

                    time.sleep(delay)

                    connection.sendall(b"ACK\n")

            except Exception as error:

                server_errors.append(str(error))

        worker = threading.Thread(
            target=service,
            daemon=True,
        )

        worker.start()

        try:

            with socket.create_connection(
                address, timeout=3.0
            ) as client:

                client.settimeout(POLL_INTERVAL)

                started = time.monotonic()

                observer.register(
                    identifier, started
                )

                client.sendall(b"HEARTBEAT\n")

                deadline = started + 2.5
                buffer = b""

                while time.monotonic() < deadline:

                    now = time.monotonic()

                    alerts.extend(
                        observer.poll(now)
                    )

                    try:

                        chunk = client.recv(1024)

                    except socket.timeout:

                        continue

                    if not chunk:
                        break

                    buffer += chunk

                    if b"\n" in buffer:

                        assert buffer == b"ACK\n"

                        received_at = time.monotonic()

                        alerts.extend(
                            observer.poll(received_at)
                        )

                        status = observer.observe_delivery(
                            identifier, received_at
                        )

                        break

                alerts.extend(
                    observer.poll(time.monotonic())
                )

        finally:

            worker.join(timeout=4.0)

        assert not worker.is_alive()
        assert not server_errors, server_errors

    stats = observer.statistics()

    expected_status = {
        "normal": "normal",
        "missing": None,
        "late": "late",
    }[scenario]

    assert status == expected_status

    assert stats["pending"] == 0

    expected_alerts = (
        0 if scenario == "normal" else 1
    )

    assert len(alerts) == expected_alerts

    assert stats["alerts"] == expected_alerts

    assert stats["late_deliveries"] == (
        1 if scenario == "late" else 0
    )

    return {
        "scenario": scenario,
        "repetition": repetition,
        "configured_delay_seconds": delay,
        "delivery_status": status,
        "delivery_observed": received_at is not None,
        "delivery_latency_seconds": (
            received_at - started
            if received_at is not None
            else None
        ),
        "alert_count": len(alerts),
        "detection_delay_seconds": (
            alerts[0]["detection_delay"]
            if alerts else None
        ),
        "monitor_statistics": stats,
        "passed": True,
    }


def main():

    assert not OUTPUT.exists()

    results = []

    for scenario, delay in SCENARIOS.items():

        for repetition in range(REPETITIONS):

            result = evaluate(
                scenario,
                delay,
                repetition,
            )

            results.append(result)

            print(
                scenario,
                repetition + 1,
                "PASS",
                "alerts=", result["alert_count"],
                "status=", result["delivery_status"],
                flush=True,
            )

    summary = []

    for scenario in SCENARIOS:

        selected = [
            row for row in results
            if row["scenario"] == scenario
        ]

        deliveries = [
            row["delivery_latency_seconds"]
            for row in selected
            if row["delivery_latency_seconds"] is not None
        ]

        detections = [
            row["detection_delay_seconds"]
            for row in selected
            if row["detection_delay_seconds"] is not None
        ]

        summary.append({
            "scenario": scenario,
            "repetitions": len(selected),
            "passed": sum(
                row["passed"] for row in selected
            ),
            "alerts": sum(
                row["alert_count"] for row in selected
            ),
            "mean_delivery_latency_seconds": (
                statistics.mean(deliveries)
                if deliveries else None
            ),
            "mean_detection_delay_seconds": (
                statistics.mean(detections)
                if detections else None
            ),
            "maximum_detection_delay_seconds": (
                max(detections)
                if detections else None
            ),
        })

    assert len(results) == 30
    assert all(row["passed"] for row in results)

    report = {
        "localhost_only": True,
        "synthetic_messages": True,
        "tcp_transport": True,
        "timeout_seconds": TIMEOUT,
        "poll_interval_seconds": POLL_INTERVAL,
        "repetitions_per_scenario": REPETITIONS,
        "total_experiments": len(results),
        "experiments_passed": len(results),
        "full_mix_path_evaluated": False,
        "attack_evaluated": False,
        "attack_mitigation_demonstrated": False,
        "summary": summary,
        "results": results,
    }

    with OUTPUT.open("x", encoding="utf-8") as stream:

        json.dump(
            report,
            stream,
            indent=2,
            allow_nan=False,
        )

        stream.write("\n")

    print(json.dumps(summary, indent=2))
    print("HEARTBEAT_OBSERVER_TCP_VALIDATED")


if __name__ == "__main__":
    main()
