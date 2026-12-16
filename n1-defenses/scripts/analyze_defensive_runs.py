#!/usr/bin/env python3
"""Calcula estatísticas e comparação defensiva sobre execuções registadas."""

import argparse
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path


def wilson_ci95(successes: int, total: int) -> tuple[float | None, float | None]:
    if total <= 0:
        return None, None
    z = 1.959963984540054
    p = successes / total
    denom = 1.0 + (z * z) / total
    center = (p + (z * z) / (2.0 * total)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * total)) / total)) / denom
    return max(0.0, center - half), min(1.0, center + half)


def summarize_group(rows: list[dict], baseline_rate: float | None) -> dict:
    n = len(rows)
    neutral_runs = sum(int(r.get("neutral_control_used", 0)) for r in rows)
    attack_executed = neutral_runs < n

    attacks = sum(int(r.get("attack_observed", 0)) for r in rows)
    alerts = [float(r.get("alerts_count", 0)) for r in rows]
    durations = [
        float(r["mean_trial_duration_ms"])
        for r in rows
        if r.get("mean_trial_duration_ms") is not None
    ]
    e2e_latencies = [
        float(r["mean_end_to_end_latency_ms"])
        for r in rows
        if r.get("mean_end_to_end_latency_ms") is not None
    ]
    unique_dummies = [
        float(r.get("unique_dummy_identifiers_count", r.get("defensive_dummies_observed", 0)))
        for r in rows
    ]
    token_occurrences = [
        float(r.get("dummy_token_occurrences_receiver", 0))
        for r in rows
    ]

    if attack_executed and n > 0:
        rate = attacks / n
        ci_low, ci_high = wilson_ci95(attacks, n)
        reduction_pp = ((baseline_rate - rate) * 100.0) if baseline_rate is not None else None
        attack_status = "evaluated"
    else:
        rate = None
        ci_low, ci_high = None, None
        reduction_pp = None
        attack_status = "not_applicable_neutral_control"

    return {
        "runs": n,
        "neutral_control_runs": neutral_runs,
        "attack_evaluation_status": attack_status,
        "attack_observed_count": attacks,
        "attack_success_rate": rate,
        "wilson_95_ci": [ci_low, ci_high],
        "attack_reduction_vs_baseline_pp": reduction_pp,
        "alerts_mean": statistics.mean(alerts) if alerts else 0.0,
        "alerts_median": statistics.median(alerts) if alerts else 0.0,
        "trial_duration_ms": {
            "count": len(durations),
            "mean": statistics.mean(durations) if durations else None,
            "median": statistics.median(durations) if durations else None,
            "stdev": statistics.stdev(durations) if len(durations) > 1 else 0.0 if durations else None,
        },
        "end_to_end_latency_ms": {
            "count": len(e2e_latencies),
            "mean": statistics.mean(e2e_latencies) if e2e_latencies else None,
            "median": statistics.median(e2e_latencies) if e2e_latencies else None,
            "stdev": (
                statistics.stdev(e2e_latencies)
                if len(e2e_latencies) > 1
                else 0.0
                if e2e_latencies
                else None
            ),
        },
        "unique_dummies_mean": statistics.mean(unique_dummies) if unique_dummies else 0.0,
        "dummy_token_occurrences_mean": statistics.mean(token_occurrences) if token_occurrences else 0.0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Avaliação estatística e defensiva N-1.")
    parser.add_argument(
        "--input-json",
        type=Path,
        default=Path("results/metrics/n1-defenses/experimental-runs.json"),
    )
    parser.add_argument(
        "--output-json",
        type=Path,
        default=Path("results/metrics/n1-defenses/defensive-evaluation-summary.json"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path("experiments/n1-defenses/experimental-comparison.md"),
    )
    args = parser.parse_args()

    if not args.input_json.exists():
        raise SystemExit(f"Ficheiro de entrada inexistente: {args.input_json}")

    records = json.loads(args.input_json.read_text(encoding="utf-8"))
    grouped: dict[str, list[dict]] = defaultdict(list)
    for rec in records:
        grouped[str(rec.get("condition", "unknown"))].append(rec)

    baseline_rows = grouped.get("baseline", [])
    baseline_has_attack = bool(baseline_rows) and all(
        int(r.get("neutral_control_used", 0)) == 0 for r in baseline_rows
    )
    baseline_rate = (
        (sum(int(r.get("attack_observed", 0)) for r in baseline_rows) / len(baseline_rows))
        if baseline_has_attack
        else None
    )

    summary = {
        "total_runs": len(records),
        "baseline_condition": "baseline",
        "baseline_attack_success_rate": baseline_rate,
        "conditions": {
            cond: summarize_group(rows, baseline_rate) for cond, rows in sorted(grouped.items())
        },
        "methodological_notes": [
            "Quando neutral_control_used=1, a taxa de sucesso do ataque é reportada como Não aplicável.",
            "mean_trial_duration_ms mede a duração do ensaio (incluindo esperas), não a latência individual por mensagem.",
            "unique_dummies_mean contabiliza identificadores distintos no receiver.log, separando-os das ocorrências textuais.",
        ],
    }

    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    md_lines = [
        "# Avaliação experimental comparativa das defesas N-1",
        "",
        "| Condição | Execuções | Ataques executados | Taxa sucesso | IC 95% (Wilson) | Dummies distintos (média) | Duração ensaio média (ms) | Latência E2E média (ms) |",
        "|---|---:|---:|---|---|---:|---:|---:|",
    ]
    for cond, st in summary["conditions"].items():
        atk_exec_str = "Não" if st["attack_evaluation_status"] != "evaluated" else str(st["attack_observed_count"])
        rate_str = (
            f"{st['attack_success_rate']*100:.2f}%"
            if st["attack_success_rate"] is not None
            else "Não aplicável"
        )
        ci_str = (
            f"[{st['wilson_95_ci'][0]*100:.2f}%, {st['wilson_95_ci'][1]*100:.2f}%]"
            if st["wilson_95_ci"][0] is not None
            else "Não aplicável"
        )
        dum_str = f"{st['unique_dummies_mean']:.2f}"
        dur_str = (
            f"{st['trial_duration_ms']['mean']:.2f}"
            if st["trial_duration_ms"]["mean"] is not None
            else "N/A"
        )
        e2e_str = (
            f"{st['end_to_end_latency_ms']['mean']:.2f}"
            if st["end_to_end_latency_ms"]["mean"] is not None
            else "N/A"
        )
        md_lines.append(
            f"| {cond} | {st['runs']} | {atk_exec_str} | {rate_str} | {ci_str} | {dum_str} | {dur_str} | {e2e_str} |"
        )

    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(args.output_md.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
