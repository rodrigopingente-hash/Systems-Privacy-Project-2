"""Manipulacao offline de capturas sinteticas Ethernet."""

import math
from decimal import Decimal
from pathlib import Path

from scapy.all import rdpcap, wrpcap


def packet_timestamp(packet):
    timestamp = Decimal(str(packet.time))

    if not timestamp.is_finite():
        raise ValueError("Non-finite timestamp")

    return timestamp


def validate_packets(packets):

    if not packets:
        raise ValueError("Empty packet sequence")

    timestamps = [
        packet_timestamp(packet)
        for packet in packets
    ]

    if any(
        current < previous
        for previous, current
        in zip(timestamps, timestamps[1:])
    ):
        raise ValueError("Non-chronological packets")

    return timestamps


def read_capture(path):

    path = Path(path)

    if not path.is_file():
        raise FileNotFoundError(path)

    packets = list(rdpcap(str(path)))

    validate_packets(packets)

    return packets


def merge_packets(original, artificial):

    validate_packets(original)

    combined = [
        packet.copy()
        for packet in original
    ]

    combined.extend(
        packet.copy()
        for packet in artificial
    )

    combined.sort(key=packet_timestamp)

    validate_packets(combined)

    return combined


def write_capture(path, packets):

    path = Path(path)

    validate_packets(packets)

    with path.open("xb") as stream:
        wrpcap(stream, packets)


def calculate_overhead(original, artificial):

    if not original:
        raise ValueError("Empty original sequence")

    original_bytes = sum(
        len(bytes(packet))
        for packet in original
    )

    artificial_bytes = sum(
        len(bytes(packet))
        for packet in artificial
    )

    if original_bytes <= 0:
        raise ValueError("Invalid original size")

    return {
        "original_packets": len(original),
        "artificial_packets": len(artificial),
        "total_packets": (
            len(original) + len(artificial)
        ),
        "original_bytes": original_bytes,
        "artificial_bytes": artificial_bytes,
        "total_bytes": (
            original_bytes + artificial_bytes
        ),
        "packet_overhead_percent": (
            100 * len(artificial) / len(original)
        ),
        "byte_overhead_percent": (
            100 * artificial_bytes / original_bytes
        ),
    }
