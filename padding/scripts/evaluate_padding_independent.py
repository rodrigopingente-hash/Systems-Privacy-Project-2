"""Avaliacao offline de modelos de padding com dados artificiais."""

import csv
import json
import sys
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from scapy.all import Ether, IP, UDP, Raw

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "padding/src"))

from timing_models import (
    random_padding,
    constant_rate_padding,
)

from adaptive_model import adaptive_padding

from pcap_utils import (
    write_capture,
    read_capture,
    merge_packets,
    calculate_overhead,
)

METRICS = ROOT / "results/metrics/padding/independent"
FIGURES = ROOT / "results/figures/padding/independent"
CAPTURES = ROOT / "data/processed/padding/independent"

CAPTURES.mkdir(parents=True, exist_ok=False)
METRICS.mkdir(parents=True, exist_ok=False)
FIGURES.mkdir(parents=True, exist_ok=False)

DURATION = 30
REPETITIONS = 30
SEED = 42

PROFILES = ("regular", "bursty", "random")


def generate_profile(profile, rng):

    if profile == "regular":

        times = np.arange(0.1, DURATION, 0.2)

        times += rng.uniform(
            -0.02, 0.02, len(times)
        )

    elif profile == "bursty":

        times = np.concatenate([
            start + np.arange(15) * 0.025
            for start in np.arange(0.1, 30, 3)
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

    return np.sort(times)


def make_packet(timestamp, artificial=False):

    payload = (
        b"D" if artificial else b"R"
    ) * 128

    packet = (
        Ether(
            src="02:00:00:00:00:01",
            dst="02:00:00:00:00:02",
        )
        / IP(
            src="192.0.2.1",
            dst="192.0.2.2",
        )
        / UDP(
            sport=12345,
            dport=12346,
        )
        / Raw(load=payload)
    )

    packet.time = float(timestamp)

    return packet


def digest(path):

    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()


def validate_capture():

    original = [
        make_packet(t)
        for t in (0.125, 0.250, 1.500, 2.750)
    ]

    artificial = [
        make_packet(t, artificial=True)
        for t in (0.500, 1.000, 2.000)
    ]

    original_path = CAPTURES / "original.pcap"
    padded_path = CAPTURES / "padded.pcap"

    write_capture(original_path, original)

    before = digest(original_path)

    combined = merge_packets(
        original, artificial
    )

    write_capture(padded_path, combined)

    recovered = read_capture(padded_path)

    assert len(recovered) == 7

    assert digest(original_path) == before

    real_packets = [
        packet for packet in recovered
        if bytes(packet[Raw].load) == b"R" * 128
    ]

    assert len(real_packets) == 4

    assert [
        bytes(packet) for packet in real_packets
    ] == [
        bytes(packet) for packet in original
    ]

    np.testing.assert_allclose(
        [float(p.time) for p in real_packets],
        [float(p.time) for p in original],
        rtol=0,
        atol=1e-6,
    )

    overhead = calculate_overhead(
        original, artificial
    )

    assert overhead["packet_overhead_percent"] == 75
    assert overhead["byte_overhead_percent"] == 75

    result = {
        "original_sha256": before,
        "padded_sha256": digest(padded_path),
        "original_preserved": True,
        "overhead": overhead,
        "synthetic_only": True,
    }

    print("SYNTHETIC_PCAP_VALIDATED")

    return result


def describe(times):

    intervals = np.diff(times)

    return {
        "mean_ipat": float(np.mean(intervals)),
        "std_ipat": float(np.std(intervals)),
        "max_ipat": float(np.max(intervals)),
        "long_gaps": int(np.sum(intervals > 0.5)),
    }


def save_json(path, data):

    with path.open("x", encoding="utf-8") as stream:

        json.dump(
            data,
            stream,
            indent=2,
            allow_nan=False,
        )

        stream.write("\n")


def save_csv(frame, path):

    with path.open("x", encoding="utf-8") as stream:

        frame.to_csv(
            stream,
            index=False,
            lineterminator="\n",
        )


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


def main():

    validation = validate_capture()

    rows = []
    baseline_rows = []

    for profile_index, profile in enumerate(PROFILES):

        for repetition in range(REPETITIONS):

            seed = SEED + profile_index * 1000 + repetition

            rng = np.random.default_rng(seed)

            original = generate_profile(
                profile, rng
            )

            before = original.copy()

            baseline = describe(original)

            baseline_rows.append({
                "profile": profile,
                "repetition": repetition,
                "seed": seed,
                **baseline,
            })

            configurations = [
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

            for method, intensity, parameter in configurations:

                padding_seed = None

                if method == "Random":

                    intensity_index = {
                        "low": 0,
                        "medium": 1,
                        "high": 2,
                    }[intensity]

                    padding_seed = np.random.SeedSequence(
                        [
                            SEED,
                            profile_index,
                            repetition,
                            intensity_index,
                            20261214,
                        ]
                    )

                    artificial = random_padding(
                        DURATION,
                        parameter,
                        seed=padding_seed,
                    )

                elif method == "Constant":

                    artificial = constant_rate_padding(
                        original,
                        DURATION,
                        parameter,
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
                    len(original) + len(artificial)
                )

                assert np.all(np.diff(combined) >= 0)

                after = describe(combined)

                overhead = (
                    100 * len(artificial) / len(original)
                )

                max_gap_reduction = (
                    100 * (
                        baseline["max_ipat"]
                        - after["max_ipat"]
                    ) / baseline["max_ipat"]
                )

                rows.append({
                    "profile": profile,
                    "repetition": repetition,
                    "seed": seed,
                    "padding_seed_components": (
                        json.dumps(padding_seed.entropy)
                        if padding_seed is not None
                        else ""
                    ),
                    "method": method,
                    "intensity": intensity,
                    "parameter": parameter,
                    "original_events": len(original),
                    "artificial_events": len(artificial),
                    "packet_overhead_percent": overhead,
                    "modelled_byte_overhead_percent": overhead,
                    "baseline_max_ipat": baseline["max_ipat"],
                    "max_gap_reduction_percent": max_gap_reduction,
                    **after,
                })

    frame = pd.DataFrame(rows)
    baseline_frame = pd.DataFrame(baseline_rows)

    assert len(frame) == 810
    assert len(baseline_frame) == 90

    assert np.isfinite(
        frame.select_dtypes(include="number")
    ).all().all()

    summary = (
        frame.groupby(
            ["profile", "method", "intensity"],
            sort=False,
        )
        .agg(
            repetitions=("seed", "count"),
            overhead_mean=("packet_overhead_percent", "mean"),
            overhead_std=("packet_overhead_percent", "std"),
            gap_reduction_mean=("max_gap_reduction_percent", "mean"),
            gap_reduction_std=("max_gap_reduction_percent", "std"),
            mean_ipat=("mean_ipat", "mean"),
        )
        .reset_index()
    )

    assert len(summary) == 27
    assert (summary["repetitions"] == 30).all()

    save_csv(
        frame,
        METRICS / "padding-evaluations.csv",
    )

    save_csv(
        baseline_frame,
        METRICS / "padding-baselines.csv",
    )

    save_csv(
        summary,
        METRICS / "padding-summary.csv",
    )

    save_json(
        METRICS / "padding-summary.json",
        {
            "evaluations": len(frame),
            "baselines": len(baseline_frame),
            "synthetic_only": True,
            "separate_random_streams": True,
            "original_profiles_preserved": True,
            "network_protection_demonstrated": False,
            "pcap_validation": validation,
            "summary": summary.to_dict("records"),
        },
    )

    for profile in PROFILES:

        fig, ax = plt.subplots(figsize=(7, 4.5))

        subset = summary[
            summary["profile"] == profile
        ]

        for method in ("Random", "Constant", "Adaptive"):

            values = subset[
                subset["method"] == method
            ].sort_values("overhead_mean")

            ax.errorbar(
                values["overhead_mean"],
                values["gap_reduction_mean"],
                xerr=values["overhead_std"],
                yerr=values["gap_reduction_std"],
                marker="o",
                capsize=3,
                label=method,
            )

        ax.set_xlabel("Overhead em eventos (%)")
        ax.set_ylabel("Reducao do maior IPAT (%)")
        ax.set_title(f"Perfil sintetico: {profile}")
        ax.grid(alpha=0.25)
        ax.legend()

        save_figure(
            fig,
            f"padding-tradeoff-{profile}",
        )

    print(summary.to_string(index=False))

    print("TOTAL_EVALUATIONS:", len(frame))
    print("TOTAL_BASELINES:", len(baseline_frame))
    print("SUMMARY_GROUPS:", len(summary))

    print("PADDING_EXPERIMENT_VALIDATED")


if __name__ == "__main__":
    main()
