"""Controlled identification benchmark using synthetic numerical series."""

import json
from pathlib import Path
from time import perf_counter

import numpy as np

from metrics import pearson_correlation, cross_correlation
from rank_metrics import spearman_correlation


SEED = 20261215
N = 20
LENGTH = 256
REPETITIONS = 30
NOISE_LEVELS = (0.05, 0.25, 0.50)

METHODS = {
    "pearson": pearson_correlation,
    "cross_correlation": lambda x, y: cross_correlation(x, y).score,
    "spearman": spearman_correlation,
}


def main():
    rng = np.random.default_rng(SEED)

    result = {
        "dataset": "synthetic numerical sequences",
        "seed": SEED,
        "candidates": N,
        "sequence_length": LENGTH,
        "repetitions": REPETITIONS,
        "random_baseline": 1 / N,
        "results": [],
    }

    for noise in NOISE_LEVELS:
        counters = {
            name: {
                "correct": 0,
                "incorrect": 0,
                "ties": 0,
                "undefined_queries": 0,
                "undefined_comparisons": 0,
                "runtime_seconds": 0.0,
            }
            for name in METHODS
        }

        for repetition in range(REPETITIONS):
            references = rng.normal(size=(N, LENGTH))

            candidates = (
                references
                + rng.normal(0, noise, size=(N, LENGTH))
            )

            permutation = rng.permutation(N)
            candidates = candidates[permutation]

            for name, method in METHODS.items():
                counter = counters[name]
                start = perf_counter()

                for index, reference in enumerate(references):
                    scores = []

                    for candidate in candidates:
                        try:
                            scores.append(
                                float(method(reference, candidate))
                            )
                        except ValueError:
                            scores.append(np.nan)
                            counter["undefined_comparisons"] += 1

                    scores = np.asarray(scores)

                    if not np.all(np.isfinite(scores)):
                        counter["undefined_queries"] += 1
                        continue

                    winners = np.flatnonzero(
                        np.isclose(
                            scores,
                            scores.max(),
                            rtol=0,
                            atol=1e-12
                        )
                    )

                    if len(winners) != 1:
                        counter["ties"] += 1
                    elif permutation[winners[0]] == index:
                        counter["correct"] += 1
                    else:
                        counter["incorrect"] += 1

                counter["runtime_seconds"] += (
                    perf_counter() - start
                )

        total = N * REPETITIONS

        for name, counter in counters.items():
            accounted = sum(
                counter[key]
                for key in (
                    "correct",
                    "incorrect",
                    "ties",
                    "undefined_queries"
                )
            )

            assert accounted == total

            row = {
                "method": name,
                "noise": noise,
                "queries": total,
                "comparisons": total * N,
                **counter,
                "top1_percentage": (
                    100 * counter["correct"] / total
                ),
            }

            result["results"].append(row)

            print(
                f"{name:20s} noise={noise:.2f} "
                f"Top1={row['top1_percentage']:.2f}% "
                f"ties={row['ties']} "
                f"undefined={row['undefined_queries']}"
            )

    result["limitations"] = [
        "Synthetic numerical sequences only",
        "Linear additive noise model",
        "Equal sequence lengths",
        "Cross-correlation restricted to zero lag",
        "No Tor flow correspondence",
        "No real-world identification claims",
        "No statistical significance assessment"
    ]

    output = Path(
        "results/metrics/improved-correlation/"
        "synthetic-top1.json"
    )

    with output.open("x", encoding="utf-8") as file:
        json.dump(result, file, indent=2, allow_nan=False)
        file.write("\n")


if __name__ == "__main__":
    main()
