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
