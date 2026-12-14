# Modelo analítico de anonimato

## Objetivo

Estabelecer uma referência matemática para
a avaliação da perda de anonimato em lotes
de mensagens sintéticas.

## Modelo

Seja N a dimensão do lote e K o número
de mensagens conhecidas pelo observador.

A dimensão do conjunto de candidatos é:

A = N - K

Assumindo candidatos indistinguíveis e equiprováveis:

P = 1 / A

H = log2(A)

A redução relativa do conjunto é K / N.

## Metodologia

Foram considerados quatro thresholds:

- N = 3
- N = 5
- N = 10
- N = 20

Foram avaliados 38 cenários analíticos.

## Resultados

Para N = 5 e K = 0:

- Conjunto de anonimato: 5.
- Probabilidade teórica: 20%.
- Entropia: 2,321928 bits.

Para N = 5 e K = 4:

- Conjunto de anonimato: 1.
- Probabilidade teórica: 100%.
- Entropia: 0 bits.
- Redução do conjunto: 80%.

Os oito testes automatizados do modelo
foram concluídos com sucesso.

## Limitações

Os resultados são analíticos e não empíricos.

A hipótese de equiprobabilidade não foi
demonstrada experimentalmente.

O modelo não representa atrasos, perdas,
metadados, tráfego concorrente ou comportamento
temporal dos participantes.

A dimensão do conjunto de candidatos não
garante, isoladamente, anonimato efetivo.

Este modelo não substitui a demonstração
experimental solicitada no enunciado.

## Reprodutibilidade

Os resultados são gerados por evaluate_anonymity.py.

As figuras são produzidas por plot_anonymity.py,
utilizando o ambiente Python da fase de correlação.

Os resultados encontram-se em results/metrics/lab8
e as figuras em results/figures/lab8.
