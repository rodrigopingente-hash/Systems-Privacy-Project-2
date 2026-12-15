# Avaliação sintética Top-1

## Objetivo

Avaliar a identificação entre candidatos num conjunto
de séries numéricas sintéticas com correspondência conhecida.

## Metodologia

- 20 referências e 20 candidatos por repetição.
- 30 repetições por nível de ruído.
- Sequências com 256 observações.
- Seed: 20261215.
- Ruído gaussiano aditivo.
- Ordem dos candidatos aleatorizada.
- Empates e resultados indefinidos contabilizados.
- Probabilidade de acerto aleatório: 5%.

## Resultados

| Método | Ruído | Top-1 (%) | Empates | Indefinidos |
|---|---:|---:|---:|---:|
| pearson | 0.05 | 100.00 | 0 | 0 |
| cross_correlation | 0.05 | 100.00 | 0 | 0 |
| spearman | 0.05 | 100.00 | 0 | 0 |
| pearson | 0.25 | 100.00 | 0 | 0 |
| cross_correlation | 0.25 | 100.00 | 0 | 0 |
| spearman | 0.25 | 100.00 | 0 | 0 |
| pearson | 0.50 | 100.00 | 0 | 0 |
| cross_correlation | 0.50 | 100.00 | 0 | 0 |
| spearman | 0.50 | 100.00 | 0 | 0 |

## Limitações

Os dados são exclusivamente sintéticos.
O modelo de ruído é linear e aditivo.
As sequências têm igual comprimento.
Cross-correlation está limitada ao desfasamento zero.
Não existe correspondência experimental entre fluxos Tor.
Não foi realizada avaliação de significância estatística.
Os resultados não demonstram eficácia de identificação
de comunicações numa rede Tor.

A avaliação de TPR e FPR permanece documentada
na experiência de classificação sintética anterior.

## Reprodutibilidade

- correlation/scripts/evaluate_synthetic_top1.py
- results/metrics/improved-correlation/synthetic-top1.json
