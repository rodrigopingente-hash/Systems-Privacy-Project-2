"""Comparacao estatistica de series numericas artificiais."""

import csv
import json
import sys
import time
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "correlation/src"))

from metrics import pearson_correlation, cross_correlation
from rank_metrics import spearman_correlation

SEED = 42
REPETITIONS = 100
LENGTH = 256

METRICS = ROOT / "results/metrics/improved-correlation"
FIGURES = ROOT / "results/figures/improved-correlation"

SCENARIOS = (
    "identical",
    "linear",
    "nonlinear",
    "noise",
    "independent",
    "constant",
)

METHODS = {
    "Pearson": pearson_correlation,
    "Cross-Correlation": (
        lambda x, y: cross_correlation(x, y).score
    ),
    "Spearman": spearman_correlation,
}


def generate_pair(scenario, rng):

    x = rng.uniform(0, 1, LENGTH)

    if scenario == "identical":
        y = x.copy()

    elif scenario == "linear":
        y = 3 * x + 2

    elif scenario == "nonlinear":
        y = np.exp(5 * x)

    elif scenario == "noise":
        y = x + rng.normal(0, 0.1, LENGTH)

    elif scenario == "independent":
        y = rng.uniform(0, 1, LENGTH)

    elif scenario == "constant":
        y = np.ones(LENGTH)

    else:
        raise ValueError("Unknown scenario")

    return x, y


def evaluate():

    rng = np.random.default_rng(SEED)

    rows = []

    for scenario in SCENARIOS:

        for repetition in range(REPETITIONS):

            x, y = generate_pair(scenario, rng)

            for method, function in METHODS.items():

                start = time.perf_counter_ns()

                score = None
                error = None

                try:
                    score = float(function(x, y))

                    if not np.isfinite(score):
                        raise ValueError("Non-finite score")

                except ValueError as exc:
                    score = None
                    error = str(exc)

                elapsed = time.perf_counter_ns() - start

                rows.append({
                    "scenario": scenario,
                    "repetition": repetition,
                    "method": method,
                    "score": score,
                    "defined": score is not None,
                    "runtime_ns": elapsed,
                    "error": error,
                })

    return rows


def summarize(rows):

    summaries = []

    for scenario in SCENARIOS:

        for method in METHODS:

            group = [
                row for row in rows
                if row["scenario"] == scenario
                and row["method"] == method
            ]

            scores = [
                row["score"] for row in group
                if row["defined"]
            ]

            runtimes = [
                row["runtime_ns"] / 1e6
                for row in group
                if row["defined"]
            ]

            summaries.append({
                "scenario": scenario,
                "method": method,
                "evaluations": len(group),
                "defined": len(scores),
                "undefined": len(group) - len(scores),
                "mean_score": (
                    float(np.mean(scores))
                    if scores else None
                ),
                "std_score": (
                    float(np.std(scores, ddof=1))
                    if len(scores) > 1 else None
                ),
                "median_runtime_ms": (
                    float(np.median(runtimes))
                    if runtimes else None
                ),
            })

    return summaries


def validate(rows, summaries):

    assert len(rows) == 1800
    assert len(summaries) == 18

    assert sum(
        row["defined"] for row in rows
    ) == 1500

    assert all(
        -1.000000001 <= row["score"] <= 1.000000001
        for row in rows
        if row["defined"]
    )

    for row in rows:

        if row["scenario"] in ("identical", "linear"):
            assert np.isclose(row["score"], 1)

        if row["scenario"] == "constant":
            assert not row["defined"]

        if (
            row["scenario"] == "nonlinear"
            and row["method"] == "Spearman"
        ):
            assert np.isclose(row["score"], 1)

    print("SYNTHETIC_RESULTS_VALIDATED")


def save_csv(path, rows):

    with path.open("x", encoding="utf-8", newline="") as stream:

        writer = csv.DictWriter(
            stream,
            fieldnames=list(rows[0]),
            lineterminator="\n",
        )

        writer.writeheader()
        writer.writerows(rows)


def save_figure(fig, name):

    for extension in ("png", "pdf"):

        path = FIGURES / f"{name}.{extension}"

        with path.open("xb") as stream:

            fig.savefig(
                stream,
                format=extension,
                dpi=300,
                bbox_inches="tight",
            )

    plt.close(fig)


def plot(summaries):

    scenarios = SCENARIOS[:-1]

    positions = np.arange(len(scenarios))

    width = 0.25

    fig, ax = plt.subplots(figsize=(10, 5))

    for index, method in enumerate(METHODS):

        group = [
            next(
                row for row in summaries
                if row["scenario"] == scenario
                and row["method"] == method
            )
            for scenario in scenarios
        ]

        ax.bar(
            positions + (index - 1) * width,
            [row["mean_score"] for row in group],
            width,
            yerr=[row["std_score"] for row in group],
            capsize=3,
            label=method,
        )

    ax.set_xticks(positions, scenarios)
    ax.set_ylabel("Mean correlation coefficient")
    ax.set_ylim(-0.2, 1.15)
    ax.set_title("Synthetic numerical series comparison")
    ax.legend()
    ax.grid(axis="y", alpha=0.25)

    save_figure(fig, "synthetic-score-comparison")

    fig, ax = plt.subplots(figsize=(10, 5))

    for index, method in enumerate(METHODS):

        group = [
            next(
                row for row in summaries
                if row["scenario"] == scenario
                and row["method"] == method
            )
            for scenario in scenarios
        ]

        ax.bar(
            positions + (index - 1) * width,
            [
                row["median_runtime_ms"]
                for row in group
            ],
            width,
            label=method,
        )

    ax.set_xticks(positions, scenarios)
    ax.set_ylabel("Median runtime (ms)")
    ax.set_title("Exploratory computational cost")
    ax.legend()
    ax.grid(axis="y", alpha=0.25)

    save_figure(fig, "synthetic-runtime-comparison")


def main():

    rows = evaluate()
    summaries = summarize(rows)

    validate(rows, summaries)

    save_csv(
        METRICS / "synthetic-evaluations.csv",
        rows,
    )

    save_csv(
        METRICS / "synthetic-summary.csv",
        summaries,
    )

    result = {
        "seed": SEED,
        "sequence_length": LENGTH,
        "repetitions_per_scenario": REPETITIONS,
        "scenarios": len(SCENARIOS),
        "synthetic_experiments": 600,
        "metric_evaluations": len(rows),
        "defined_results": 1500,
        "undefined_results": 300,
        "network_experiment": False,
        "summaries": summaries,
    }

    with (
        METRICS / "synthetic-summary.json"
    ).open("x", encoding="utf-8") as stream:

        json.dump(
            result,
            stream,
            indent=2,
            allow_nan=False,
        )

        stream.write("\n")

    plot(summaries)

    for row in summaries:

        print(
            row["scenario"],
            row["method"],
            "mean:", row["mean_score"],
            "std:", row["std_score"],
            "median_ms:", row["median_runtime_ms"],
            "undefined:", row["undefined"],
        )

    print("TOTAL_EXPERIMENTS: 600")
    print("TOTAL_EVALUATIONS: 1800")
    print("DEFINED_RESULTS: 1500")
    print("UNDEFINED_RESULTS: 300")


if __name__ == "__main__":
    main()
