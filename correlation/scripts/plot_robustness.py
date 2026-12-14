"""Visualizacao dos resultados experimentais existentes."""

from pathlib import Path
import json

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

METRICS = ROOT / "results/metrics/improved-correlation"
FIGURES = ROOT / "results/figures/improved-correlation"

df = pd.read_csv(METRICS / "robustness-summary.csv")

assert len(df) == 135
assert (df["observations"] == 100).all()

methods = {
    "pearson": "Pearson",
    "cross_correlation": "Cross-Correlation",
    "spearman": "Spearman",
}

for relationship in ("linear", "nonlinear", "independent"):

    fig, axes = plt.subplots(
        1, 3,
        figsize=(11, 3.8),
        sharey=True,
    )

    for ax, length in zip(axes, (64, 256, 1024)):

        subset = df[
            (df["length"] == length)
            & (df["relationship"] == relationship)
        ]

        for method, label in methods.items():

            values = subset[
                subset["method"] == method
            ].sort_values("noise")

            assert len(values) == 5

            ax.plot(
                values["noise"],
                values["mean_score"],
                marker="o",
                linestyle=(
                    "--" if method == "cross_correlation"
                    else "-"
                ),
                label=label,
            )

        ax.set_title(f"N = {length}")
        ax.set_xlabel("Intensidade do ruído")
        ax.grid(alpha=0.25)

    axes[0].set_ylabel("Coeficiente médio")
    axes[-1].legend(fontsize=8)

    fig.tight_layout()

    for extension in ("png", "pdf"):

        path = FIGURES / (
            f"robustness-{relationship}.{extension}"
        )

        with path.open("xb") as stream:
            fig.savefig(
                stream,
                format=extension,
                dpi=180,
                bbox_inches="tight",
            )

    plt.close(fig)

    print("FIGURE OK:", relationship)

pivot = df.pivot(
    index=["length", "noise", "relationship"],
    columns="method",
    values="mean_score",
)

assert len(pivot) == 45

baseline_difference = float(
    (pivot["pearson"] - pivot["cross_correlation"])
    .abs().max()
)

assert baseline_difference < 1e-12

summary = {
    "synthetic_pairs": 4500,
    "metric_evaluations": 13500,
    "experimental_groups": 135,
    "configurations": len(pivot),
    "maximum_baseline_difference": baseline_difference,
    "figures_generated": 3,
    "synthetic_only": True,
    "network_evaluation_completed": False,
    "general_superiority_demonstrated": False,
}

with (METRICS / "robustness-comparison.json").open(
    "x", encoding="utf-8"
) as stream:
    json.dump(summary, stream, indent=2)
    stream.write("\n")

print(json.dumps(summary, indent=2))
print("ROBUSTNESS_FIGURES_VALIDATED")
