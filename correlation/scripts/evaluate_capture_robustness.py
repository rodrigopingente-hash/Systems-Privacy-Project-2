"""Avaliação controlada de métricas sobre tráfego de laboratório."""

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "correlation/src"))

from ipat import extract_ipat
from metrics import pearson_correlation, cross_correlation
from rank_metrics import spearman_correlation

capture = Path(sys.argv[1])

if not capture.is_file():
    raise FileNotFoundError(capture)

original = extract_ipat(capture)

assert len(original) >= 1024
assert np.isfinite(original).all()
assert (original >= 0).all()

rng = np.random.default_rng(42)

results = []

def evaluate(label, x, y):
    row = {
        "scenario": label,
        "length_x": len(x),
        "length_y": len(y),
    }

    methods = {
        "pearson": pearson_correlation,
        "cross_correlation": cross_correlation,
        "spearman": spearman_correlation,
    }

    for name, function in methods.items():
        try:
            result = function(x, y)

            if name == "cross_correlation":
                row[name] = {
                    "score": float(result.score),
                    "lag": int(result.lag),
                }
            else:
                row[name] = {
                    "score": float(result),
                }

        except ValueError as exc:
            row[name] = {
                "score": None,
                "reason": str(exc),
            }

    results.append(row)

for length in (256, 512, 1024):

    x = original[:length].copy()

    if np.std(x) == 0:
        raise ValueError("Sequência constante")

    scale = float(np.std(x))

    evaluate(
        "identity",
        x,
        x.copy(),
    )

    evaluate(
        "controlled_noise",
        x,
        np.maximum(
            0,
            x + rng.normal(0, scale * 0.1, length),
        ),
    )

    evaluate(
        "permutation",
        x,
        rng.permutation(x),
    )

    evaluate(
        "different_length",
        x,
        np.concatenate([
            rng.exponential(scale, 20),
            x,
            rng.exponential(scale, 20),
        ]),
    )

summary = {
    "source": "isolated_shadow_lab",
    "capture": capture.name,
    "original_ipat_count": len(original),
    "seed": 42,
    "scenarios": len(results),
    "controlled_transformations": True,
    "independent_network_pairs": False,
    "network_identification_evaluated": False,
    "results": results,
}

output = (
    ROOT
    / "results/metrics/improved-correlation"
    / "capture-robustness.json"
)

with output.open("x", encoding="utf-8") as file:
    json.dump(
        summary,
        file,
        indent=2,
        allow_nan=False,
    )

print(json.dumps(summary, indent=2, allow_nan=False))

assert len(results) == 12

print("CAPTURE_ROBUSTNESS_VALIDATED")
