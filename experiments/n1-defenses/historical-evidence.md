# Proveniência dos resultados experimentais históricos

## Contexto

Durante a avaliação funcional das defesas foram
produzidos scripts auxiliares, resultados preliminares
e resumos experimentais.

Alguns resultados derivados apresentaram inconsistências
na contabilização das mensagens artificiais e na
interpretação das métricas experimentais.

Os ficheiros históricos são preservados para garantir
a rastreabilidade do trabalho desenvolvido.

## Ficheiros históricos

- n1-defenses/scripts/analyze_defensive_runs.py
- n1-defenses/scripts/record_defensive_run.py
- n1-defenses/scripts/run_defensive_experiment.sh
- results/metrics/n1-defenses/experimental-runs.csv
- results/metrics/n1-defenses/experimental-runs.json
- results/metrics/n1-defenses/defensive-evaluation-summary.json
- experiments/n1-defenses/experimental-comparison.md

## Limitações conhecidas

- Inconsistências na contabilização de mensagens
  artificiais em resultados derivados.
- Possível presença de caminhos absolutos dependentes
  do ambiente experimental original.
- Os controlos neutros não permitem calcular taxas
  de sucesso de ataque.
- A duração total dos ensaios não corresponde à
  latência individual das mensagens legítimas.

## Resultados de referência

As conclusões quantitativas devem utilizar:

- results/metrics/n1-defenses/functional-comparison.csv
- results/metrics/n1-defenses/functional-comparison.json
- experiments/n1-defenses/functional-comparison-validation.md
- experiments/n1-defenses/comparative-assessment.md

Os ficheiros históricos não substituem os resultados
corrigidos e não são considerados implementações
experimentais integralmente validadas.
