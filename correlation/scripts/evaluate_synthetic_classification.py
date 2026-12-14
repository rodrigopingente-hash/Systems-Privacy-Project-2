"""Benchmark de associacao em series numericas sinteticas."""

import csv
import json
import sys
import time

from pathlib import Path

import numpy as np

from scipy.stats import rankdata

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "correlation/src"))

from metrics import pearson_correlation, cross_correlation
from rank_metrics import spearman_correlation

OUTPUT = (
    ROOT / "results/metrics/improved-correlation/"
    "synthetic-classification"
)

FIGURES = (
    ROOT / "results/figures/improved-correlation/"
    "synthetic-classification"
)

LENGTH = 256

NOISE_LEVELS = (0.05, 0.25, 0.50)

STRENGTHS = (0.10, 0.25, 0.50, 0.75, 1.00)

METHODS = {
    "pearson": pearson_correlation,
    "cross_correlation": (
        lambda x, y: cross_correlation(x, y).score
    ),
    "spearman": spearman_correlation,
}


def standardize(values):

    return (values - values.mean()) / values.std()


def generate_dataset(seed, repetitions, split):

    rng = np.random.default_rng(seed)

    rows = []

    pair_id = 0

    for noise in NOISE_LEVELS:

        for strength in STRENGTHS:

            for relationship, multiplier in (
                ("linear", 1),
                ("nonlinear", 1),
                ("independent", 2),
            ):

                for _ in range(repetitions * multiplier):

                    x = rng.uniform(0, 1, LENGTH)

                    independent = standardize(
                        rng.normal(0, 1, LENGTH)
                    )

                    if relationship == "linear":

                        signal = standardize(x)

                    elif relationship == "nonlinear":

                        signal = standardize(np.exp(5 * x))

                    else:

                        signal = independent.copy()

                    if relationship == "independent":

                        y = independent.copy()

                    else:

                        y = (
                            strength * signal
                            + np.sqrt(1 - strength ** 2)
                            * independent
                        )

                    y += rng.normal(0, noise, LENGTH)

                    pair_id += 1

                    label = int(
                        relationship != "independent"
                    )

                    for method in METHODS:

                        start = time.perf_counter_ns()

                        score = METHODS[method](x, y)

                        runtime = (
                            time.perf_counter_ns() - start
                        ) / 1e6

                        assert np.isfinite(score)
                        assert -1.000001 <= score <= 1.000001

                        rows.append({
                            "split": split,
                            "pair_id": pair_id,
                            "relationship": relationship,
                            "noise": noise,
                            "strength": strength,
                            "label": label,
                            "method": method,
                            "score": float(score),
                            "runtime_ms": runtime,
                        })

    return rows


def arrays(rows, method):

    selected = [
        row for row in rows
        if row["method"] == method
    ]

    labels = np.asarray([
        row["label"] for row in selected
    ])

    scores = np.asarray([
        row["score"] for row in selected
    ])

    return labels, scores


def confusion(labels, scores, threshold):

    predicted = scores >= threshold

    tp = int(np.sum((labels == 1) & predicted))
    fp = int(np.sum((labels == 0) & predicted))
    tn = int(np.sum((labels == 0) & ~predicted))
    fn = int(np.sum((labels == 1) & ~predicted))

    return tp, fp, tn, fn


def divide(numerator, denominator):

    return numerator / denominator if denominator else 0.0


def statistics(labels, scores, threshold):

    tp, fp, tn, fn = confusion(
        labels, scores, threshold
    )

    tpr = divide(tp, tp + fn)
    fpr = divide(fp, fp + tn)

    precision = divide(tp, tp + fp)

    return {
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn,
        "tpr": tpr,
        "fpr": fpr,
        "accuracy": divide(
            tp + tn, tp + fp + tn + fn
        ),
        "precision": precision,
        "f1": divide(
            2 * precision * tpr,
            precision + tpr
        ),
        "balanced_accuracy": (
            tpr + 1 - fpr
        ) / 2,
    }


def calculate_auc(labels, scores):

    ranks = rankdata(scores, method="average")

    positive = labels == 1

    n_positive = int(np.sum(positive))
    n_negative = len(labels) - n_positive

    assert n_positive > 0
    assert n_negative > 0

    return float(
        (
            ranks[positive].sum()
            - n_positive * (n_positive + 1) / 2
        )
        / (n_positive * n_negative)
    )


def roc_curve(labels, scores):

    thresholds = np.concatenate((
        [np.inf],
        np.sort(np.unique(scores))[::-1],
        [-np.inf],
    ))

    fpr = []
    tpr = []

    for threshold in thresholds:

        result = statistics(
            labels, scores, threshold
        )

        fpr.append(result["fpr"])
        tpr.append(result["tpr"])

    return np.asarray(fpr), np.asarray(tpr)


