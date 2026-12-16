# Avaliação complementar do custo de comunicação TCP

## Metodologia

Foram realizadas 30 repetições por dimensão de
payload, alternando a ordem das condições.

A comunicação ocorreu exclusivamente em localhost.

Cada transferência foi confirmada através de uma
resposta aplicacional de dois bytes.

O relógio monotónico foi utilizado para medir o RTT.

## Resultados

| Indicador | 316 B | 460 B |
|---|---:|---:|
| Repetições | 30 | 30 |
| Entregas confirmadas | 30 | 30 |
| Bytes aplicacionais | 318 | 462 |
| RTT médio (ms) | 0.0828488 | 0.0911731 |
| RTT mediano (ms) | 0.057243 | 0.0680015 |
| Desvio-padrão (ms) | 0.0564454 | 0.0552993 |
| P95 (ms) | 0.245164 | 0.229457 |

O overhead aplicacional foi de aproximadamente
45.28%, correspondendo a 144 bytes adicionais.

A diferença média observada no RTT foi de
aproximadamente 8.32 microssegundos.

## Limitações

O benchmark utiliza payloads sintéticos.

Não representa o protocolo integral do mix.

O RTT não corresponde à latência individual
das mensagens legítimas através do mix.

Os bytes contabilizados excluem cabeçalhos TCP/IP
e custos de estabelecimento das ligações.

Não foi demonstrada significância estatística
das diferenças temporais.

Não foi avaliada a eficácia de segurança.

## Evidências

- n1-defenses/scripts/benchmark_tcp_payload.py
- results/metrics/n1-defenses/tcp-payload-benchmark.json
