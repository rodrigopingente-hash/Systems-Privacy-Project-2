from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

SOURCE = (
    ROOT / "results/metrics/padding/stability/summary.csv"
)

OUTPUT = (
    ROOT / "report/figures/stability-bursty.pdf"
)

plt.rcParams.update({
    "pdf.fonttype": 42,
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.labelsize": 11,
    "axes.titlesize": 11,
    "legend.fontsize": 10,
})

frame = pd.read_csv(SOURCE)

subset = frame[frame["profile"] == "bursty"]

if len(subset) != 9:
    raise RuntimeError("Numero inesperado de resultados")

labels = {
    "Random": "Aleatório",
    "Constant": "Constante",
    "Adaptive": "Adaptativo",
}

fig, ax = plt.subplots(figsize=(6.2, 4.5))

for method, label in labels.items():

    selected = subset[
        subset["method"] == method
    ].sort_values("overhead_percent_mean")

    if len(selected) != 3:
        raise RuntimeError(
            f"Numero inesperado de valores: {method}"
        )

    x = selected["overhead_percent_mean"]

    y = selected["wasserstein_seconds_mean"] * 1000

    error = (
        selected["wasserstein_seconds_ci95_upper"]
        - selected["wasserstein_seconds_mean"]
    ) * 1000

    ax.errorbar(
        x,
        y,
        yerr=error,
        marker="o",
        capsize=3,
        label=label,
    )

ax.set_xlabel("Overhead em eventos (%)")
ax.set_ylabel("Distância de Wasserstein (ms)")
ax.set_title("Perfil sintético em rajadas")

formatter = FuncFormatter(
    lambda value, _: f"{value:g}".replace(".", ",")
)

ax.xaxis.set_major_formatter(formatter)
ax.yaxis.set_major_formatter(formatter)

ax.grid(alpha=0.25)
ax.legend()

fig.tight_layout()

with OUTPUT.open("xb") as stream:
    fig.savefig(
        stream,
        format="pdf",
        bbox_inches="tight",
    )

plt.close(fig)

print("EDITORIAL_PADDING_FIGURE_SUCCESS")
print(OUTPUT)
