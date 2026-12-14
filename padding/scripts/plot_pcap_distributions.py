"""Representação gráfica dos resultados distribucionais."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]

source = ROOT / "results/metrics/padding/pcap-distributions.json"
target = ROOT / "results/figures/padding"

target.mkdir(parents=True, exist_ok=True)

data = json.loads(source.read_text(encoding="utf-8"))

rows = data["results"]
original = rows[0]
strategies = rows[1:]

assert len(strategies) == 3

def save(fig, name):
    for extension in ("png", "pdf"):
        path = target / f"{name}.{extension}"

        if path.exists():
            raise FileExistsError(path)

        fig.savefig(path, dpi=300, bbox_inches="tight")

    plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))

for row in strategies:
    x = row["packet_overhead_percent"]
    y = row["wasserstein_distance_seconds"] * 1000

    ax.scatter(x, y, s=60)

    ax.annotate(
        row["strategy"].capitalize(),
        (x, y),
        xytext=(0, 9),
        textcoords="offset points",
        ha="center",
    )

ax.set_xlabel("Overhead de pacotes (%)")
ax.set_ylabel("Distância de Wasserstein (ms)")
ax.set_xlim(0, 85)
ax.set_ylim(0, 260)
ax.grid(alpha=0.25)

save(fig, "pcap-distribution-tradeoff")

fig, ax = plt.subplots(figsize=(6, 4))

names = [r["strategy"].capitalize() for r in rows]

values = [
    r["maximum_ipat_seconds"] * 1000
    for r in rows
]

ax.bar(names, values)

ax.set_ylabel("IPAT máximo (ms)")
ax.grid(axis="y", alpha=0.25)

save(fig, "pcap-maximum-ipat")

print("DISTRIBUTION_FIGURES_GENERATED: 4")
