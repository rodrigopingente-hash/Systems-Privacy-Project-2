"""Visualizacao descritiva das capturas Shadow."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]

source = (
    ROOT / "results/metrics/lab7/"
    "shadow-capture-characterization.json"
)

data = json.loads(source.read_text(encoding="utf-8"))

items = sorted(
    [
        item for item in data["captures"]
        if item["ipat_count"] > 0
    ],
    key=lambda item: item["zero_ipat_percent"],
)

labels = [
    f"{Path(item['path']).parent.name} / "
    f"{Path(item['path']).stem}"
    for item in items
]

values = [
    item["zero_ipat_percent"]
    for item in items
]

fig, ax = plt.subplots(figsize=(7, 4.8))

ax.barh(labels, values)

ax.set_xlim(0, 105)
ax.set_xlabel("IPAT iguais a zero (%)")
ax.set_ylabel("Captura")

for index, value in enumerate(values):
    ax.text(
        value + 0.6,
        index,
        f"{value:.1f}%",
        va="center",
        fontsize=8,
    )

ax.grid(axis="x", alpha=0.25)
ax.set_axisbelow(True)

fig.tight_layout()

output = ROOT / "results/figures/lab7"
output.mkdir(parents=True, exist_ok=True)

for extension in ("png", "pdf"):
    path = output / f"shadow-capture-characterization.{extension}"

    if path.exists():
        raise FileExistsError(path)

    fig.savefig(path, dpi=300)

plt.close(fig)

print("SHADOW_FIGURES_CREATED")
