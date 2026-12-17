# Mecanismos defensivos

## Objetivo

Avaliar mecanismos experimentais de proteção
em sistemas de comunicação baseados em mistura,
considerando funcionamento, custos e limitações.

## Componentes

- Mensagens artificiais (Dummy Messages).
- Confirmações periódicas (Heartbeats).
- Monitorização de disponibilidade.
- Modelos de avaliação funcional.

## Estado da validação

Foram realizadas avaliações sintéticas,
validações funcionais e experiências TCP locais.

A avaliação não demonstra integralmente
a eficácia de segurança das contramedidas.

## Resultados de desempenho

A avaliação comparativa de latência compreendeu
20 ensaios TCP locais, dez por condição.

| Indicador | Sem dummy | Com dummy |
|---|---:|---:|
| Mensagens legítimas | 50 | 50 |
| Mensagens artificiais | 0 | 20 |
| Latência média de receção | 11,04 ms | 11,81 ms |
| Bytes aplicacionais médios por lote | 627,5 | 953,5 |

O overhead em mensagens foi de 40%.

O aumento médio de bytes aplicacionais por lote
foi de aproximadamente 51,95%.

O aumento da latência média de receção
foi de aproximadamente 7%.

A avaliação foi realizada sem o proxy e os
resultados são predominantemente descritivos.

## Validação dos heartbeats

O serviço autónomo foi avaliado em condições
normais, de ausência e de atraso.

| Condição | Alertas | Tempo médio de deteção |
|---|---:|---:|
| Normal | 0 | Não aplicável |
| Ausência | 4 | 1003,85 ms |
| Atraso | 4 | 1004,16 ms |

Foram consideradas quatro emissões por condição.

A deteção de indisponibilidade não constitui,
isoladamente, prova de atividade maliciosa.

## Organização

| Diretório | Conteúdo |
|---|---|
| src/ | Modelos e componentes defensivos |
| tests/ | Testes unitários |
| scripts/ | Avaliações experimentais |
| logs/ | Registos experimentais locais |

## Documentação experimental

- [Evidência consolidada](../experiments/n1-defenses/consolidated-evidence.md)
- [Avaliação de latência](../experiments/n1-defenses/e2e-latency.md)
- [Serviço de heartbeat](../experiments/n1-defenses/heartbeat-service.md)
- [Avaliação comparativa](../experiments/n1-defenses/comparative-assessment.md)
- [Ambiente experimental](../docs/environment/n1-defenses-environment.txt)

## Evidências

- [Resultados de latência](../results/metrics/n1-defenses/e2e-latency.json)
- [Resultados do heartbeat autónomo](../results/metrics/n1-defenses/heartbeat-service-tcp.json)
- [Resumo da avaliação comparativa](../results/metrics/n1-defenses/comparative-run-01/defensive-evaluation-summary.json)

## Limitações

As mensagens artificiais permanecem distinguíveis.

A integração periódica completa do heartbeat
no sistema de mistura permanece parcialmente
demonstrada.

A avaliação local não estabelece a eficácia
comparativa das defesas perante adversários.

Os resultados destinam-se exclusivamente
à avaliação académica em ambientes controlados.

## Princípios experimentais

A avaliação foi organizada de modo a preservar
os componentes originais do Lab 8 e a separar
os mecanismos defensivos da implementação
de referência.

Os resultados devem ser interpretados segundo
os pressupostos dos ambientes isolados e dos
dados sintéticos utilizados.

A deteção de anomalias não constitui prova
da ocorrência de um ataque.
