"""Consolidacao dos resultados funcionais das defesas."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

METRICS = ROOT / "results/metrics/n1-defenses"

sources = {}


def load(name):

    path = METRICS / name

    sources[name] = hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

    return json.loads(
        path.read_text(encoding="utf-8")
    )


dummy = load("integrated-dummy.json")

heartbeat = load("integrated-observer.json")

tcp = load("heartbeat-observer-tcp-summary.json")

assert dummy["functional_integration_validated"]
assert dummy["messages_accepted"] == 5
assert dummy["distinct_expected_bodies_observed"] == 5
assert dummy["dummy_messages_observed"] == 2
assert dummy["batch_size_observed"] == 7

assert heartbeat["heartbeat_observer_integrated"]
assert heartbeat["threshold"] == 5
assert heartbeat["scenarios_passed"] == 1

normal = heartbeat["results"][0]

assert normal["acknowledged"]
assert not normal["expired"]

assert tcp["total_experiments"] == 30
assert tcp["experiments_passed"] == 30
assert tcp["duplicate_alerts"] == 0

assert not dummy["attack_mitigation_demonstrated"]
assert not heartbeat["attack_mitigation_demonstrated"]
assert not tcp["attack_mitigation_demonstrated"]

original = dummy["messages_accepted"]
artificial = dummy["dummy_messages_observed"]

overhead = 100 * artificial / original

assert overhead == dummy["message_overhead_percent"]

summary = {
    "scope": "functional_defensive_validation",
    "localhost_only": True,
    "synthetic_messages": True,
    "dummy_messages": {
        "original_messages": original,
        "artificial_messages": artificial,
        "batch_size": dummy["batch_size_observed"],
        "message_preservation_percent": (
            100
            * dummy["distinct_expected_bodies_observed"]
            / original
        ),
        "message_overhead_percent": overhead,
        "integrated_path_validated": True,
        "indistinguishability_demonstrated": False,
    },
    "heartbeat": {
        "integrated_path_validated": True,
        "integrated_scenarios": 1,
        "threshold": heartbeat["threshold"],
        "timeout_seconds": normal["timeout_seconds"],
        "integrated_delivery_latency_ms": (
            normal["delivery_latency_seconds"] * 1000
        ),
        "integrated_alerts": (
            normal["monitor_statistics"]["alerts"]
        ),
        "tcp_experiments": tcp["total_experiments"],
        "tcp_experiments_passed": tcp["experiments_passed"],
        "tcp_duplicate_alerts": tcp["duplicate_alerts"],
        "tcp_scenarios": tcp["summary"],
        "missing_and_late_full_mix_path_validated": False,
        "continuous_heartbeat_overhead_measured": False,
    },
    "limitations": {
        "attack_baseline_available": False,
        "attack_mitigation_demonstrated": False,
        "anonymity_improvement_demonstrated": False,
        "comparative_security_superiority_demonstrated": False,
    },
    "source_sha256": sources,
}

output = METRICS / "consolidated-defensive-evidence.json"

with output.open("x", encoding="utf-8") as file:
    json.dump(
        summary,
        file,
        indent=2,
        allow_nan=False,
    )

print(json.dumps(summary, indent=2))

print("DEFENSIVE_EVIDENCE_CONSOLIDATED")
