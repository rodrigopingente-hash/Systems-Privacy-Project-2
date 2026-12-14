"""Consolidacao descritiva dos resultados existentes."""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
METRICS = ROOT / "results/metrics/improved-correlation"

df = pd.read_csv(METRICS / "robustness-summary.csv")

assert len(df) == 135

pivot = df.pivot(
    index=["length", "noise", "relationship"],
    columns="method",
    values="mean_score",
)

assert len(pivot) == 45

results = {}

for relationship in ("linear", "nonlinear", "independent"):

    subset = pivot.xs(
        relationship,
        level="relationship",
    )

    difference = subset["spearman"] - subset["pearson"]

    results[relationship] = {
        "configurations": len(subset),
        "mean_coefficient_difference": float(
            difference.mean()
        ),
        "minimum_coefficient_difference": float(
            difference.min()
        ),
        "maximum_coefficient_difference": float(
            difference.max()
        ),
    }

runtime = (
    df.groupby("method")["median_runtime_ms"]
    .median()
    .to_dict()
)

summary = {
    "synthetic_pairs": 4500,
    "metric_evaluations": 13500,
    "configurations": 45,
    "coefficient_comparison": results,
    "median_of_group_runtime_medians_ms": runtime,
    "maximum_pearson_cross_difference": float(
        (pivot["pearson"] - pivot["cross_correlation"])
        .abs().max()
    ),
    "statistical_significance_demonstrated": False,
    "network_identification_evaluated": False,
    "general_superiority_demonstrated": False,
}

with (METRICS / "robustness-final-summary.json").open(
    "x", encoding="utf-8"
) as stream:
    json.dump(
        summary,
        stream,
        indent=2,
        allow_nan=False,
    )
    stream.write("\n")

print(json.dumps(summary, indent=2))
print("SCIENTIFIC_SUMMARY_VALIDATED")
