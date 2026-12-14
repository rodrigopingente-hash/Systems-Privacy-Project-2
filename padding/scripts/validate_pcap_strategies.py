"""Validacao offline de padding em capturas sinteticas Ethernet."""

import hashlib
import json
import sys

from collections import Counter
from decimal import Decimal
from pathlib import Path

import numpy as np

from scapy.all import Ether, IP, UDP, Raw

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "padding/src"))

from pcap_utils import (
    read_capture,
    write_capture,
    merge_packets,
    calculate_overhead,
    validate_packets,
    packet_timestamp,
)

from timing_models import (
    random_padding,
    constant_rate_padding,
)

from adaptive_model import adaptive_padding


OUTPUT = ROOT / "data/processed/padding/pcap-strategies"

OUTPUT.mkdir(parents=True, exist_ok=False)

DURATION = 30.0
SEED = 42


def digest(path):

    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()


def make_packet(timestamp, artificial=False):

    payload = (
        b"D" * 128
        if artificial
        else b"R" * 128
    )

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
            sport=10000,
            dport=10001,
        )
        / Raw(load=payload)
    )

    packet.time = Decimal(
        f"{float(timestamp):.6f}"
    )

    return packet


def packet_signature(packet):

    return (
        packet_timestamp(packet),
        bytes(packet),
    )


def main():

    rng = np.random.default_rng(SEED)

    original_times = np.sort(
        np.concatenate([
            group * 3
            + np.arange(15) * 0.025
            + rng.uniform(0, 0.005, 15)
            for group in range(10)
        ])
    )

    original = [
        make_packet(t)
        for t in original_times
    ]

    original_path = OUTPUT / "original.pcap"

    write_capture(original_path, original)

    original = read_capture(original_path)

    original_hash = digest(original_path)

    original_times = np.asarray([
        float(packet_timestamp(packet))
        for packet in original
    ])

    original_signatures = Counter(
        packet_signature(packet)
        for packet in original
    )

    strategies = {
        "random": random_padding(
            DURATION,
            3,
            seed=np.random.SeedSequence(
                [SEED, 20261214, 1]
            ),
        ),
        "constant": constant_rate_padding(
            original_times,
            DURATION,
            3,
        ),
        "adaptive": adaptive_padding(
            original_times,
            threshold=0.5,
        ),
    }

    results = []

    for name, timestamps in strategies.items():

        artificial = [
            make_packet(t, artificial=True)
            for t in timestamps
        ]

        combined = merge_packets(
            original,
            artificial,
        )

        path = OUTPUT / f"{name}.pcap"

        write_capture(path, combined)

        recovered = read_capture(path)

        validate_packets(recovered)

        recovered_signatures = Counter(
            packet_signature(packet)
            for packet in recovered
        )

        missing = (
            original_signatures
            - recovered_signatures
        )

        assert not missing

        assert len(recovered) == (
            len(original) + len(artificial)
        )

        artificial_signatures = Counter(
            packet_signature(packet)
            for packet in artificial
        )

        assert recovered_signatures == (
            original_signatures
            + artificial_signatures
        )

        assert digest(original_path) == original_hash

        overhead = calculate_overhead(
            original,
            artificial,
        )

        actual_bytes = sum(
            len(bytes(packet))
            for packet in recovered
        )

        assert actual_bytes == overhead["total_bytes"]

        result = {
            "strategy": name,
            **overhead,
            "original_packets_preserved": True,
            "chronological_order_validated": True,
            "original_capture_unchanged": True,
            "pcap_file_bytes": path.stat().st_size,
            "sha256": digest(path),
        }

        results.append(result)

    summary = {
        "strategies_validated": len(results),
        "synthetic_only": True,
        "offline_only": True,
        "original_sha256": original_hash,
        "original_pcap_file_bytes": (
            original_path.stat().st_size
        ),
        "anonymity_protection_demonstrated": False,
        "results": results,
    }

    output = (
        ROOT
        / "results/metrics/padding/pcap-strategies.json"
    )

    with output.open("x", encoding="utf-8") as stream:

        json.dump(
            summary,
            stream,
            indent=2,
            allow_nan=False,
        )

        stream.write("\n")

    print(json.dumps(summary, indent=2))

    print("ALL_PCAP_STRATEGIES_VALIDATED")


if __name__ == "__main__":
    main()
