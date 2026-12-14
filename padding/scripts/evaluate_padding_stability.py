"""Avaliacao da estabilidade temporal de padding sintetico."""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from scipy.stats import (
    wasserstein_distance,
    ks_2samp,
    t,
)

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "padding/src"))

from timing_models import (
    random_padding,
    constant_rate_padding,
)

from adaptive_model import adaptive_padding

METRICS = (
    ROOT / "results/metrics/padding/stability"
)

FIGURES = (
    ROOT / "results/figures/padding/stability"
)

SEED = 20261215
DURATION = 30.0
REPETITIONS = 100

PROFILES = (
    "regular",
    "bursty",
    "random",
)

CONFIGURATIONS = [
    ("Random", "low", 1),
    ("Random", "medium", 3),
    ("Random", "high", 5),
    ("Constant", "low", 1),
    ("Constant", "medium", 3),
    ("Constant", "high", 5),
    ("Adaptive", "low", 1.0),
    ("Adaptive", "medium", 0.5),
    ("Adaptive", "high", 0.2),
]


def generate_profile(profile, rng):

    if profile == "regular":

        times = np.arange(
            0.1, DURATION, 0.2
        )

        times += rng.uniform(
            -0.02, 0.02, len(times)
        )

    elif profile == "bursty":

        times = np.concatenate([
            start + np.arange(15) * 0.025
            for start in np.arange(
                0.1, DURATION, 3
            )
        ])

        times += rng.uniform(
            -0.005, 0.005, len(times)
        )

    elif profile == "random":

        times = rng.uniform(
            0, DURATION, 150
        )

    else:

        raise ValueError(profile)

    times = np.sort(times)

    assert len(times) == 150
    assert np.all(times >= 0)
    assert np.all(times < DURATION)

    return times


def describe(intervals):

    mean = float(np.mean(intervals))
    std = float(np.std(intervals))

    return {
        "mean_ipat": mean,
        "std_ipat": std,
        "maximum_ipat": float(
            np.max(intervals)
        ),
        "median_ipat": float(
            np.median(intervals)
        ),
        "coefficient_of_variation": (
            std / mean
        ),
    }


def confidence_interval(values):

    values = np.asarray(
        values, dtype=float
    )

    n = len(values)
    mean = float(np.mean(values))
    std = float(np.std(values, ddof=1))

    half_width = float(
        t.ppf(0.975, n - 1)
        * std / np.sqrt(n)
    )

    return {
        "mean": mean,
        "std": std,
        "ci95_lower": mean - half_width,
        "ci95_upper": mean + half_width,
    }


def save_json(path, data):

    with path.open(
        "x", encoding="utf-8"
    ) as stream:

        json.dump(
            data,
            stream,
            indent=2,
            allow_nan=False,
        )

        stream.write("\n")


def save_csv(frame, path):

    with path.open(
        "x", encoding="utf-8"
    ) as stream:

        frame.to_csv(
            stream,
            index=False,
            lineterminator="\n",
        )


def save_figure(fig, name):

    for extension in ("png", "pdf"):

        path = (
            FIGURES / f"{name}.{extension}"
        )

        with path.open("xb") as stream:

            fig.savefig(
                stream,
                format=extension,
                dpi=300,
                bbox_inches="tight",
            )

    plt.close(fig)


