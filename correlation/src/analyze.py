"""Interface de analise de sequencias IPAT."""

import argparse
import json
from dataclasses import asdict
from pathlib import Path
from time import perf_counter

from ipat import extract_ipat
from metrics import pearson_correlation, cross_correlation


def analyze_pair(client_path, exit_path, max_lag=None):

    x = extract_ipat(client_path)
    y = extract_ipat(exit_path)

    result = {
        "client_file": Path(client_path).name,
        "exit_file": Path(exit_path).name,
        "client_packets": int(x.size + 1),
        "exit_packets": int(y.size + 1),
        "client_ipat_count": int(x.size),
        "exit_ipat_count": int(y.size),
        "max_lag": max_lag
    }

    start = perf_counter()

    try:
        score = pearson_correlation(x, y)

        result["pearson"] = {
            "score": score,
            "status": "ok"
        }

    except ValueError as exc:

        result["pearson"] = {
            "score": None,
            "status": "undefined",
            "reason": str(exc)
        }

    result["pearson"]["runtime_seconds"] = (
        perf_counter() - start
    )

    start = perf_counter()

    try:
        cross = cross_correlation(x, y, max_lag)

        result["cross_correlation"] = {
            **asdict(cross),
            "status": "ok"
        }

    except ValueError as exc:

        result["cross_correlation"] = {
            "score": None,
            "status": "undefined",
            "reason": str(exc)
        }

    result["cross_correlation"]["runtime_seconds"] = (
        perf_counter() - start
    )

    return result


def main():

    parser = argparse.ArgumentParser(
        description="IPAT correlation analysis"
    )

    parser.add_argument("client")
    parser.add_argument("exit")
    parser.add_argument("--max-lag", type=int)
    parser.add_argument("--output", type=Path)

    args = parser.parse_args()

    if args.max_lag is not None and args.max_lag < 0:
        parser.error("--max-lag must be non-negative")

    result = analyze_pair(
        args.client,
        args.exit,
        args.max_lag
    )

    output = json.dumps(
        result,
        indent=2,
        allow_nan=False
    )

    if args.output:
        with args.output.open("x", encoding="utf-8") as file:
            file.write(output + "\n")

    print(output)


if __name__ == "__main__":
    main()
