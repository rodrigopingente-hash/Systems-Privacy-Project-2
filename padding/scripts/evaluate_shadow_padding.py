"""Avaliacao offline dos custos de padding sobre timestamps Shadow."""

import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "padding/src"))
sys.path.insert(0, str(ROOT / "correlation/src"))

from timing_models import (
    random_padding,
    constant_rate_padding,
)
from adaptive_model import adaptive_padding
from ipat import extract_ipat

SOURCE = (
    Path.home()
    / "systems-privacy/experiments"
    / "03-tor-tgen-network/runs/run-01"
    / "hosts/torclient/eth0.pcap"
)

OUTPUT = (
    ROOT / "results/metrics/padding"
    / "shadow-padding.json"
)

EXPECTED_HASH = (
    "f2c74143c02d44453c2ca2171f03129792"
    "d77e9d693ecb4ae7b44ad9976a4d73"
)

ORIGINAL_BYTES = 12109970
ARTIFICIAL_BYTES = 156
SEED = 42


def digest(path):

    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()


def describe(timestamps):

    intervals = np.diff(timestamps)

    assert np.all(intervals >= 0)

    return {
        "events": int(timestamps.size),
        "ipat_count": int(intervals.size),
        "mean_ipat_ms": float(
            np.mean(intervals) * 1000
        ),
        "std_ipat_ms": float(
            np.std(intervals) * 1000
        ),
        "maximum_ipat_ms": float(
            np.max(intervals) * 1000
        ),
        "zero_ipat_percent": float(
            100 * np.mean(intervals == 0)
        ),
    }


def main():

    original_hash = digest(SOURCE)

    assert original_hash == EXPECTED_HASH

    ipat = extract_ipat(SOURCE)

    assert ipat.size == 10647
    assert np.count_nonzero(ipat == 0) == 9389

    # Representacao em microssegundos inteiros.
    ticks = np.rint(ipat * 1_000_000).astype(
        np.int64
    )

    original_ticks = np.concatenate([
        np.array([0], dtype=np.int64),
        np.cumsum(ticks),
    ])

    original = original_ticks / 1_000_000

    duration = float(original[-1])

    assert original.size == 10648
    assert np.isclose(duration, 898.57)

    baseline = describe(original)

    strategies = {
        "random": random_padding(
            duration,
            3,
            seed=SEED,
        ),
        "constant": constant_rate_padding(
            original,
            duration + 0.000001,
            3,
        ),
        "adaptive": adaptive_padding(
            original,
            threshold=0.5,
        ),
    }

    results = []

    for name, artificial in strategies.items():

        artificial = np.asarray(
            artificial,
            dtype=float,
        )

        assert np.all(np.isfinite(artificial))
        assert np.all(artificial >= 0)
        assert np.all(artificial <= duration)

        extra = np.rint(
            artificial * 1_000_000
        ).astype(np.int64)

        combined_ticks = np.sort(
            np.concatenate([
                original_ticks,
                extra,
            ])
        )

        combined = combined_ticks / 1_000_000

        count = int(extra.size)

        assert combined.size == (
            original.size + count
        )

        assert combined_ticks[0] == 0

        assert (
            combined_ticks[-1]
            == original_ticks[-1]
        )

        estimated_bytes = (
            count * ARTIFICIAL_BYTES
        )

        row = {
            "strategy": name,
            "original_events": int(
                original.size
            ),
            "artificial_events": count,
            "packet_overhead_percent": (
                100 * count / original.size
            ),
            "estimated_extra_bytes": (
                estimated_bytes
            ),
            "estimated_byte_overhead_percent": (
                100
                * estimated_bytes
                / ORIGINAL_BYTES
            ),
            "temporal_statistics": describe(
                combined
            ),
        }

        results.append(row)

        print(
            name,
            "extra events:", count,
            "packet overhead:",
            round(
                row["packet_overhead_percent"],
                4,
            ),
            "%",
        )

    assert digest(SOURCE) == original_hash

    summary = {
        "source_sha256": original_hash,
        "source_packets": int(original.size),
        "source_captured_bytes": ORIGINAL_BYTES,
        "duration_seconds": duration,
        "constant_observation_window_seconds": (
            duration + 0.000001
        ),
        "seed": SEED,
        "assumed_artificial_packet_bytes": (
            ARTIFICIAL_BYTES
        ),
        "baseline": baseline,
        "results": results,
        "offline_timestamp_model": True,
        "source_capture_unchanged": True,
        "modified_pcap_generated": False,
        "byte_overhead_measured": False,
        "correlation_efficacy_demonstrated": False,
        "anonymity_improvement_demonstrated": False,
    }

    with OUTPUT.open("x", encoding="utf-8") as file:

        json.dump(
            summary,
            file,
            indent=2,
            allow_nan=False,
        )

        file.write("\n")

    print(json.dumps(summary, indent=2))

    print("SHADOW_PADDING_COSTS_VALIDATED")


if __name__ == "__main__":
    main()
