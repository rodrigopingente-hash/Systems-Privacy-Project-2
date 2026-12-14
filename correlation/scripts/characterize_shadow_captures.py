"""Caracterizacao individual de capturas experimentais Shadow."""

import hashlib
import json
import struct
from pathlib import Path
from decimal import Decimal

import numpy as np

from scapy.layers.l2 import Ether
from scapy.layers.inet import IP, TCP
from scapy.utils import PcapReader

ROOT = Path(__file__).resolve().parents[2]

SOURCE = (
    ROOT / "data/raw/03-tor-tgen-network/"
    "runs/run-01/hosts"
)

OUTPUT = (
    ROOT / "results/metrics/lab7/"
    "shadow-capture-characterization.json"
)


def file_hash(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1048576), b""):
            digest.update(chunk)

    return digest.hexdigest()


def inspect_header(path):
    with path.open("rb") as file:
        header = file.read(24)

    assert len(header) == 24

    formats = {
        b"\xd4\xc3\xb2\xa1": ("<", "microseconds"),
        b"\xa1\xb2\xc3\xd4": (">", "microseconds"),
        b"\x4d\x3c\xb2\xa1": ("<", "nanoseconds"),
        b"\xa1\xb2\x3c\x4d": (">", "nanoseconds"),
    }

    endian, resolution = formats[header[:4]]

    fields = struct.unpack(
        endian + "HHIIII",
        header[4:24],
    )

    return {
        "timestamp_resolution": resolution,
        "snaplen": fields[4],
        "linktype": fields[5],
    }


def characterize(path):

    timestamps = []

    with PcapReader(str(path)) as reader:
        for packet in reader:
            timestamps.append(Decimal(str(packet.time)))

    ipats = np.asarray([
        float(b - a)
        for a, b in zip(timestamps, timestamps[1:])
    ], dtype=np.float64)

    assert np.all(np.isfinite(ipats))
    assert np.all(ipats >= 0)

    result = {
        "path": str(path.relative_to(ROOT)),
        "sha256": file_hash(path),
        "bytes": path.stat().st_size,
        "packets": len(timestamps),
        "ipat_count": int(ipats.size),
        **inspect_header(path),
    }

    if ipats.size:

        std = float(np.std(ipats))

        result.update({
            "duration_seconds": float(
                timestamps[-1] - timestamps[0]
            ),
            "zero_ipats": int(np.count_nonzero(ipats == 0)),
            "zero_ipat_percent": float(
                np.mean(ipats == 0) * 100
            ),
            "mean_ipat_seconds": float(np.mean(ipats)),
            "median_ipat_seconds": float(np.median(ipats)),
            "std_ipat_seconds": std,
            "maximum_ipat_seconds": float(np.max(ipats)),
            "nonconstant": bool(std > 0),
            "minimum_sample_requirement": bool(
                ipats.size >= 3 and std > 0
            ),
        })

    else:
        result["minimum_sample_requirement"] = False

    return result


assert SOURCE.is_dir()

captures = sorted(SOURCE.glob("*/*.pcap"))

assert captures, "Nenhum PCAP encontrado"

results = []

for path in captures:

    result = characterize(path)

    results.append(result)

    print(
        f"{path.parent.name:15s} "
        f"{path.name:12s} "
        f"packets={result['packets']:8d} "
        f"zeros={result.get('zero_ipat_percent', 0):7.2f}%"
    )

summary = {
    "capture_count": len(results),
    "nonempty_captures": sum(
        item["packets"] > 0 for item in results
    ),
    "captures_meeting_minimum_sample_requirement": sum(
        item["minimum_sample_requirement"]
        for item in results
    ),
    "total_packets": sum(
        item["packets"] for item in results
    ),
    "total_ipats": sum(
        item["ipat_count"] for item in results
    ),
    "total_zero_ipats": sum(
        item.get("zero_ipats", 0) for item in results
    ),
    "individual_characterization_only": True,
    "flow_correspondence_established": False,
    "captures": results,
}

with OUTPUT.open("x", encoding="utf-8") as file:
    json.dump(summary, file, indent=2, allow_nan=False)

print("\n===== SUMMARY =====")

print(json.dumps({
    key: value
    for key, value in summary.items()
    if key != "captures"
}, indent=2))

print("SHADOW_CHARACTERIZATION_VALIDATED")
