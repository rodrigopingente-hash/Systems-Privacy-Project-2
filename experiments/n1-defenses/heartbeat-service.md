# Serviço autónomo de Heartbeat

## Objetivo

Complementar o agendador periódico existente
com um ciclo autónomo de monitorização de
disponibilidade e um transporte TCP local.

## Arquitetura

Foram preservados os componentes:

- HeartbeatMonitor.
- HeartbeatObserver.
- PeriodicHeartbeat.

O HeartbeatService acrescenta um ciclo autónomo,
com relógio monotónico e duração limitada.

O transporte é separado do agendamento.

A validação TCP utiliza threads para evitar
bloquear o ciclo principal de monitorização.

## Testes

Foram aprovados 68 testes e 11 subtestes,
incluindo 16 novos casos de teste.

Não foram observadas regressões nos testes
anteriormente implementados.

## Configuração experimental

- Intervalo de emissão: 2 segundos.
- Timeout: 1 segundo.
- Intervalo de monitorização: 50 ms.
- Duração configurada por cenário: 7.8 segundos.
- Quatro heartbeats por cenário.
- Comunicação TCP exclusivamente em localhost.
- Portas efémeras.
- Confirmações aplicacionais explícitas.

## Resultados com relógio real e transporte simulado

| Indicador | Normal | Ausente | Tardio |
|---|---:|---:|---:|
| Heartbeats | 4 | 4 | 4 |
| Confirmações no prazo | 4 | 0 | 0 |
| Alertas | 0 | 4 | 4 |
| Entregas tardias | 0 | 0 | 4 |
| Latência média (ms) | 250.75 | N/A | 1506.11 |
| Deteção média (ms) | N/A | 1003.52 | 1004.16 |

## Resultados com transporte TCP

| Indicador | Normal | Ausente | Tardio |
|---|---:|---:|---:|
| Heartbeats | 4 | 4 | 4 |
| Confirmações no prazo | 4 | 0 | 0 |
| Alertas | 0 | 4 | 4 |
| Entregas tardias | 0 | 0 | 4 |
| Latência média (ms) | 301.08 | N/A | 1506.16 |
| Deteção média (ms) | N/A | 1003.85 | 1004.16 |
| Bytes aplicacionais | 212 | 120 | 212 |

Foram transmitidos 544 bytes aplicacionais
nos três cenários TCP.

Não ficaram heartbeats pendentes no final
das experiências.

Os servidores e transportes foram encerrados.

## Interpretação

O serviço demonstrou emissão periódica autónoma
e monitorização funcional de disponibilidade.

A deteção ocorreu aproximadamente um segundo
após a emissão nos cenários de ausência e atraso.

Os resultados confirmam o funcionamento nas
condições experimentais consideradas.

## Limitações

Foram avaliados apenas quatro heartbeats
por cenário e por modalidade de transporte.

Não foram estabelecidas garantias estatísticas
de desempenho ou disponibilidade.

O custo medido corresponde aos bytes aplicacionais,
excluindo cabeçalhos e estabelecimento de ligações.

A ausência representa uma confirmação não recebida
e não uma interrupção provocada por um ataque.

A comunicação TCP utiliza um serviço independente,
não o percurso completo da Mix Network.

A integração anterior com o mix permanece
uma validação funcional separada.

O serviço possui duração limitada e históricos
sem política de retenção para execução indefinida.

Não foi demonstrada mitigação do ataque N-1.

## Evidências

- results/metrics/n1-defenses/heartbeat-service.json
- results/metrics/n1-defenses/heartbeat-service-tcp.json

## Reprodutibilidade

- n1-defenses/src/heartbeat_service.py
- n1-defenses/tests/test_heartbeat_service.py
- n1-defenses/scripts/validate_heartbeat_service.py
- n1-defenses/scripts/validate_heartbeat_service_tcp.py

As experiências originais devem ser preservadas.
Uma nova execução necessita de caminhos de saída
distintos para evitar substituir as evidências.
