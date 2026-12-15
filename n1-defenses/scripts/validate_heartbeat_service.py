"""Validacao temporal autonoma de disponibilidade local."""

import json
import statistics
import sys
import time

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "n1-defenses/src"))

from heartbeat_service import HeartbeatService


INTERVAL = 2.0
TIMEOUT = 1.0
POLL_INTERVAL = 0.05
DURATION = 7.8

OUTPUT = (
    ROOT
    / "results/metrics/n1-defenses"
    / "heartbeat-service.json"
)


class LocalTransport:

    def __init__(self, delay):

        self.delay = delay
        self.pending = []

    def submit(self, identifier, now):

        if self.delay is not None:

            self.pending.append(
                (identifier, now + self.delay)
            )

    def poll(self, now):

        ready = [
            identifier
            for identifier, due in self.pending
            if due <= now
        ]

        self.pending = [
            (identifier, due)
            for identifier, due in self.pending
            if due > now
        ]

        return ready


def evaluate(name, delay):

    print(f"Running scenario: {name}", flush=True)

    service = HeartbeatService(
        interval=INTERVAL,
        timeout=TIMEOUT,
        poll_interval=POLL_INTERVAL,
    )

    result = service.run(
        DURATION,
        LocalTransport(delay),
    )

    emissions = result["emissions"]
    deliveries = result["deliveries"]
    alerts = result["alerts"]
    stats = result["statistics"]

    assert len(emissions) == 4
    assert stats["registered"] == 4
    assert stats["pending"] == 0
    assert not result["running"]

    assert len({
        alert["identifier"]
        for alert in alerts
    }) == len(alerts)

    sent = {
        row["identifier"]: row["sent_at"]
        for row in emissions
    }

    intervals = [
        right["sent_at"] - left["sent_at"]
        for left, right in zip(
            emissions, emissions[1:]
        )
    ]

    scheduling_delays = [
        row["sent_at"] - row["scheduled_at"]
        for row in emissions
    ]

    delivery_delays = [
        row["observed_at"] - sent[row["identifier"]]
        for row in deliveries
    ]

    detection_delays = [
        row["detection_delay"]
        for row in alerts
    ]

    if name == "normal":

        assert stats["completed"] == 4
        assert stats["expired"] == 0
        assert stats["alerts"] == 0

    elif name == "missing":

        assert stats["completed"] == 0
        assert stats["expired"] == 4
        assert stats["alerts"] == 4
        assert not deliveries

    elif name == "late":

        assert stats["completed"] == 0
        assert stats["expired"] == 4
        assert stats["alerts"] == 4
        assert stats["late_deliveries"] == 4

    row = {
        "scenario": name,
        "configured_delivery_delay_seconds": delay,
        "statistics": stats,
        "mean_emission_interval_seconds": (
            statistics.mean(intervals)
        ),
        "maximum_scheduling_delay_ms": (
            max(scheduling_delays) * 1000
        ),
        "mean_delivery_latency_ms": (
            statistics.mean(delivery_delays) * 1000
            if delivery_delays else None
        ),
        "mean_detection_delay_ms": (
            statistics.mean(detection_delays) * 1000
            if detection_delays else None
        ),
        "maximum_detection_delay_ms": (
            max(detection_delays) * 1000
            if detection_delays else None
        ),
        "duration_seconds": result["duration_seconds"],
        "emissions": emissions,
        "deliveries": deliveries,
        "alerts": alerts,
    }

    print(
        json.dumps({
            key: value
            for key, value in row.items()
            if key not in (
                "emissions", "deliveries", "alerts"
            )
        }, indent=2),
        flush=True,
    )

    return row


def main():

    started = time.monotonic()

    results = [
        evaluate("normal", 0.25),
        evaluate("missing", None),
        evaluate("late", 1.5),
    ]

    summary = {
        "real_monotonic_clock": True,
        "autonomous_execution_loop": True,
        "simulated_local_transport": True,
        "network_transport_evaluated": False,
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
        "total_late_deliveries": sum(
            row["statistics"]["late_deliveries"]
            for row in results
        ),
        "attack_mitigation_demonstrated": False,
        "total_execution_seconds": (
            time.monotonic() - started
        ),
        "results": results,
    }

    assert summary["total_heartbeats"] == 12
    assert summary["total_alerts"] == 8
    assert summary["total_late_deliveries"] == 4

    with OUTPUT.open("x", encoding="utf-8") as f:

        json.dump(
            summary,
            f,
            indent=2,
            allow_nan=False,
        )

        f.write("\n")

    print("AUTONOMOUS_HEARTBEAT_VALIDATED")


if __name__ == "__main__":
    main()
