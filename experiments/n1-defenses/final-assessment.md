# Avaliação científica consolidada das defesas N-1

## Metodologia

Foram realizadas 1400 avaliações sintéticas:
500 relativas a Dummy Messages e 900 relativas
ao mecanismo Heartbeat.

Foram também validados dois cenários TCP de
Dummy Messages e três cenários TCP de Heartbeat.

## Dummy Messages

A preservação das mensagens originais foi de 100%
nos cenários avaliados.

| Mensagens artificiais | Overhead (%) |
|---:|---:|
| 0 | 0 |
| 1 | 20 |
| 2 | 40 |
| 3 | 60 |
| 5 | 100 |

A integração TCP confirmou a entrega das cinco
mensagens originais com zero e duas mensagens
artificiais adicionais.

As mensagens artificiais são distinguíveis na
implementação atual.

O aumento do tamanho do lote não demonstra,
por si só, uma melhoria do anonimato.

## Heartbeat

| Timeout (s) | Deteção (%) | Falsos alarmes (%) |
|---:|---:|---:|
| 1 | 100 | 48.5 |
| 2 | 100 | 37.0 |
| 5 | 100 | 10.0 |

A redução dos falsos alarmes entre os timeouts
de um e cinco segundos foi de 38.5 pontos
percentuais, correspondente a 79.38% de redução
relativa.

O atraso de deteção modelado aumentou cinco vezes.

A taxa de deteção de 100% resulta das condições
do modelo sintético.

## Validação TCP

Com timeout de um segundo:

- Resposta normal: aceite após aproximadamente 4.50 ms.
- Resposta ausente: expiração após aproximadamente 1.0003 s.
- Resposta atrasada: expiração confirmada após 1.5009 s.

A resposta atrasada foi avaliada quando chegou,
não através de monitorização periódica autónoma.

## Limitações

O Heartbeat foi validado num serviço TCP sintético,
sem integração completa com o proxy e o Mix.

Os cenários sintéticos não demonstram eficácia
contra uma execução integrada do ataque N-1.

Não existe uma baseline experimental do sucesso
do ataque que permita quantificar a mitigação.

## Conclusão

Os mecanismos apresentam validade funcional
nos cenários avaliados.

Os resultados permitem caracterizar overhead,
preservação de mensagens, deteção de interrupções
e falsos alarmes.

A melhoria efetiva do anonimato e a mitigação
do ataque N-1 permanecem por demonstrar.

## Complemento experimental final

Esta secção complementa a avaliação anterior
com as experiências realizadas posteriormente.

### Latência fim a fim

Foram realizados 20 ensaios TCP em localhost,
dez por condição, com threshold de cinco.

| Indicador | Baseline | Dummy |
|---|---:|---:|
| Ensaios | 10 | 10 |
| Mensagens legítimas recebidas | 50 | 50 |
| Mensagens artificiais | 0 | 20 |
| Latência média de aceitação (ms) | 3.5695 | 3.8685 |
| Latência média de receção (ms) | 11.0386 | 11.8111 |
| P95 de receção (ms) | 19.4119 | 21.4983 |
| Bytes aplicacionais por lote | 627.5 | 953.5 |

O overhead de mensagens foi de 40%.

O overhead aplicacional em bytes foi de 51.95%.

O aumento observado da latência média foi de 7%,
sem demonstração de significância estatística.

A avaliação excluiu o proxy.

### Heartbeat autónomo

A validação periódica através de TCP registou
12 emissões, oito entregas, oito alertas
e quatro entregas tardias.

As entregas tardias correspondem a mensagens
que já tinham originado alertas.

A integração pontual através do mix foi validada.

Contudo, a integração periódica completa
através do mix permanece parcialmente demonstrada.

Os cinco ensaios comparativos classificados
como Heartbeat apresentaram logs específicos
vazios, não comprovando a emissão periódica.

### Comparação de segurança

Existe uma execução experimental isolada
do ataque N-1 sem defesa.

Esta execução não constitui uma baseline
estatística comparável às condições defensivas.

A indistinguibilidade das mensagens artificiais
e a eficácia comparativa contra N-1 continuam
por demonstrar.

### Evidências complementares

- results/metrics/n1-defenses/e2e-latency.json
- results/metrics/n1-defenses/heartbeat-service-tcp.json
- results/metrics/n1-defenses/integrated-observer.json
- results/metrics/n1-defenses/comparative-run-01/
- experiments/n1-defenses/e2e-latency.md
- experiments/n1-defenses/comparative-assessment.md
- experiments/n1-defenses/structural-assessment.md
