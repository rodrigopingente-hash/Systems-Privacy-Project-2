# Avaliação comparativa de classificação sintética

## Objetivo

Comparar Pearson, Cross-Correlation e Spearman
na distinção de séries numéricas sintéticas
relacionadas e independentes.

## Metodologia

- Sequências de 256 observações.
- 600 pares de calibração, seed 42.
- 1200 pares de avaliação, seed 43.
- Classes equilibradas.
- Relações lineares e não lineares.
- Cinco intensidades de associação.
- Três níveis de ruído.
- 5400 avaliações das métricas.
- Limiar selecionado exclusivamente na calibração.
- Maximização do índice de Youden.

## Resultados

| Indicador | Pearson | Cross-Correlation | Spearman |
|---|---:|---:|---:|
| TP | 514 | 514 | 518 |
| FP | 21 | 21 | 27 |
| TN | 579 | 579 | 573 |
| FN | 86 | 86 | 82 |
| TPR | 85.67% | 85.67% | 86.33% |
| FPR | 3.50% | 3.50% | 4.50% |
| Accuracy | 91.08% | 91.08% | 90.92% |
| Precision | 96.07% | 96.07% | 95.05% |
| F1 | 0.905727 | 0.905727 | 0.904803 |
| AUC | 0.966881 | 0.966881 | 0.965067 |
| Tempo mediano (ms) | 0.210751 | 0.206860 | 0.282516 |

## Interpretação

Spearman identificou mais quatro pares positivos,
mas produziu mais seis falsos positivos.

A maior sensibilidade foi acompanhada por uma
redução da precisão e da accuracy.

Pearson apresentou uma AUC ligeiramente superior.

Spearman apresentou um custo temporal mediano
superior ao de Pearson nesta execução.

Não foi demonstrada superioridade global de
Spearman.

## Limitações

- Dados exclusivamente sintéticos.
- Classes equilibradas.
- Uma realização de cada conjunto experimental.
- Ausência de avaliação de significância estatística.
- Ausência de intervalos de confiança.
- Ordem fixa de execução das métricas.
- Sequências de igual comprimento.
- Cross-Correlation limitada ao desfasamento zero.
- Ausência de correspondências entre fluxos Tor.
- Ausência de avaliação de identificação em rede.

A equivalência entre Pearson e Cross-Correlation
resulta da implementação e configuração utilizadas.

Os resultados não permitem generalizar a
superioridade de qualquer métrica.

## Reprodutibilidade

Script:

correlation/scripts/evaluate_synthetic_classification.py

Resultados:

results/metrics/improved-correlation/synthetic-classification/

Figuras:

results/figures/improved-correlation/synthetic-classification/
