# Avaliação funcional comparativa — 15 ensaios

## Metodologia

Foram analisados cinco ensaios por condição:
baseline, Dummy Messages e Heartbeat.

Cada ensaio incluiu cinco mensagens legítimas
em ambiente laboratorial local.

Os resultados foram corrigidos mediante análise
dos logs originais, sem repetir as experiências.

## Resultados

| Indicador | Baseline | Dummy | Heartbeat |
|---|---:|---:|---:|
| Ensaios | 5 | 5 | 5 |
| Mensagens enviadas | 25 | 25 | 25 |
| Mensagens legítimas observadas | 25 | 25 | 25 |
| Mensagens artificiais | 0 | 10 | 0 |
| Overhead de mensagens | 0% | 40% | 0% |
| Amostras de latência | 25 | 25 | 25 |
| Média do cliente (ms) | 198.3868 | 202.28328 | 188.39532 |
| Mediana (ms) | 192.326 | 191.731 | 178.467 |
| Desvio-padrão (ms) | 18.63232 | 27.19348 | 27.52986 |

## Interpretação

A preservação das mensagens legítimas nos lotes
observados foi de 100% nas três condições.

A condição Dummy apresentou overhead de 40%
em número de mensagens.

As diferenças de latência são descritivas e
não demonstram significância estatística.

## Correções metodológicas

Os resultados preliminares contabilizavam apenas
uma confirmação individual por ensaio.

A análise corrigida distingue mensagens observadas
nos lotes de entregas individuais confirmadas.

O overhead foi recalculado a partir das mensagens
artificiais efetivamente observadas.

## Limitações

- A latência individual fim a fim não foi validada.
- A observação no lote não comprova a entrega
  individual a todos os destinatários.
- O overhead em bytes não foi medido nestes ensaios.
- A emissão periódica integrada de Heartbeats
  não foi demonstrada por estes resultados.
- A indistinguibilidade não foi demonstrada.
- A eficácia comparativa contra N-1 não foi avaliada.
- As amostras de um mesmo ensaio podem ser dependentes.

## Proveniência

Os resultados corrigidos encontram-se em:

results/metrics/n1-defenses/comparative-run-01/functional-validation.json

Os resultados preliminares permanecem preservados
separadamente e não devem substituir os corrigidos.
