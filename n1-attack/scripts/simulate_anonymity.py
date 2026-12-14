"""Simulacao estatistica de candidatos abstratos e equiprovaveis."""

import csv
import json
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "n1-attack/src"))

from anonymity_model import evaluate_anonymity

SEED = 42
TRIALS = 1000
Z = 1.959963984540054


def wilson_interval(successes, trials):
    p = successes / trials

    denominator = 1 + Z**2 / trials

    center = (
        p + Z**2 / (2 * trials)
    ) / denominator

    margin = (
        Z * math.sqrt(
            p * (1 - p) / trials
            + Z**2 / (4 * trials**2)
        )
    ) / denominator

    return (
        max(0.0, center - margin),
        min(1.0, center + margin),
    )


def main():
    rng = random.Random(SEED)

    rows = []

    for threshold in (3, 5, 10, 20):
        for known in range(threshold):

            model = evaluate_anonymity(
                threshold, known
            )

            theoretical = model[
                "identification_probability"
            ]

            successes = sum(
                rng.random() < theoretical
                for _ in range(TRIALS)
            )

            observed = successes / TRIALS

            lower, upper = wilson_interval(
                successes, TRIALS
            )

            rows.append({
                **model,
                "trials": TRIALS,
                "successes": successes,
                "simulated_probability": observed,
                "absolute_error": abs(
                    observed - theoretical
                ),
                "ci95_lower": lower,
                "ci95_upper": upper,
                "theoretical_inside_ci": (
                    lower - 1e-12
                    <= theoretical
                    <= upper + 1e-12
                ),
            })

    assert len(rows) == 38

    assert sum(
        row["trials"] for row in rows
    ) == 38000

    assert all(
        0 <= row["simulated_probability"] <= 1
        for row in rows
    )

    assert all(
        row["successes"] == TRIALS
        for row in rows
        if row["anonymity_set"] == 1
    )

    summary = {
        "method": "bernoulli_monte_carlo",
        "seed": SEED,
        "scenarios": len(rows),
        "trials_per_scenario": TRIALS,
        "total_trials": len(rows) * TRIALS,
        "confidence_interval": "Wilson 95%",
        "mean_absolute_error": (
            sum(r["absolute_error"] for r in rows)
            / len(rows)
        ),
        "maximum_absolute_error": max(
            r["absolute_error"] for r in rows
        ),
        "intervals_containing_theoretical": sum(
            r["theoretical_inside_ci"]
            for r in rows
        ),
        "network_experiment": False,
        "attack_evaluated": False,
    }

    output = ROOT / "results/metrics/lab8"

    with (output / "anonymity-simulation.csv").open(
        "x", encoding="utf-8", newline=""
    ) as stream:

        writer = csv.DictWriter(
            stream,
            fieldnames=list(rows[0]),
            lineterminator="\n",
        )

        writer.writeheader()
        writer.writerows(rows)

    with (output / "anonymity-simulation.json").open(
        "x", encoding="utf-8"
    ) as stream:

        json.dump(summary, stream, indent=2)
        stream.write("\n")

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
