import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

RUNS = ("run-01", "run-02")

TOR_HOSTS = (
    "4uthority",
    "exit1",
    "exit2",
    "relay1",
    "relay2",
    "relay3",
    "relay4",
    "torclient",
)

TGEN_HOSTS = {
    "client": 10,
    "torclient": 10,
    "fileserver": 20,
}

HOSTS = sorted(set(TOR_HOSTS) | set(TGEN_HOSTS))

checks = {}
bootstrap_times = {}


def sha256(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)

    return digest.hexdigest()


def read_logs(directory, pattern):
    files = sorted(directory.glob(pattern))

    if not files:
        raise FileNotFoundError(f"{directory}/{pattern}")

    return "\n".join(
        path.read_text(errors="replace")
        for path in files
    )


for run in RUNS:
    directory = ROOT / "runs" / run
    hosts = directory / "hosts"

    main_log = (
        ROOT / "evidence" / f"{run}.log"
    ).read_text(errors="replace")

    checks[f"{run}/exit_code"] = (
        "SHADOW_EXIT_CODE=0" in main_log
    )

    checks[f"{run}/shadow_completed"] = (
        "Shadow completed successfully" in main_log
    )

    checks[f"{run}/shadow_errors"] = (
        re.search(r"\[ERROR\]", main_log) is None
    )

    bootstrap_times[run] = {}

    for host in TOR_HOSTS:
        log = read_logs(hosts / host, "tor.*.stdout")

        match = re.search(
            r"Jan 01 (\d{2}:\d{2}:\d{2}\.\d+)"
            r".*Bootstrapped 100%",
            log,
        )

        checks[f"{run}/{host}/bootstrap"] = bool(match)

        bootstrap_times[run][host] = (
            match.group(1) if match else None
        )

    for host, expected in TGEN_HOSTS.items():
        log = read_logs(hosts / host, "tgen.*.stdout")

        checks[f"{run}/{host}/stream_success"] = (
            log.count("[stream-success]") == expected
        )

        checks[f"{run}/{host}/stream_error"] = (
            log.count("[stream-error]") == 0
        )

        if host == "torclient":
            successes = [
                line for line in log.splitlines()
                if "[stream-success]" in line
            ]

            checks[f"{run}/{host}/socks_proxy"] = (
                len(successes) == expected
                and all(
                    "proxy=localhost:127.0.0.1:9000" in line
                    for line in successes
                )
            )

    stderr_files = list(hosts.rglob("*.stderr"))

    checks[f"{run}/stderr_empty"] = (
        len(stderr_files) == 11
        and all(
            path.stat().st_size == 0
            for path in stderr_files
        )
    )

    expected_pcaps = {
        f"{host}/{interface}.pcap"
        for host in HOSTS
        for interface in ("eth0", "lo")
    }

    actual_pcaps = {
        str(path.relative_to(hosts))
        for path in hosts.rglob("*.pcap")
    }

    checks[f"{run}/pcap_inventory"] = (
        actual_pcaps == expected_pcaps
    )

    for host in HOSTS:
        path = hosts / host / "eth0.pcap"

        checks[f"{run}/{host}/eth0_nonempty"] = (
            path.is_file()
            and path.stat().st_size > 24
        )

    loopback = hosts / "torclient" / "lo.pcap"

    checks[f"{run}/torclient/loopback_nonempty"] = (
        loopback.is_file()
        and loopback.stat().st_size > 24
    )


checks["comparison/bootstrap_times"] = (
    bootstrap_times["run-01"]
    == bootstrap_times["run-02"]
)

for host in HOSTS:
    for interface in ("eth0", "lo"):
        relative = f"hosts/{host}/{interface}.pcap"

        first = ROOT / "runs/run-01" / relative
        second = ROOT / "runs/run-02" / relative

        checks[f"comparison/{relative}"] = (
            first.is_file()
            and second.is_file()
            and first.stat().st_size
            == second.stat().st_size
            and sha256(first) == sha256(second)
        )


first = ROOT / "runs/run-01/sim-stats.json"
second = ROOT / "runs/run-02/sim-stats.json"

checks["comparison/sim_stats"] = (
    sha256(first) == sha256(second)
)

passed = sum(checks.values())
total = len(checks)

result = {
    "experiment": "03-tor-tgen-network",
    "runs": list(RUNS),
    "bootstrap_times": bootstrap_times,
    "checks": checks,
    "passed": passed,
    "failed": total - passed,
    "total": total,
    "status": "PASS" if passed == total else "FAIL",
}

print(json.dumps(result, indent=2))

raise SystemExit(0 if passed == total else 1)
