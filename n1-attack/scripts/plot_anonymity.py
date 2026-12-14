"""Visualizacao dos resultados analiticos de anonimato."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]

source = ROOT / "results/metrics/lab8/anonymity-model.csv"
output = ROOT / "results/figures/lab8"

with source.open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))

assert len(rows) == 38

output.mkdir(parents=True, exist_ok=True)

thresholds = (3, 5, 10, 20)

metrics = (
    (
        "identification_probability",
        "Probabilidade de identificacao",
        "anonymity-probability",
    ),
    (
        "entropy_bits",
        "Entropia (bits)",
        "anonymity-entropy",
    ),
)

for metric, ylabel, filename in metrics:

    fig, ax = plt.subplots(figsize=(6.4, 4))

    for n in thresholds:
        selected = [
            row for row in rows
            if int(row["threshold"]) == n
        ]

        x = [
            int(row["known_messages"]) / n
            for row in selected
        ]

        y = [float(row[metric]) for row in selected]

        ax.plot(x, y, marker="o", label=f"N={n}")

    ax.set_xlabel("Fracao de mensagens conhecidas")
    ax.set_ylabel(ylabel)
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()

    for extension in ("png", "pdf"):
        path = output / f"{filename}.{extension}"

        with path.open("xb") as stream:
            fig.savefig(
                stream,
                format=extension,
                dpi=300,
                bbox_inches="tight",
            )

        print(f"CREATED: {path.name}")

    plt.close(fig)
