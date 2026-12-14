"""Sintese cientifica dos resultados numericos sinteticos."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

METRICS = ROOT / "results/metrics/improved-correlation"

source = METRICS / "synthetic-summary.json"

data = json.loads(source.read_text(encoding="utf-8"))

rows = data["summaries"]

assert len(rows) == 18

assert data["synthetic_experiments"] == 600
assert data["metric_evaluations"] == 1800

assert data["defined_results"] == 1500
assert data["undefined_results"] == 300


def get(scenario, method):
    return next(
        row for row in rows
        if row["scenario"] == scenario
        and row["method"] == method
    )


nonlinear_p = get("nonlinear", "Pearson")
nonlinear_s = get("nonlinear", "Spearman")

noise_p = get("noise", "Pearson")
noise_s = get("noise", "Spearman")

difference = (
    nonlinear_s["mean_score"]
    - nonlinear_p["mean_score"]
)

relative_difference = (
    100 * difference / nonlinear_p["mean_score"]
)

noise_difference = (
    noise_s["mean_score"]
    - noise_p["mean_score"]
)

scenarios = (
    "identical",
    "linear",
    "nonlinear",
    "noise",
    "independent",
)

runtime_comparison = []

for scenario in scenarios:

    pearson = get(scenario, "Pearson")
    spearman = get(scenario, "Spearman")

    runtime_comparison.append({
        "scenario": scenario,
        "pearson_median_ms": pearson["median_runtime_ms"],
        "spearman_median_ms": spearman["median_runtime_ms"],
        "runtime_ratio": (
            spearman["median_runtime_ms"]
            / pearson["median_runtime_ms"]
        ),
    })

result = {
    "nonlinear_absolute_difference": difference,
    "nonlinear_relative_difference_percent": relative_difference,
    "noise_absolute_difference": noise_difference,
    "runtime_comparison": runtime_comparison,
    "equal_length_cross_correlation_lag_zero": True,
    "synthetic_evaluation_completed": True,
    "network_evaluation_completed": False,
    "general_superiority_demonstrated": False,
}

with (
    METRICS / "scientific-summary.json"
).open("x", encoding="utf-8") as stream:

    json.dump(
        result,
        stream,
        indent=2,
        allow_nan=False,
    )

    stream.write("\n")

print(json.dumps(result, indent=2))

document = f"""# Síntese científica da avaliação sintética

## Resultados

Foram realizadas 600 experiências artificiais,
correspondentes a 1800 avaliações de métricas.

No cenário monotónico não linear:

- Pearson: {nonlinear_p["mean_score"]:.6f}.
- Spearman: {nonlinear_s["mean_score"]:.6f}.
- Diferença absoluta: {difference:.6f}.
- Diferença relativa: {relative_difference:.4f}%.

No cenário com ruído:

- Pearson: {noise_p["mean_score"]:.6f}.
- Spearman: {noise_s["mean_score"]:.6f}.
- Diferença absoluta: {noise_difference:.6f}.

## Interpretação

Spearman representa adequadamente a associação
monotónica não linear utilizada na experiência.

A diferença entre coeficientes não representa
uma taxa de sucesso de identificação.

Pearson e Cross-Correlation apresentam resultados
equivalentes porque as sequências possuem o mesmo
comprimento e apenas o lag zero é considerado.

## Custo computacional

Os tempos registados são exploratórios.

Spearman apresentou maior tempo mediano de
execução nos cinco cenários definidos.

## Limitações

- Avaliação exclusivamente sintética.
- Uma configuração de comprimento.
- Uma seed principal.
- Ausência de avaliação de desalinhamentos locais.
- Ausência de avaliação de comprimentos diferentes.
- Ausência de validação independente em rede.
- Ausência de demonstração de superioridade geral.
- Referências bibliográficas por verificar.
- Figuras ainda não inspecionadas visualmente.

## Estado

A implementação e a caracterização matemática
da métrica estão concluídas.

A avaliação integral da componente de correlação
em rede permanece pendente.
"""

path = (
    ROOT / "experiments/improved-correlation/scientific-summary.md"
)

with path.open("x", encoding="utf-8") as stream:
    stream.write(document)

print("SCIENTIFIC_SUMMARY_GENERATED")
