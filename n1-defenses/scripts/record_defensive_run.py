#!/usr/bin/env python3
"""Regista os resultados observados de uma execução do cenário N-1 em CSV/JSON."""

import argparse
import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ATTACK_SUCCESS_RE = re.compile(r"ATTACK RESULT", re.IGNORECASE)
ALERT_RE = re.compile(r"\b(ALERT|EXPIRED|UNAVAILABLE|LATE)\b", re.IGNORECASE)
TRIAL_DURATION_RE = re.compile(r"END_TO_END_LATENCY_MS:\s*([0-9]+(?:\.[0-9]+)?)", re.IGNORECASE)
MSG_LATENCY_RE = re.compile(
    r"(?:MSG_END_TO_END_MS|msg_latency_ms)\s*[:=]\s*([0-9]+(?:\.[0-9]+)?)",
    re.IGNORECASE,
)
DUMMY_TOKEN_RE = re.compile(r"(?:__def_dummy_[A-Za-z0-9_]+__|_def_d[0-9]+|dummy[_-][A-Za-z0-9_-]+)", re.IGNORECASE)


def parse_logs(run_dir: Path) -> dict:
    combined_lines: list[str] = []
    log_files = sorted(run_dir.glob("*.log"))
    for lf in log_files:
        combined_lines.extend(lf.read_text(encoding="utf-8", errors="replace").splitlines())

    full_text = "\n".join(combined_lines)
    attack_observed = bool(ATTACK_SUCCESS_RE.search(full_text))
    alerts_count = sum(1 for line in combined_lines if ALERT_RE.search(line))

    trial_durations = [float(m.group(1)) for m in TRIAL_DURATION_RE.finditer(full_text)]
    msg_latencies = [float(m.group(1)) for m in MSG_LATENCY_RE.finditer(full_text)]

    receiver_text = ""
    receiver_log = run_dir / "receiver.log"
    if receiver_log.exists():
        receiver_text = receiver_log.read_text(encoding="utf-8", errors="replace")

    dummy_matches = DUMMY_TOKEN_RE.findall(receiver_text)
    unique_dummies = sorted({tok.strip() for tok in dummy_matches if tok.strip()})
    neutral_control_used = (run_dir / "control_server.log").exists()

    return {
        "log_files_count": len(log_files),
        "neutral_control_used": int(neutral_control_used),
        "attack_observed": int(attack_observed),
        "alerts_count": alerts_count,
        "trial_duration_ms_samples": trial_durations,
        "mean_trial_duration_ms": (sum(trial_durations) / len(trial_durations)) if trial_durations else None,
        "end_to_end_latency_ms_samples": msg_latencies,
        "mean_end_to_end_latency_ms": (sum(msg_latencies) / len(msg_latencies)) if msg_latencies else None,
        "dummy_token_occurrences_receiver": len(dummy_matches),
        "unique_dummy_identifiers_count": len(unique_dummies),
        "unique_dummy_identifiers": unique_dummies,
    }


def append_csv(csv_path: Path, row: dict) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "recorded_at_utc",
        "run_id",
        "condition",
        "defense",
        "threshold",
        "neutral_control_used",
        "attack_observed",
        "alerts_count",
        "mean_trial_duration_ms",
        "mean_end_to_end_latency_ms",
        "dummy_token_occurrences_receiver",
        "unique_dummy_identifiers_count",
        "run_dir",
    ]
    write_header = not csv_path.exists()
    with csv_path.open("a", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        if write_header:
            writer.writeheader()
        writer.writerow({k: row.get(k, "") for k in fieldnames})


def main() -> None:
    parser = argparse.ArgumentParser(description="Regista resultados de uma execução N-1.")
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--condition", required=True)
    parser.add_argument("--defense", required=True, choices=["none", "dummy", "heartbeat", "both"])
    parser.add_argument("--threshold", type=int, default=5)
    parser.add_argument(
        "--out-csv",
        type=Path,
        default=Path("results/metrics/n1-defenses/experimental-runs.csv"),
    )
    parser.add_argument(
        "--out-json",
        type=Path,
        default=Path("results/metrics/n1-defenses/experimental-runs.json"),
    )
    args = parser.parse_args()

    if not args.run_dir.is_dir():
        raise SystemExit(f"Diretoria inexistente: {args.run_dir}")

    parsed = parse_logs(args.run_dir)
    record = {
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "run_id": args.run_dir.name,
        "condition": args.condition,
        "defense": args.defense,
        "threshold": args.threshold,
        "run_dir": str(args.run_dir),
        **parsed,
    }

    append_csv(args.out_csv, record)

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    existing: list[dict] = []
    if args.out_json.exists():
        loaded = json.loads(args.out_json.read_text(encoding="utf-8"))
        if isinstance(loaded, list):
            existing = loaded
    existing.append(record)
    args.out_json.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
