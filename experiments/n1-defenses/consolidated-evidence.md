# Avaliação comparativa consolidada das defesas

## Enquadramento

Este documento atualiza a avaliação apresentada
em final-assessment.md, preservada como registo
do estado anterior do trabalho experimental.

## Evidências experimentais

A avaliação inclui:

- 500 avaliações sintéticas de Dummy Messages.
- 900 avaliações sintéticas de Heartbeat.
- 38 testes unitários e de regressão das defesas.
- Validações funcionais TCP.
- Integração das mensagens artificiais no mix.
- Integração do HeartbeatObserver no percurso completo.
- 30 experiências TCP do HeartbeatObserver.

## Dummy Messages

A experiência integrada confirmou a entrega de
cinco mensagens originais e duas artificiais.

O lote passou de cinco para sete mensagens,
correspondendo a um overhead de 40% em número
de mensagens.

A preservação das mensagens originais foi de
100% nos cenários avaliados.

As mensagens artificiais continuam distinguíveis
das mensagens originais.

## Heartbeat

O HeartbeatObserver foi integrado no percurso
cliente, proxy, mix e receiver, com threshold 5.

A experiência integrada confirmou a entrega
normal do Heartbeat em aproximadamente 130.08 ms,
sem expiração ou alertas.

A latência observada inclui o preenchimento
do lote e a observação do receiver.

As experiências TCP independentes demonstraram:

| Cenário | Repetições | Alertas |
|---|---:|---:|
| Normal | 10 | 0 |
| Ausente | 10 | 10 |
| Tardio | 10 | 10 |

Com timeout de um segundo, a deteção média
ocorreu após aproximadamente 1005.05 ms
no cenário ausente e 1005.11 ms no tardio.

Não foram observados alertas duplicados.

## Comparação

Os mecanismos apresentam objetivos distintos.

Dummy Messages introduz tráfego adicional,
enquanto Heartbeat permite observar falhas
ou atrasos de entrega.

O overhead de mensagens artificiais foi
quantificado experimentalmente.

O custo contínuo de Heartbeat permanece
por quantificar.

A comparação direta da eficácia de segurança
não é possível com as evidências disponíveis.

## Limitações

- Não existe baseline experimental do ataque N-1.
- Não foi demonstrada mitigação do ataque.
- As mensagens artificiais são distinguíveis.
- A confirmação Heartbeat depende do receiver.
- A integração completa avaliou a entrega normal.
- Ausência e atraso foram avaliados separadamente.
- Não foi demonstrado um aumento efetivo do anonimato.

## Conclusão

Os mecanismos apresentam validade funcional
nos cenários avaliados.

Os resultados permitem caracterizar custos
de mensagens e deteção de indisponibilidade.

Não permitem concluir que uma defesa seja
superior à outra em termos de anonimato.

## Reprodutibilidade

Script:
n1-defenses/scripts/consolidate_defensive_evidence.py

Resultados:
results/metrics/n1-defenses/consolidated-defensive-evidence.json

## Atualização complementar de desempenho

A avaliação complementar de latência incluiu
20 ensaios TCP locais, sem passagem pelo proxy.

O serviço autónomo de heartbeats foi avaliado
separadamente da rede de mistura.

Os resultados complementares encontram-se em:

- results/metrics/n1-defenses/e2e-latency.json
- results/metrics/n1-defenses/heartbeat-service-tcp.json

A quantificação do custo aplicacional não representa
uma medição do overhead total da rede.

As conclusões anteriores sobre as limitações
da eficácia de segurança permanecem válidas.
