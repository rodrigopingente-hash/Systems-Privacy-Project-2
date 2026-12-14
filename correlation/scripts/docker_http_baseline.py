import csv
import json
import random
import statistics
import subprocess
import time
from pathlib import Path

output = Path("results/metrics/lab7")

csv_path = output / "docker-http-baseline.csv"
json_path = output / "docker-http-summary.json"

if csv_path.exists() or json_path.exists():
    raise FileExistsError("Experiment already exists")

network = json.loads(
    subprocess.check_output(
        ["docker", "network", "inspect", "testing-tor"],
        text=True
    )
)[0]

assert network["Internal"] is True

containers = {
    item["Name"].lstrip("/")
    for item in network["Containers"].values()
}

assert {"client1", "webserver"}.issubset(containers)

rng = random.Random(42)
results = []

for i in range(1, 26):

    command = [
        "docker", "exec", "client1",
        "curl",
        "--noproxy", "localhost",
        "--proxy", "socks5h://127.0.0.1:9050",
        "--connect-timeout", "10",
        "--max-time", "20",
        "--silent", "--show-error",
        "--output", "/dev/null",
        "--write-out",
        "%{http_code},%{time_total},%{size_download}",
        "http://10.5.1.50/"
    ]

    process = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    fields = process.stdout.strip().split(",")

    valid = len(fields) == 3

    result = {
        "request": i,
        "exit_code": process.returncode,
        "http_status": int(fields[0]) if valid else 0,
        "duration_seconds": float(fields[1]) if valid else None,
        "response_bytes": int(fields[2]) if valid else 0
    }

    results.append(result)

    print(
        f"Request {i:02d}/25 | "
        f"HTTP {result['http_status']} | "
        f"{result['duration_seconds']} s",
        flush=True
    )

    if i < 25:
        time.sleep(rng.uniform(0.2, 1.0))

successful = [
    row for row in results
    if row["exit_code"] == 0
    and row["http_status"] == 200
]

durations = [
    row["duration_seconds"]
    for row in successful
]

summary = {
    "network": "testing-tor",
    "internal_network": True,
    "seed": 42,
    "requests": len(results),
    "successful_requests": len(successful),
    "failed_requests": len(results) - len(successful),
    "success_percentage": 100 * len(successful) / len(results),
    "mean_seconds": statistics.mean(durations) if durations else None,
    "median_seconds": statistics.median(durations) if durations else None,
    "min_seconds": min(durations) if durations else None,
    "max_seconds": max(durations) if durations else None
}

with csv_path.open("x", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=list(results[0]),
        lineterminator="\n"
    )
    writer.writeheader()
    writer.writerows(results)

with json_path.open("x", encoding="utf-8") as file:
    json.dump(summary, file, indent=2, allow_nan=False)
    file.write("\n")

print(json.dumps(summary, indent=2))
