# Validação da comparação funcional

## Configuração

Foram analisadas dez experiências com servidor
de controlo neutro e threshold igual a cinco.

- Baseline: run-03 a run-07.
- Dummy Messages: run-08 a run-12.

Os ensaios run-01 e run-02 são preliminares
e não integram esta comparação.

## Resultados confirmados

| Indicador | Baseline | Dummy |
|---|---:|---:|
| Ensaios | 5 | 5 |
| Mensagens aceites | 25 | 25 |
| Mensagens nos lotes | 25 | 35 |
| Mensagens adicionais | 0 | 10 |
| Overhead de mensagens | 0% | 40% |
| Duração média do ensaio (ms) | 1791.6988 | 1754.5468 |
| Latência end-to-end | N/A | N/A |
| Taxa de sucesso do ataque | N/A | N/A |

## Interpretação

Todos os ensaios apresentaram cinco confirmações
de aceitação.

Os lotes observados apresentaram cinco mensagens
na baseline e sete na configuração Dummy.

O overhead observado corresponde a duas mensagens
adicionais por lote de cinco mensagens de referência.

## Limitações

A aceitação não demonstra isoladamente a entrega
individual de todas as mensagens legítimas.

A contagem de identificadores únicos não equivale
necessariamente à contagem de mensagens adicionais.

A duração do ensaio não representa a latência
end-to-end individual.

O overhead de mensagens não representa diretamente
o overhead de bytes ou de largura de banda.

Não foi executado um ataque nestes dez ensaios.

Não foi demonstrada eficácia comparativa de segurança.

Os resultados derivados CSV e JSON necessitam
de sincronização semântica.

## Evidências

- n1-defenses/logs/run-03 a run-12
- results/metrics/n1-defenses/experimental-runs.csv
- results/metrics/n1-defenses/experimental-runs.json
- results/metrics/n1-defenses/defensive-evaluation-summary.json
