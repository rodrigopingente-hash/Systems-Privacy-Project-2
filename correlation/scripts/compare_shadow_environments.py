import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

metrics = Path("results/metrics/lab7")
figures = Path("results/figures/lab7")

simple = json.loads(
    (metrics / "shadow-ipat-summary.json")
    .read_text(encoding="utf-8")
)

pilot = json.loads(
    (metrics / "tornet-pilot-characterization.json")
    .read_text(encoding="utf-8")
)

groups = {
    "markovclient": [],
    "perfclient": []
}

for capture in pilot["captures"]:

    host = Path(capture["capture"]).parent.name

    for group in groups:
        if host.startswith(group):
            groups[group].append(capture)

comparison = {
    "simple_network_zero_ipat_percentage":
        simple["zero_ipat_percentage"],

    "tornet_pilot_zero_ipat_percentage":
        pilot["zero_ipat_percentage"],

    "difference_percentage_points":
        simple["zero_ipat_percentage"]
        - pilot["zero_ipat_percentage"],

    "client_groups": {}
}

for group, captures in groups.items():

    intervals = sum(
        item["ipat_count"] for item in captures
    )

    zeros = sum(
        item["zero_ipat_count"] for item in captures
    )

    comparison["client_groups"][group] = {
        "captures": len(captures),
        "ipat_count": intervals,
        "zero_ipat_count": zeros,
        "zero_ipat_percentage": (
            100 * zeros / intervals
            if intervals else None
        )
    }

assert sum(
    len(items) for items in groups.values()
) == len(pilot["captures"])

output = metrics / "shadow-environment-comparison.json"

with output.open("x", encoding="utf-8") as file:
    json.dump(comparison, file, indent=2, allow_nan=False)
    file.write("\n")

print(json.dumps(comparison, indent=2))

labels = [
    "Shadow Tor + TGen",
    "Tornettools 1%",
    "Markov Client",
    "Performance Client"
]

values = [
    simple["zero_ipat_percentage"],
    pilot["zero_ipat_percentage"],
    comparison["client_groups"]["markovclient"]
        ["zero_ipat_percentage"],
    comparison["client_groups"]["perfclient"]
        ["zero_ipat_percentage"]
]

fig, ax = plt.subplots(figsize=(8, 4.5))

bars = ax.barh(labels, values)

ax.bar_label(
    bars,
    labels=[f"{v:.2f}%" for v in values],
    padding=4
)

ax.set_xlim(0, 110)
ax.invert_yaxis()
ax.set_xlabel("IPAT iguais a zero (%)")
ax.set_title("Caracterização temporal dos ambientes Shadow")
ax.grid(axis="x", alpha=0.25)

fig.tight_layout()

for extension in ("png", "pdf"):

    path = figures / f"shadow-environment-comparison.{extension}"

    with path.open("xb") as file:
        fig.savefig(
            file,
            format=extension,
            dpi=300,
            bbox_inches="tight"
        )

plt.close(fig)

print("COMPARISON_FIGURES_GENERATED")
