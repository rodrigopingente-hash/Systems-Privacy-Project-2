import argparse
import json
import hashlib
from pathlib import Path

parser = argparse.ArgumentParser()

parser.add_argument("run", type=Path)
parser.add_argument("output", type=Path)

args = parser.parse_args()

results = []

for host in ("client", "torclient", "fileserver"):

    logs = sorted(
        (args.run / "hosts" / host).glob("tgen.*.stdout")
    )

    if len(logs) != 1:
        raise RuntimeError(
            f"Expected one TGen stdout log for {host}"
        )

    path = logs[0]
    raw = path.read_bytes()
    lines = raw.decode("utf-8").splitlines()

    success = [
        line for line in lines
        if "stream-success" in line
    ]

    errors = [
        line for line in lines
        if "stream-error" in line
    ]

    result = {
        "host": host,
        "log": path.name,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "log_bytes": len(raw),
        "success_events": len(success),
        "error_events": len(errors)
    }

    results.append(result)

    print(json.dumps(result, indent=2))

    print("First success event:")
    print(success[0] if success else "NONE")

    print("Last success event:")
    print(success[-1] if success else "NONE")

with args.output.open("x", encoding="utf-8") as file:
    json.dump(results, file, indent=2)

print("TGEN_SUMMARY_GENERATED")
