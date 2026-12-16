# Avaliação comparativa consolidada das defesas

## Dummy Messages

A comparação funcional considerou cinco ensaios
por condição, excluindo os dois ensaios preliminares.

| Indicador | Baseline | Dummy |
|---|---:|---:|
| Ensaios | 5 | 5 |
| Mensagens legítimas aceites | 25 | 25 |
| Mensagens observadas | 25 | 35 |
| Mensagens artificiais | 0 | 10 |
| Overhead de mensagens | 0% | 40% |
| Duração média do ensaio (ms) | 1791.6988 | 1754.5468 |

A duração total dos ensaios não corresponde à
latência individual das mensagens legítimas.

## Microbenchmarks complementares

| Indicador | Referência | Lote aumentado |
|---|---:|---:|
| Serialização média (us) | 6.4686 | 6.6634 |
| Dimensão JSON (B) | 316 | 460 |
| Bytes aplicacionais TCP | 318 | 462 |
| RTT médio (ms) | 0.0828488 | 0.0911731 |

O overhead de serialização foi de 45.57%.

O overhead aplicacional TCP simplificado foi
de 45.28%.

Estes resultados foram obtidos em experiências
independentes e não representam medições
do protocolo integral do mix.

## Heartbeat autónomo

A avaliação TCP local considerou três cenários:
normal, confirmação ausente e confirmação tardia.

Foram registadas 12 emissões, oito entregas,
oito alertas de expiração e quatro entregas tardias.

O atraso médio de deteção foi de 1003.85 ms
no cenário de confirmação ausente e 1004.16 ms
no cenário de confirmação tardia.

Não ocorreram falsos alertas nas quatro
observações do cenário normal.

## Limitações

- Não foi medida a latência individual através
  do mix em condições comparativas.
- Não foi demonstrada significância estatística
  das diferenças temporais.
- As mensagens artificiais são distinguíveis.
- A ausência de confirmação não representa
  necessariamente uma perda real de rede.
- Não foi demonstrada a eficácia comparativa
  das defesas contra o ataque N-1.
- A deteção de uma expiração não demonstra
  prevenção ou mitigação de um ataque.
- Os resultados dos controlos neutros não
  constituem resultados de ataque.
- Os resultados históricos inconsistentes devem
  ser preservados, mas não utilizados como
  fonte primária das conclusões quantitativas.

## Fontes primárias

- results/metrics/n1-defenses/functional-comparison.json
- results/metrics/n1-defenses/functional-comparison.csv
- results/metrics/n1-defenses/dummy-performance.json
- results/metrics/n1-defenses/tcp-payload-benchmark.json
- results/metrics/n1-defenses/heartbeat-service-tcp.json

## Conclusão

As experiências demonstram funcionamento
dos mecanismos implementados em cenários
controlados e permitem caracterizar alguns
dos respetivos custos.

A eficácia comparativa de segurança permanece
uma questão experimental em aberto.
