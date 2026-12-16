# Avaliação do custo de serialização de Dummy Messages

## Metodologia

Foi realizado um microbenchmark local de serialização
e desserialização JSON de lotes sintéticos.

Foram realizadas 30 repetições por configuração,
alternando a ordem das duas condições.

## Resultados

| Indicador | Baseline | Dummy Messages |
|---|---:|---:|
| Repetições | 30 | 30 |
| Mensagens originais | 150 | 150 |
| Bytes por lote | 316 | 460 |
| Tempo médio (us) | 6.4686 | 6.6634 |
| Tempo mediano (us) | 5.077 | 6.1385 |
| Desvio-padrão (us) | 5.5201 | 1.9374 |

O overhead de serialização foi de 45.5696%,
correspondendo a 144 bytes adicionais por lote.

O overhead em número de mensagens foi de 40%.

## Limitações

O benchmark utiliza uma representação JSON sintética.

Os resultados não representam diretamente o protocolo
integral do mix nem o tráfego efetivo da rede.

Não foi medida a latência end-to-end.

Não foi demonstrada significância estatística das
diferenças temporais.

Não foi avaliada a eficácia de segurança.

## Evidências

- n1-defenses/scripts/evaluate_dummy_performance.py
- results/metrics/n1-defenses/dummy-performance.json