def main():

    METRICS.mkdir(
        parents=True, exist_ok=False
    )

    FIGURES.mkdir(
        parents=True, exist_ok=False
    )

    rows = []
    baselines = []

    for profile_index, profile in enumerate(
        PROFILES
    ):

        for repetition in range(REPETITIONS):

            original_seed = [
                SEED,
                0,
                profile_index,
                repetition,
            ]

            rng = np.random.default_rng(
                np.random.SeedSequence(
                    original_seed
                )
            )

            original = generate_profile(
                profile, rng
            )

            before = original.copy()

            baseline_ipat = np.diff(original)

            baseline = describe(
                baseline_ipat
            )

            baselines.append({
                "profile": profile,
                "repetition": repetition,
                "seed_components": json.dumps(
                    original_seed
                ),
                **baseline,
            })

            for config_index, configuration in enumerate(
                CONFIGURATIONS
            ):

                method, intensity, parameter = (
                    configuration
                )

                padding_seed = [
                    SEED,
                    1,
                    profile_index,
                    repetition,
                    config_index,
                ]

                if method == "Random":

                    artificial = random_padding(
                        DURATION,
                        parameter,
                        seed=np.random.SeedSequence(
                            padding_seed
                        ),
                    )

                elif method == "Constant":

                    artificial = (
                        constant_rate_padding(
                            original,
                            DURATION,
                            parameter,
                        )
                    )

                else:

                    artificial = adaptive_padding(
                        original,
                        parameter,
                    )

                combined = np.sort(
                    np.concatenate([
                        original,
                        artificial,
                    ])
                )

                np.testing.assert_array_equal(
                    original, before
                )

                assert len(combined) == (
                    len(original)
                    + len(artificial)
                )

                assert np.all(
                    np.diff(combined) >= 0
                )

                padded_ipat = np.diff(
                    combined
                )

                after = describe(
                    padded_ipat
                )

                overhead = (
                    100 * len(artificial)
                    / len(original)
                )

                gap_reduction = (
                    100 * (
                        baseline["maximum_ipat"]
                        - after["maximum_ipat"]
                    )
                    / baseline["maximum_ipat"]
                )

                cv_reduction = (
                    100 * (
                        baseline[
                            "coefficient_of_variation"
                        ]
                        - after[
                            "coefficient_of_variation"
                        ]
                    )
                    / baseline[
                        "coefficient_of_variation"
                    ]
                )

                distance = float(
                    wasserstein_distance(
                        baseline_ipat,
                        padded_ipat,
                    )
                )

                ks = float(
                    ks_2samp(
                        baseline_ipat,
                        padded_ipat,
                    ).statistic
                )

                if len(artificial) == 0:

                    assert distance == 0
                    assert ks == 0
                    assert gap_reduction == 0

                rows.append({
                    "profile": profile,
                    "repetition": repetition,
                    "method": method,
                    "intensity": intensity,
                    "parameter": parameter,
                    "padding_seed_components": (
                        json.dumps(padding_seed)
                        if method == "Random"
                        else ""
                    ),
                    "original_events": len(original),
                    "artificial_events": len(artificial),
                    "overhead_percent": overhead,
                    "modelled_byte_overhead_percent": (
                        overhead
                    ),
                    "maximum_gap_reduction_percent": (
                        gap_reduction
                    ),
                    "cv_reduction_percent": (
                        cv_reduction
                    ),
                    "wasserstein_seconds": distance,
                    "ks_statistic": ks,
                    "no_padding": (
                        len(artificial) == 0
                    ),
                    **after,
                })

    frame = pd.DataFrame(rows)

    baseline_frame = pd.DataFrame(
        baselines
    )

    assert len(frame) == 2700
    assert len(baseline_frame) == 300

    assert np.isfinite(
        frame.select_dtypes(
            include="number"
        )
    ).all().all()

    indicators = (
        "overhead_percent",
        "maximum_gap_reduction_percent",
        "cv_reduction_percent",
        "wasserstein_seconds",
        "ks_statistic",
    )

    summary = []

    for keys, group in frame.groupby(
        ["profile", "method", "intensity"],
        sort=False,
    ):

        profile, method, intensity = keys

        assert len(group) == REPETITIONS

        result = {
            "profile": profile,
            "method": method,
            "intensity": intensity,
            "repetitions": len(group),
            "no_padding_percent": float(
                group["no_padding"].mean()
                * 100
            ),
        }

        for indicator in indicators:

            stats = confidence_interval(
                group[indicator]
            )

            for name, value in stats.items():

                result[
                    f"{indicator}_{name}"
                ] = value

        summary.append(result)

    summary_frame = pd.DataFrame(
        summary
    )

    assert len(summary_frame) == 27

    save_csv(
        frame,
        METRICS / "evaluations.csv",
    )

    save_csv(
        baseline_frame,
        METRICS / "baselines.csv",
    )

    save_csv(
        summary_frame,
        METRICS / "summary.csv",
    )

    save_json(
        METRICS / "summary.json",
        {
            "seed": SEED,
            "synthetic_only": True,
            "offline_only": True,
            "evaluations": len(frame),
            "baselines": len(baseline_frame),
            "groups": len(summary_frame),
            "repetitions_per_group": REPETITIONS,
            "confidence_level": 0.95,
            "confidence_interval_method": (
                "student_t_approximation"
            ),
            "ks_used_descriptively": True,
            "network_protection_demonstrated": False,
            "attack_success_evaluated": False,
            "summary": summary,
        },
    )

    for profile in PROFILES:

        subset = summary_frame[
            summary_frame["profile"] == profile
        ]

        fig, ax = plt.subplots(
            figsize=(7, 4.5)
        )

        for method in (
            "Random",
            "Constant",
            "Adaptive",
        ):

            selected = subset[
                subset["method"] == method
            ].sort_values(
                "overhead_percent_mean"
            )

            x = selected[
                "overhead_percent_mean"
            ]

            y = selected[
                "wasserstein_seconds_mean"
            ] * 1000

            error = (
                selected[
                    "wasserstein_seconds_ci95_upper"
                ]
                - selected[
                    "wasserstein_seconds_mean"
                ]
            ) * 1000

            ax.errorbar(
                x,
                y,
                yerr=error,
                marker="o",
                capsize=3,
                label=method,
            )

        ax.set_xlabel(
            "Overhead de eventos (%)"
        )

        ax.set_ylabel(
            "Distancia de Wasserstein (ms)"
        )

        ax.set_title(
            f"Perfil sintetico: {profile}"
        )

        ax.grid(alpha=0.25)
        ax.legend()

        save_figure(
            fig,
            f"stability-{profile}",
        )

    columns = [
        "profile",
        "method",
        "intensity",
        "overhead_percent_mean",
        "maximum_gap_reduction_percent_mean",
        "cv_reduction_percent_mean",
        "wasserstein_seconds_mean",
        "ks_statistic_mean",
        "no_padding_percent",
    ]

    print(
        summary_frame[columns].to_string(
            index=False
        )
    )

    print("TOTAL_EVALUATIONS:", len(frame))
    print("TOTAL_BASELINES:", len(baseline_frame))
    print("TOTAL_GROUPS:", len(summary_frame))

    print("PADDING_STABILITY_VALIDATED")


if __name__ == "__main__":
    main()
