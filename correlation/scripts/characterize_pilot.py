import argparse
import json
import random
import struct
import hashlib
from pathlib import Path

parser = argparse.ArgumentParser()

parser.add_argument("pilot", type=Path)
parser.add_argument("output", type=Path)

args = parser.parse_args()

candidates = sorted(
    path
    for path in (args.pilot / "hosts").glob("*/eth0.pcap")
    if 24 < path.stat().st_size <= 100 * 1024**2
)

assert len(candidates) >= 6

rng = random.Random(42)
selected = rng.sample(candidates, 6)

results = []

for path in selected:

    count = 0
    zeros = 0
    negative = 0
    previous = None
    digest = hashlib.sha256()

    with path.open("rb") as file:

        header = file.read(24)
        digest.update(header)

        assert len(header) == 24
        assert header[:4] == bytes.fromhex("d4c3b2a1")

        while True:

            record = file.read(16)

            if not record:
                break

            assert len(record) == 16

            seconds, micros, captured, original = (
                struct.unpack("<IIII", record)
            )

            assert micros < 1000000
            assert captured <= original
            assert captured <= 65535

            payload = file.read(captured)

            assert len(payload) == captured

            digest.update(record)
            digest.update(payload)

            timestamp = seconds * 1000000 + micros

            if previous is not None:

                zeros += int(timestamp == previous)
                negative += int(timestamp < previous)

            previous = timestamp
            count += 1

    intervals = max(0, count - 1)

    result = {
        "capture": str(path.relative_to(args.pilot)),
        "sha256": digest.hexdigest(),
        "file_bytes": path.stat().st_size,
        "packet_records": count,
        "ipat_count": intervals,
        "zero_ipat_count": zeros,
        "negative_ipat_count": negative,
        "zero_ipat_percentage": (
            100 * zeros / intervals
            if intervals else None
        )
    }

    results.append(result)

    print(json.dumps(result, indent=2), flush=True)

total = sum(r["ipat_count"] for r in results)
zeros = sum(r["zero_ipat_count"] for r in results)

summary = {
    "seed": 42,
    "eligible_captures": len(candidates),
    "selected_captures": len(results),
    "maximum_capture_bytes": 100 * 1024**2,
    "total_packet_records": sum(
        r["packet_records"] for r in results
    ),
    "total_ipat": total,
    "total_zero_ipat": zeros,
    "zero_ipat_percentage": (
        100 * zeros / total if total else None
    ),
    "captures": results
}

with args.output.open("x", encoding="utf-8") as file:
    json.dump(summary, file, indent=2, allow_nan=False)
    file.write("\n")

print("PILOT_CAPTURES_PROCESSED:", len(results))
print("TOTAL_IPAT:", total)
print("ZERO_IPAT_PERCENTAGE:", summary["zero_ipat_percentage"])