def calibration_threshold(labels, scores):

    candidates = np.concatenate((
        np.unique(scores),
        [np.nextafter(scores.max(), np.inf)],
    ))

    best_threshold = None
    best_key = None

    for threshold in candidates:

        result = statistics(
            labels, scores, threshold
        )

        key = (
            result["tpr"] - result["fpr"],
            -result["fpr"],
            float(threshold),
        )

        if best_key is None or key > best_key:

            best_key = key
            best_threshold = float(threshold)

    return best_threshold


def write_csv(path, rows):

    with path.open(
        "x", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0]),
            lineterminator="\n",
        )

        writer.writeheader()
        writer.writerows(rows)


def save_figure(fig, name):

    fig.tight_layout()

    for extension in ("png", "pdf"):

        path = FIGURES / f"{name}.{extension}"

        if path.exists():
            raise FileExistsError(path)

        fig.savefig(path, dpi=300)

    plt.close(fig)


def main():

    OUTPUT.mkdir(parents=True, exist_ok=False)
    FIGURES.mkdir(parents=True, exist_ok=False)

    calibration = generate_dataset(
        42, 10, "calibration"
    )

    evaluation = generate_dataset(
        43, 20, "evaluation"
    )

    assert len(calibration) == 1800
    assert len(evaluation) == 3600

    summaries = []

    fig_roc, ax_roc = plt.subplots(figsize=(6, 5))

    for method in METHODS:

        cal_labels, cal_scores = arrays(
            calibration, method
        )

        labels, scores = arrays(
            evaluation, method
        )

        assert len(labels) == 1200
        assert np.sum(labels == 1) == 600
        assert np.sum(labels == 0) == 600

        threshold = calibration_threshold(
            cal_labels, cal_scores
        )

        result = statistics(
            labels, scores, threshold
        )

        auc = calculate_auc(labels, scores)

        runtimes = [
            row["runtime_ms"]
            for row in evaluation
            if row["method"] == method
        ]

        summary = {
            "method": method,
            "threshold": threshold,
            "calibration_pairs": len(cal_labels),
            "evaluation_pairs": len(labels),
            **result,
            "auc": auc,
            "median_runtime_ms": float(
                np.median(runtimes)
            ),
        }

        assert (
            result["tp"] + result["fn"] == 600
        )

        assert (
            result["fp"] + result["tn"] == 600
        )

        assert 0 <= auc <= 1

        summaries.append(summary)

        fpr, tpr = roc_curve(labels, scores)

        ax_roc.plot(
            fpr,
            tpr,
            label=f"{method} (AUC={auc:.3f})",
        )

    _, pearson_scores = arrays(
        evaluation, "pearson"
    )

    _, cross_scores = arrays(
        evaluation, "cross_correlation"
    )

    assert np.allclose(
        pearson_scores,
        cross_scores,
        rtol=0,
        atol=1e-12,
    )

    ax_roc.plot(
        [0, 1], [0, 1],
        linestyle="--",
        color="gray",
        label="Referência aleatória",
    )

    ax_roc.set_xlabel("Taxa de falsos positivos")
    ax_roc.set_ylabel("Taxa de verdadeiros positivos")
    ax_roc.legend(fontsize=8)
    ax_roc.grid(alpha=0.2)

    save_figure(fig_roc, "roc")

    fig, ax = plt.subplots(figsize=(7, 4.5))

    indicators = (
        "accuracy", "precision", "f1", "auc"
    )

    positions = np.arange(len(indicators))

    width = 0.24

    for index, result in enumerate(summaries):

        ax.bar(
            positions + (index - 1) * width,
            [result[key] for key in indicators],
            width,
            label=result["method"],
        )

    ax.set_xticks(
        positions,
        ["Accuracy", "Precision", "F1", "AUC"],
    )

    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Valor")
    ax.legend(fontsize=8)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    save_figure(fig, "metric-comparison")

    write_csv(
        OUTPUT / "calibration.csv",
        calibration,
    )

    write_csv(
        OUTPUT / "evaluation.csv",
        evaluation,
    )

    write_csv(
        OUTPUT / "summary.csv",
        summaries,
    )

    result = {
        "synthetic_only": True,
        "network_evaluation_completed": False,
        "calibration_seed": 42,
        "evaluation_seed": 43,
        "sequence_length": LENGTH,
        "noise_levels": NOISE_LEVELS,
        "association_strengths": STRENGTHS,
        "calibration_pairs": 600,
        "evaluation_pairs": 1200,
        "metric_evaluations": 5400,
        "threshold_selection": "calibration_only",
        "calibration_criterion": "youden_j",
        "equal_length_sequences": True,
        "cross_correlation_equals_pearson": True,
        "results": summaries,
    }

    with (OUTPUT / "summary.json").open(
        "x", encoding="utf-8"
    ) as file:

        json.dump(
            result,
            file,
            indent=2,
            allow_nan=False,
        )

        file.write("\n")

    print(json.dumps(result, indent=2))

    print("SYNTHETIC_CLASSIFICATION_VALIDATED")


if __name__ == "__main__":
    main()
