"""Avaliacao funcional de mecanismos defensivos sinteticos."""

import csv
import json
import random
import statistics
import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(
    0, str(ROOT / "n1-defenses/src")
)

from dummy_model import (
    SyntheticMessage,
    extend_batch,
    batch_statistics,
)

from heartbeat_model import HeartbeatMonitor


OUTPUT = ROOT / "results/metrics/n1-defenses"

SEED = 42
REPETITIONS = 100


def save_csv(name, rows):

    with (OUTPUT / name).open(
        "x", encoding="utf-8", newline=""
    ) as stream:

        writer = csv.DictWriter(
            stream,
            fieldnames=list(rows[0]),
            lineterminator="\n",
        )

        writer.writeheader()
        writer.writerows(rows)


def evaluate_dummy():

    rows = []

    for count in (0, 1, 2, 3, 5):

        for repetition in range(REPETITIONS):

            original = tuple(
                SyntheticMessage(
                    identifier=f"message-{i}",
                    payload=b"R" * 128,
                )
                for i in range(5)
            )

            result = extend_batch(
                original,
                count,
                seed=SEED + repetition,
            )

            recovered = {
                message
                for message in result
                if not message.artificial
            }

            preserved = recovered == set(original)

            assert preserved

            stats = batch_statistics(result)

            assert stats["artificial"] == count

            rows.append({
                "repetition": repetition,
                "dummy_count": count,
                "original_preserved": preserved,
                **stats,
            })

    return rows


def generate_availability_scenarios():

    rng = random.Random(SEED)

    scenarios = []

    for scenario in (
        "normal",
        "delayed",
        "interrupted",
    ):

        for repetition in range(REPETITIONS):

            if scenario == "normal":
                delay = rng.uniform(0.1, 0.8)

            elif scenario == "delayed":
                delay = rng.uniform(0.8, 6.0)

            else:
                delay = None

            scenarios.append({
                "scenario": scenario,
                "repetition": repetition,
                "delay": delay,
            })

    return scenarios


def evaluate_heartbeat():

    rows = []

    scenarios = generate_availability_scenarios()

    for timeout in (1, 2, 5):

        for case in scenarios:

            monitor = HeartbeatMonitor(timeout)

            monitor.register("heartbeat", 0)

            delay = case["delay"]

            interrupted = delay is None

            if interrupted:

                monitor.check(timeout)

            elif delay >= timeout:

                monitor.check(timeout)
                monitor.acknowledge(
                    "heartbeat", delay
                )

            else:

                monitor.acknowledge(
                    "heartbeat", delay
                )

            expired = (
                "heartbeat" in monitor.expired
            )

            detected = interrupted and expired

            false_alarm = (
                not interrupted and expired
            )

            detection_delay = (
                monitor.expired["heartbeat"][
                    "detection_delay"
                ]
                if expired
                else None
            )

            stats = monitor.statistics()

            assert stats["registered"] == 1
            assert stats["pending"] == 0

            rows.append({
                "scenario": case["scenario"],
                "repetition": case["repetition"],
                "timeout_seconds": timeout,
                "simulated_delay_seconds": delay,
                "interrupted": interrupted,
                "expired": expired,
                "correct_detection": detected,
                "false_alarm": false_alarm,
                "detection_delay_seconds": detection_delay,
            })

    return rows


def summarize_dummy(rows):

    summary = []

    for count in (0, 1, 2, 3, 5):

        group = [
            row for row in rows
            if row["dummy_count"] == count
        ]

        summary.append({
            "dummy_count": count,
            "experiments": len(group),
            "preservation_percent": (
                100 * sum(
                    r["original_preserved"]
                    for r in group
                ) / len(group)
            ),
            "mean_overhead_percent": statistics.mean(
                r["overhead_percent"]
                for r in group
            ),
        })

    return summary


def summarize_heartbeat(rows):

    summary = []

    for timeout in (1, 2, 5):

        group = [
            row for row in rows
            if row["timeout_seconds"] == timeout
        ]

        interrupted = [
            row for row in group
            if row["interrupted"]
        ]

        delivered = [
            row for row in group
            if not row["interrupted"]
        ]

        detections = [
            row["detection_delay_seconds"]
            for row in interrupted
            if row["correct_detection"]
        ]

        summary.append({
            "timeout_seconds": timeout,
            "experiments": len(group),
            "interruptions": len(interrupted),
            "delivered": len(delivered),
            "detection_percent": (
                100 * len(detections)
                / len(interrupted)
            ),
            "false_alarm_percent": (
                100 * sum(
                    r["false_alarm"]
                    for r in delivered
                ) / len(delivered)
            ),
            "mean_detection_delay_seconds": (
                statistics.mean(detections)
                if detections
                else None
            ),
        })

    return summary


def main():

    dummy = evaluate_dummy()
    heartbeat = evaluate_heartbeat()

    assert len(dummy) == 500
    assert len(heartbeat) == 900

    dummy_summary = summarize_dummy(dummy)

    heartbeat_summary = summarize_heartbeat(
        heartbeat
    )

    assert all(
        r["preservation_percent"] == 100
        for r in dummy_summary
    )

    assert all(
        r["detection_percent"] == 100
        for r in heartbeat_summary
    )

    save_csv("dummy-evaluations.csv", dummy)

    save_csv(
        "heartbeat-evaluations.csv",
        heartbeat,
    )

    save_csv(
        "dummy-summary.csv",
        dummy_summary,
    )

    save_csv(
        "heartbeat-summary.csv",
        heartbeat_summary,
    )

    result = {
        "seed": SEED,
        "dummy_experiments": len(dummy),
        "heartbeat_experiments": len(heartbeat),
        "synthetic_only": True,
        "network_integration_evaluated": False,
        "attack_evaluated": False,
        "anonymity_improvement_demonstrated": False,
        "dummy_summary": dummy_summary,
        "heartbeat_summary": heartbeat_summary,
    }

    with (OUTPUT / "defense-summary.json").open(
        "x", encoding="utf-8"
    ) as stream:

        json.dump(
            result,
            stream,
            indent=2,
            allow_nan=False,
        )

        stream.write("\n")

    print(json.dumps(result, indent=2))

    print("DEFENSE_EXPERIMENTS_VALIDATED")


if __name__ == "__main__":
    main()
