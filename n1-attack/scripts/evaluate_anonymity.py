import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "n1-attack/src"))

from anonymity_model import evaluate_anonymity

output = ROOT / "results/metrics/lab8"

rows = [
    evaluate_anonymity(n, k)
    for n in (3, 5, 10, 20)
    for k in range(n)
]

with (output / "anonymity-model.csv").open(
    "x", newline="", encoding="utf-8"
) as stream:
    writer = csv.DictWriter(
        stream,
        fieldnames=list(rows[0]),
        lineterminator="\n",
    )
    writer.writeheader()
    writer.writerows(rows)

summary = {
    "method": "analytical_uniform_candidates",
    "scenarios": len(rows),
    "thresholds": [3, 5, 10, 20],
    "baseline_n5": evaluate_anonymity(5, 0),
    "single_candidate_n5": evaluate_anonymity(5, 4),
    "empirical_measurements": False,
}

with (output / "anonymity-model.json").open(
    "x", encoding="utf-8"
) as stream:
    json.dump(summary, stream, indent=2)
    stream.write("\n")

print(json.dumps(summary, indent=2))
