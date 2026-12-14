"""Caracterizacao distribucional de PCAPs sinteticos."""

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import ks_2samp, wasserstein_distance

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "correlation/src"))

from ipat import extract_ipat

CAPTURES = ROOT / "data/processed/padding/pcap-strategies"

names = ("original", "random", "constant", "adaptive")

sequences = {}
hashes = {}

for name in names:
    path = CAPTURES / f"{name}.pcap"

    hashes[name] = hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

    sequence = extract_ipat(path)

    assert len(sequence) >= 2
    assert np.isfinite(sequence).all()
    assert (sequence >= 0).all()

    sequences[name] = sequence

original = sequences["original"]

assert len(original) == 149

def describe(values):
    mean = float(np.mean(values))
    std = float(np.std(values))

    return {
        "packets": len(values) + 1,
        "ipat_count": len(values),
        "mean_ipat_seconds": mean,
        "median_ipat_seconds": float(np.median(values)),
        "maximum_ipat_seconds": float(np.max(values)),
        "std_ipat_seconds": std,
        "coefficient_of_variation": (
            std / mean if mean > 0 else None
        ),
    }

results = []

for name in names:
    values = sequences[name]

    row = {
        "strategy": name,
        **describe(values),
        "packet_overhead_percent": (
            100 * (len(values) - len(original))
            / (len(original) + 1)
        ),
        "wasserstein_distance_seconds": float(
            wasserstein_distance(original, values)
        ),
        "ks_statistic": float(
            ks_2samp(original, values).statistic
        ),
        "sha256": hashes[name],
    }

    results.append(row)

assert results[0]["wasserstein_distance_seconds"] == 0
assert results[0]["ks_statistic"] == 0

assert [r["packets"] for r in results] == [
    150, 251, 220, 195
]

for name in names:
    path = CAPTURES / f"{name}.pcap"

    assert hashlib.sha256(
        path.read_bytes()
    ).hexdigest() == hashes[name]

summary = {
    "synthetic_only": True,
    "offline_only": True,
    "captures_evaluated": len(results),
    "original_captures_unchanged": True,
    "distributional_comparison": True,
    "attack_success_evaluated": False,
    "anonymity_improvement_demonstrated": False,
    "results": results,
}

output = (
    ROOT / "results/metrics/padding"
    / "pcap-distributions.json"
)

with output.open("x", encoding="utf-8") as file:
    json.dump(
        summary,
        file,
        indent=2,
        allow_nan=False,
    )

print(json.dumps(summary, indent=2, allow_nan=False))

print("PCAP_DISTRIBUTIONS_VALIDATED")
