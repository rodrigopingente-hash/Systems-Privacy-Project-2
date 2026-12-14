"""Compara a avaliacao original com a avaliacao corrigida."""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

BASE = ROOT / "results/metrics/padding"

NEW = BASE / "independent"

old_baselines = pd.read_csv(
    BASE / "padding-baselines.csv"
)

new_baselines = pd.read_csv(
    NEW / "padding-baselines.csv"
)

pd.testing.assert_frame_equal(
    old_baselines,
    new_baselines,
    check_exact=True,
)

old = pd.read_csv(
    BASE / "padding-evaluations.csv"
)

new = pd.read_csv(
    NEW / "padding-evaluations.csv"
)

assert len(old) == len(new) == 810

assert len(new_baselines) == 90

old_deterministic = old[
    old["method"] != "Random"
].reset_index(drop=True)

new_deterministic = new[
    new["method"] != "Random"
].reset_index(drop=True)

pd.testing.assert_frame_equal(
    old_deterministic,
    new_deterministic[old.columns],
    check_exact=True,
)

assert len(new_deterministic) == 540

random_rows = new[new["method"] == "Random"]

assert len(random_rows) == 270

assert random_rows[
    "padding_seed_components"
].nunique() == 270

assert random_rows[
    "padding_seed_components"
].notna().all()

keys = ["profile", "method", "intensity"]

old_summary = pd.read_csv(
    BASE / "padding-summary.csv"
)

new_summary = pd.read_csv(
    NEW / "padding-summary.csv"
)

comparison = old_summary.merge(
    new_summary,
    on=keys,
    suffixes=("_original", "_corrected"),
    validate="one_to_one",
)

assert len(comparison) == 27

comparison["overhead_difference_pp"] = (
    comparison["overhead_mean_corrected"]
    - comparison["overhead_mean_original"]
)

comparison["gap_reduction_difference_pp"] = (
    comparison["gap_reduction_mean_corrected"]
    - comparison["gap_reduction_mean_original"]
)

random_comparison = comparison[
    comparison["method"] == "Random"
]

with (NEW / "methodology-comparison.csv").open(
    "x", encoding="utf-8"
) as stream:

    comparison.to_csv(
        stream,
        index=False,
        lineterminator="\n",
    )

result = {
    "original_baselines_preserved": 90,
    "deterministic_results_preserved": 540,
    "random_evaluations_repeated": 270,
    "distinct_padding_seed_components": 270,
    "total_corrected_evaluations": 810,
    "summary_groups": 27,
    "synthetic_only": True,
    "network_protection_demonstrated": False,
    "random_comparison": random_comparison[
        keys + [
            "overhead_mean_original",
            "overhead_mean_corrected",
            "gap_reduction_mean_original",
            "gap_reduction_mean_corrected",
            "gap_reduction_difference_pp",
        ]
    ].to_dict("records"),
}

with (NEW / "methodology-comparison.json").open(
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

print("PADDING_METHODOLOGY_CORRECTED")
