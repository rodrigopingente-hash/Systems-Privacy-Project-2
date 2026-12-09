from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
runs = root / "runs"
original = (root / "content/payload.bin").read_bytes()

results = {}

for run in ("run-01", "run-02"):
    directory = runs / run
    received = (
        directory / "hosts/client/received.bin"
    ).read_bytes()

    log = (root / "evidence" / f"{run}.log").read_text()

    results[f"{run}_payload_identical"] = received == original

    results[f"{run}_payload_bytes"] = len(received)

    results[f"{run}_exit_code_ok"] = (
        "SIMULATION_EXIT_CODE=0" in log.splitlines()
    )

    results[f"{run}_warnings"] = sum(
        "[WARN]" in line for line in log.splitlines()
    )

    stdout = list(
        (directory / "hosts/client").glob("curl.*.stdout")
    )

    results[f"{run}_http_200"] = any(
        p.read_text().strip() == "HTTP_STATUS=200"
        for p in stdout
    )

for host in ("client", "server"):
    for interface in ("eth0", "lo"):
        relative = Path("hosts") / host / f"{interface}.pcap"

        first = (runs / "run-01" / relative).read_bytes()
        second = (runs / "run-02" / relative).read_bytes()

        results[f"{host}_{interface}_identical"] = first == second

        results[f"{host}_{interface}_bytes"] = [
            len(first), len(second)
        ]

        results[f"{host}_{interface}_sha256"] = [
            hashlib.sha256(first).hexdigest(),
            hashlib.sha256(second).hexdigest()
        ]

first_stats = json.loads(
    (runs / "run-01/sim-stats.json").read_text()
)

second_stats = json.loads(
    (runs / "run-02/sim-stats.json").read_text()
)

results["statistics_identical"] = first_stats == second_stats

checks = [
    value for key, value in results.items()
    if isinstance(value, bool)
]

results["all_checks_passed"] = all(checks)

print(json.dumps(results, indent=4))

raise SystemExit(0 if results["all_checks_passed"] else 1)
