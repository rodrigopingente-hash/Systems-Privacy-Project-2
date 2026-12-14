"""Consolidacao dos resultados funcionais das defesas."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]

METRICS = ROOT / "results/metrics/n1-defenses"
FIGURES = ROOT / "results/figures/n1-defenses"

with (METRICS / "defense-summary.json").open(
    encoding="utf-8"
) as stream:
    data = json.load(stream)

dummy = data["dummy_summary"]
heartbeat = data["heartbeat_summary"]

assert data["dummy_experiments"] == 500
assert data["heartbeat_experiments"] == 900
assert data["synthetic_only"] is True
assert data["attack_evaluated"] is False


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


# Figura 1: overhead de mensagens artificiais.

fig, ax = plt.subplots(figsize=(7, 4.5))

ax.bar(
    [str(row["dummy_count"]) for row in dummy],
    [row["mean_overhead_percent"] for row in dummy],
)

ax.set_xlabel("Mensagens artificiais por batch")
ax.set_ylabel("Overhead em mensagens (%)")
ax.set_title("Overhead de Dummy Messages")
ax.set_ylim(0, 110)
ax.grid(axis="y", alpha=0.25)

save_figure(fig, "dummy-overhead")


# Figura 2: detecao e falsos alarmes.

timeouts = [
    row["timeout_seconds"]
    for row in heartbeat
]

fig, ax = plt.subplots(figsize=(7, 4.5))

ax.plot(
    timeouts,
    [row["detection_percent"] for row in heartbeat],
    marker="o",
    label="Detecao de interrupcoes simuladas",
)

ax.plot(
    timeouts,
    [row["false_alarm_percent"] for row in heartbeat],
    marker="s",
    label="Falsos alarmes",
)

ax.set_xlabel("Timeout (s)")
ax.set_ylabel("Percentagem (%)")
ax.set_title("Comportamento funcional do Heartbeat")
ax.set_xticks(timeouts)
ax.set_ylim(0, 110)
ax.grid(alpha=0.25)
ax.legend()

save_figure(fig, "heartbeat-detection")


# Figura 3: compromisso entre deteccao e falsos alarmes.

fig, ax = plt.subplots(figsize=(7, 4.5))

delays = [
    row["mean_detection_delay_seconds"]
    for row in heartbeat
]

false_alarms = [
    row["false_alarm_percent"]
    for row in heartbeat
]

ax.plot(
    delays,
    false_alarms,
    marker="o",
)

ax.set_xlabel("Tempo de deteccao simulado (s)")
ax.set_ylabel("Falsos alarmes (%)")
ax.set_title("Compromisso entre rapidez e falsos alarmes")
ax.set_xticks(delays)
ax.set_ylim(0, 55)
ax.grid(alpha=0.25)

save_figure(fig, "heartbeat-tradeoff")


# Sintese quantitativa.

first = heartbeat[0]
last = heartbeat[-1]

absolute_reduction = (
    first["false_alarm_percent"]
    - last["false_alarm_percent"]
)

relative_reduction = (
    100 * absolute_reduction
    / first["false_alarm_percent"]
)

result = {
    "dummy_experiments": data["dummy_experiments"],
    "heartbeat_experiments": data["heartbeat_experiments"],
    "total_evaluations": (
        data["dummy_experiments"]
        + data["heartbeat_experiments"]
    ),
    "false_alarm_reduction_percentage_points": (
        absolute_reduction
    ),
    "false_alarm_relative_reduction_percent": (
        relative_reduction
    ),
    "detection_delay_ratio": (
        last["mean_detection_delay_seconds"]
        / first["mean_detection_delay_seconds"]
    ),
    "figures_generated": 3,
    "synthetic_only": True,
    "network_integration_completed": False,
    "attack_mitigation_demonstrated": False,
    "anonymity_improvement_demonstrated": False,
}

with (METRICS / "scientific-summary.json").open(
    "x", encoding="utf-8"
) as stream:

    json.dump(
        result,
        stream,
        indent=2,
        allow_nan=False,
    )

    stream.write("\n")

print(json.dumps(result, indent=2))
print("DEFENSE_FIGURES_GENERATED")
