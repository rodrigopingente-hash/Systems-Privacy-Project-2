from pathlib import Path
import hashlib
import json
import sys

root = Path(__file__).resolve().parent

reference = (
    Path(sys.argv[1]).resolve()
    if len(sys.argv) > 1
    else root.parent.parent / "experiments" / "01-simple-network"
)

original = reference / "runs" / "run-01"
recovered = root / "experiment" / "run-03-recovery"

client = recovered / "hosts" / "client"

log = (
    root / "experiment" / "run-03-recovery.log"
).read_text()

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def identical(a, b):
    return a.read_bytes() == b.read_bytes()

def warnings(path):
    return [
        line.split("[WARN]", 1)[1]
        for line in path.read_text().splitlines()
        if "[WARN]" in line
    ]

checks = {
    "config_identical": identical(
        reference / "shadow.yaml",
        root / "experiment" / "shadow.yaml"
    ),
    "simulation_exit_ok":
        "SIMULATION_EXIT_CODE=0" in log.splitlines(),

    "http_200":
        (client / "curl.1000.stdout").read_text().strip()
        == "HTTP_STATUS=200",

    "curl_stderr_empty":
        (client / "curl.1000.stderr").stat().st_size == 0,

    "payload_size_ok":
        (client / "received.bin").stat().st_size == 65536,

    "payload_identical": identical(
        reference / "content" / "payload.bin",
        client / "received.bin"
    ),

    "statistics_identical": identical(
        original / "sim-stats.json",
        recovered / "sim-stats.json"
    ),

    "warnings_identical":
        warnings(reference / "evidence" / "run-01.log")
        == warnings(
            root / "experiment" / "run-03-recovery.log"
        ),
}

for host in ("client", "server"):
    for interface in ("eth0", "lo"):
        relative = Path("hosts") / host / f"{interface}.pcap"

        checks[f"{host}_{interface}_identical"] = identical(
            original / relative,
            recovered / relative
        )

checks["historical_integrity"] = all(
    digest(reference / filename) == expected
    for expected, filename in (
        line.split("  ", 1)
        for line in (
            reference / "SHA256SUMS.txt"
        ).read_text().splitlines()
    )
)

result = {
    "checks": checks,
    "checks_passed": sum(checks.values()),
    "checks_total": len(checks),
    "all_checks_passed": all(checks.values())
}

print(json.dumps(result, indent=4))

raise SystemExit(0 if result["all_checks_passed"] else 1)
