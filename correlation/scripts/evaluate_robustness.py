"""Comparacao estatistica em series numericas sinteticas."""

import csv
import json
import sys
import time

from pathlib import Path
from collections import defaultdict

import numpy as np

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "correlation/src"))

from metrics import pearson_correlation, cross_correlation
from rank_metrics import spearman_correlation

SEED = 42
REPETITIONS = 100

LENGTHS = (64, 256, 1024)
NOISE_LEVELS = (0, 0.05, 0.10, 0.25, 0.50)
RELATIONSHIPS = ("linear", "nonlinear", "independent")

OUTPUT = ROOT / "results/metrics/improved-correlation"

METHODS = {
    "pearson": pearson_correlation,
    "cross_correlation": (
        lambda x, y: cross_correlation(x, y).score
    ),
    "spearman": spearman_correlation,
}


def main():

    rng = np.random.default_rng(SEED)

    rows = []
    groups = defaultdict(list)

    for length in LENGTHS:
        for noise in NOISE_LEVELS:
            for relationship in RELATIONSHIPS:
                for repetition in range(REPETITIONS):

                    x = rng.uniform(0, 1, length)

                    if relationship == "linear":
                        y = x.copy()

                    elif relationship == "nonlinear":
                        y = np.exp(5 * x)

                    else:
                        y = rng.uniform(0, 1, length)

                    y = (y - y.mean()) / y.std()

                    y += rng.normal(0, noise, length)

                    order = rng.permutation(
                        list(METHODS)
                    )

                    for method in order:

                        start = time.perf_counter_ns()

                        score = METHODS[method](x, y)

                        elapsed = (
                            time.perf_counter_ns() - start
                        ) / 1e6

                        assert np.isfinite(score)
                        assert -1.000001 <= score <= 1.000001

                        row = {
                            "length": length,
                            "noise": noise,
                            "relationship": relationship,
                            "repetition": repetition,
                            "method": method,
                            "score": float(score),
                            "runtime_ms": elapsed,
                        }

                        rows.append(row)

                        groups[
                            length,
                            noise,
                            relationship,
                            method,
                        ].append(row)

    expected = (
        len(LENGTHS)
        * len(NOISE_LEVELS)
        * len(RELATIONSHIPS)
        * REPETITIONS
        * len(METHODS)
    )

    assert len(rows) == expected

    summaries = []

    for key, values in groups.items():

        length, noise, relationship, method = key

        scores = np.asarray([
            row["score"] for row in values
        ])

        runtimes = np.asarray([
            row["runtime_ms"] for row in values
        ])

        summaries.append({
            "length": length,
            "noise": noise,
            "relationship": relationship,
            "method": method,
            "observations": len(values),
            "mean_score": float(scores.mean()),
            "median_score": float(np.median(scores)),
            "std_score": float(scores.std(ddof=1)),
            "p05_score": float(np.quantile(scores, 0.05)),
            "p95_score": float(np.quantile(scores, 0.95)),
            "median_runtime_ms": float(
                np.median(runtimes)
            ),
        })

    assert len(summaries) == 135

    for filename, records in (
        ("robustness-evaluations.csv", rows),
        ("robustness-summary.csv", summaries),
    ):

        with (OUTPUT / filename).open(
            "x", newline="", encoding="utf-8"
        ) as stream:

            writer = csv.DictWriter(
                stream,
                fieldnames=list(records[0]),
            )

            writer.writeheader()
            writer.writerows(records)

    result = {
        "seed": SEED,
        "repetitions": REPETITIONS,
        "synthetic_pairs": len(rows) // len(METHODS),
        "metric_evaluations": len(rows),
        "experimental_groups": len(summaries),
        "lengths": LENGTHS,
        "noise_levels": NOISE_LEVELS,
        "synthetic_only": True,
        "network_evaluation_completed": False,
        "general_superiority_demonstrated": False,
        "results": summaries,
    }

    with (OUTPUT / "robustness-summary.json").open(
        "x", encoding="utf-8"
    ) as stream:

        json.dump(
            result,
            stream,
            indent=2,
            allow_nan=False,
        )

        stream.write("\n")

    print("Synthetic pairs:", result["synthetic_pairs"])
    print("Metric evaluations:", len(rows))
    print("Experimental groups:", len(summaries))

    print("\nRepresentative results:")

    for row in summaries:

        if row["length"] != 256:
            continue

        if row["noise"] not in (0, 0.25, 0.50):
            continue

        print(
            row["relationship"],
            row["noise"],
            row["method"],
            round(row["mean_score"], 6),
        )

    print("ROBUSTNESS_EVALUATION_VALIDATED")


if __name__ == "__main__":
    main()
