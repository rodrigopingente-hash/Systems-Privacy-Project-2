import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

metrics = Path("results/metrics/lab7")
figures = Path("results/figures/lab7")

with (metrics / "docker-http-baseline.csv").open() as file:
    rows = list(csv.DictReader(file))

summary = json.loads(
    (metrics / "docker-http-summary.json")
    .read_text(encoding="utf-8")
)

assert len(rows) == summary["requests"]

successful = [
    row for row in rows
    if int(row["http_status"]) == 200
    and int(row["exit_code"]) == 0
]

assert len(successful) == summary["successful_requests"]

requests = [
    int(row["request"]) for row in successful
]

durations = [
    float(row["duration_seconds"]) * 1000
    for row in successful
]

sizes = [
    int(row["response_bytes"])
    for row in successful
]

print("Successful requests:", len(successful))
print("Response sizes:", sorted(set(sizes)))
print("Requests below 10 ms:", sum(t < 10 for t in durations))

fig, ax = plt.subplots(figsize=(8, 4.5))

ax.plot(requests, durations, marker="o")

ax.axhline(
    summary["mean_seconds"] * 1000,
    linestyle="--",
    label="Média"
)

ax.set_xlabel("Pedido HTTP")
ax.set_ylabel("Tempo de resposta (ms)")
ax.set_title("Tempos de resposta — rede Tor Docker")
ax.set_ylim(bottom=0)
ax.grid(alpha=0.25)
ax.legend()

fig.tight_layout()

for extension in ("png", "pdf"):

    path = figures / f"docker-http-baseline.{extension}"

    with path.open("xb") as file:
        fig.savefig(
            file,
            format=extension,
            dpi=300,
            bbox_inches="tight"
        )

plt.close(fig)

print("DOCKER_FIGURES_GENERATED")
