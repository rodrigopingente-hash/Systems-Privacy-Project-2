"""Caracterizacao temporal descritiva de capturas experimentais."""

import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "correlation/src"))

from ipat import extract_ipat

HOSTS = (
    Path.home()
    / "systems-privacy/experiments"
    / "03-tor-tgen-network/runs/run-01/hosts"
)

OUTPUT = (
    ROOT / "results/metrics/lab7"
    / "temporal-resolution.json"
)

results = []

for path in sorted(HOSTS.glob("*/*.pcap")):

    if path.stat().st_size <= 24:
        continue

    values = extract_ipat(path)

    assert np.all(np.isfinite(values))
    assert np.all(values >= 0)

    positive = values[values > 0]

    row = {
        "capture": str(path.relative_to(HOSTS)),
        "sha256": hashlib.sha256(
            path.read_bytes()
        ).hexdigest(),
        "ipat_count": int(values.size),
        "zero_ipat_percent": float(
            100 * np.mean(values == 0)
        ),
        "mean_ipat_ms": float(
            np.mean(values) * 1000
        ),
        "median_ipat_ms": float(
            np.median(values) * 1000
        ),
        "positive_ipat_count": int(positive.size),
        "minimum_positive_ipat_ms": (
            float(np.min(positive) * 1000)
            if positive.size else None
        ),
        "resolution_analysis": [],
    }

    for resolution in (1, 10, 100, 1000):

        rounded = np.rint(
            values * 1_000_000 / resolution
        )

        unique = np.unique(rounded)

        row["resolution_analysis"].append({
            "resolution_microseconds": resolution,
            "distinct_values": int(unique.size),
            "zero_percent": float(
                100 * np.mean(rounded == 0)
            ),
            "constant_sequence": bool(
                unique.size == 1
            ),
        })

    if positive.size:

        row["positive_ipat_percentiles_ms"] = {
            str(q): float(
                np.percentile(positive, q) * 1000
            )
            for q in (25, 50, 75, 95, 99)
        }

    results.append(row)

    print(
        row["capture"],
        "IPAT:", row["ipat_count"],
        "zeros:", round(row["zero_ipat_percent"], 3),
    )

assert len(results) == 11

summary = {
    "captures_evaluated": len(results),
    "total_ipat": sum(
        row["ipat_count"] for row in results
    ),
    "descriptive_analysis_only": True,
    "original_captures_modified": False,
    "flow_identification_evaluated": False,
    "results": results,
}

with OUTPUT.open("x", encoding="utf-8") as file:

    json.dump(
        summary,
        file,
        indent=2,
        allow_nan=False,
    )

    file.write("\n")

print("TEMPORAL_RESOLUTION_VALIDATED")
