#!/usr/bin/env python3

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

HOSTS = [f"client{i}" for i in range(1, 6)] + ["server"]
RUNS = ["run-01", "run-02"]
INTERFACES = ["eth0", "lo"]

checks = {}
results = {}


def sha256(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


for run in RUNS:
    run_dir = ROOT / "runs" / run
    results[run] = {}

    for host in HOSTS:
        host_dir = run_dir / "hosts" / host
        logs = list(host_dir.glob("*.stdout"))

        text = "\n".join(
            log.read_text(errors="replace") for log in logs
        )

        successes = text.count("[stream-success]")
        errors = text.count("[stream-error]")
        expected = 50 if host == "server" else 10

        results[run][host] = {
            "successful_streams": successes,
            "stream_errors": errors,
            "expected_streams": expected,
        }

        checks[f"{run}/{host}/streams"] = (
            successes == expected
        )

        checks[f"{run}/{host}/errors"] = errors == 0

        checks[f"{run}/{host}/stderr"] = (
            bool(list(host_dir.glob("*.stderr")))
            and all(
                p.stat().st_size == 0
                for p in host_dir.glob("*.stderr")
            )
        )


pcap_results = {}

for host in HOSTS:
    for interface in INTERFACES:
        relative = Path("hosts") / host / f"{interface}.pcap"

        first = ROOT / "runs" / RUNS[0] / relative
        second = ROOT / "runs" / RUNS[1] / relative

        hash_first = sha256(first)
        hash_second = sha256(second)

        identical = hash_first == hash_second
        key = f"{host}/{interface}"

        pcap_results[key] = {
            "run_01_sha256": hash_first,
            "run_02_sha256": hash_second,
            "size_bytes": first.stat().st_size,
            "identical": identical,
        }

        checks[f"pcap/{key}/identical"] = identical

        checks[f"pcap/{key}/size"] = (
            first.stat().st_size > 24
            if interface == "eth0"
            else first.stat().st_size >= 24
        )


stats_first = ROOT / "runs/run-01/sim-stats.json"
stats_second = ROOT / "runs/run-02/sim-stats.json"

checks["simulation_statistics_identical"] = (
    sha256(stats_first) == sha256(stats_second)
)

log = (ROOT / "evidence/run-02.log").read_text()

checks["run-02/shadow_success"] = (
    "SIMULATION_EXIT_CODE=0" in log
    and "Shadow completed successfully" in log
)

checks["run-02/shadow_errors"] = "[ERROR]" not in log

report = {
    "results": results,
    "pcap_comparison": pcap_results,
    "statistics_sha256": sha256(stats_first),
    "checks": checks,
    "passed_checks": sum(checks.values()),
    "total_checks": len(checks),
    "validation_success": all(checks.values()),
    "limitations": [
        "Run 01 original main log was overwritten.",
        "PCAP equality is verified using SHA-256.",
        "PCAP packet structure is not independently decoded.",
        "Repeatability applies only to the tested configuration."
    ],
}

output = ROOT / "evidence/validation.json"

output.write_text(
    json.dumps(report, indent=2) + "\n"
)

print(json.dumps(report, indent=2))

raise SystemExit(0 if all(checks.values()) else 1)
