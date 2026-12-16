import json
import statistics
import time
from pathlib import Path

REPETITIONS = 30

OUTPUT = Path(
    "results/metrics/n1-defenses/"
    "dummy-performance.json"
)

def evaluate(dummy_count):
    messages = [
        {
            "id": f"original-{i}",
            "body": f"test-message-{i}",
            "artificial": False,
        }
        for i in range(5)
    ]

    messages.extend(
        {
            "id": f"artificial-{i}",
            "body": "synthetic-test-message",
            "artificial": True,
        }
        for i in range(dummy_count)
    )

    start = time.perf_counter_ns()

    payload = json.dumps(
        messages,
        separators=(",", ":"),
    ).encode("utf-8")

    decoded = json.loads(payload)

    elapsed = time.perf_counter_ns() - start

    originals = [
        item for item in decoded
        if not item["artificial"]
    ]

    assert len(originals) == 5
    assert len(decoded) == 5 + dummy_count

    return {
        "dummy_count": dummy_count,
        "batch_size": len(decoded),
        "original_messages": len(originals),
        "serialized_bytes": len(payload),
        "processing_us": elapsed / 1000,
    }


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)

    rows = []

    for repetition in range(REPETITIONS):
        order = (0, 2) if repetition % 2 == 0 else (2, 0)

        for count in order:
            row = evaluate(count)
            row["repetition"] = repetition + 1
            rows.append(row)

    summary = {}

    for count in (0, 2):
        group = [
            row for row in rows
            if row["dummy_count"] == count
        ]

        timings = [
            row["processing_us"] for row in group
        ]

        summary[str(count)] = {
            "repetitions": len(group),
            "original_messages": sum(
                row["original_messages"] for row in group
            ),
            "mean_serialized_bytes": statistics.mean(
                row["serialized_bytes"] for row in group
            ),
            "mean_processing_us": statistics.mean(timings),
            "median_processing_us": statistics.median(timings),
            "stdev_processing_us": statistics.stdev(timings),
        }

    baseline = summary["0"]["mean_serialized_bytes"]
    defended = summary["2"]["mean_serialized_bytes"]

    result = {
        "evaluation_type": "local_serialization_benchmark",
        "total_trials": len(rows),
        "summary": summary,
        "serialized_byte_overhead_percent": (
            100 * (defended - baseline) / baseline
        ),
        "network_latency_measured": False,
        "security_effectiveness_evaluated": False,
        "trials": rows,
    }

    with OUTPUT.open("x", encoding="utf-8") as file:
        json.dump(result, file, indent=2, allow_nan=False)
        file.write("\n")

    print(json.dumps(summary, indent=2))
    print(
        "BYTE_OVERHEAD_PERCENT:",
        result["serialized_byte_overhead_percent"],
    )
    print("BENCHMARK_OK")


if __name__ == "__main__":
    main()
