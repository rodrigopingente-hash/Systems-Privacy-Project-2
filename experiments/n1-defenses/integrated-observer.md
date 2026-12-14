# Validação integrada do HeartbeatObserver

## Objetivo

Validar o observador Heartbeat no percurso completo
de comunicação do sistema mix, utilizando mensagens
sintéticas e um servidor HTTP de controlo neutro.

## Configuração experimental

- Comunicação exclusivamente em localhost.
- Threshold do mix: 5 mensagens.
- Uma mensagem Heartbeat.
- Quatro mensagens funcionais adicionais.
- Timeout: 5 segundos.
- Intervalo de monitorização: 50 ms.
- Proxy em modo fail-closed.
- Servidor HTTP em modo neutro.

O registo do receiver foi confirmado através
do log do mix antes do envio das mensagens.

## Resultados

| Indicador | Resultado |
|---|---:|
| Mensagens submetidas | 5 |
| Mensagens recebidas | 5 |
| Heartbeats confirmados | 1 |
| Heartbeats expirados | 0 |
| Alertas | 0 |
| Latência observada (ms) | 130.08 |
| Pedidos HTTP /message bem-sucedidos | 5 |
| Notificações HTTP /batch bem-sucedidas | 1 |

Todos os processos experimentais foram terminados.

## Interpretação

Os resultados demonstram a integração funcional
do observador com o percurso de comunicação
cliente, proxy, mix e receiver.

O observador confirmou a entrega dentro do prazo
configurado sem gerar alertas de indisponibilidade.

## Limitações

Foi realizada apenas uma execução integrada.

A confirmação é obtida através da observação
do receiver e não de um protocolo autónomo
de confirmação ponta a ponta.

A latência inclui o preenchimento do batch
e a observação do processo receiver.

Os cenários de ausência e atraso foram avaliados
separadamente em TCP localhost.

Não foi demonstrada a eficácia contra o ataque N-1.

O servidor HTTP permaneceu em modo neutro.

## Reprodutibilidade

Script:
n1-defenses/scripts/validate_integrated_observer.py

Resultados:
results/metrics/n1-defenses/integrated-observer.json

Evidências:
results/validation/n1-defenses/integrated-observer/
