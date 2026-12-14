# Integração funcional do Heartbeat

## Objetivo

Validar a monitorização da entrega de uma mensagem
de verificação através da arquitetura do Lab 8.

## Configuração

- Ambiente isolado em localhost.
- Mensagem de verificação sintética.
- Proxy original em modo fail-closed.
- Servidor HTTP de controlo neutro.
- Threshold unitário.
- Timeout de 2 segundos.
- Intervalo de verificação de 50 milissegundos.
- Relógio monotónico.

## Resultados

| Indicador | Resultado |
|---|---:|
| Heartbeats registados | 1 |
| Heartbeats confirmados | 1 |
| Heartbeats expirados | 0 |
| Heartbeats pendentes | 0 |
| Tempo observado (ms) | 90.695825 |
| Timeout (ms) | 2000 |
| Consultas HTTP de mensagens | 1 |
| Notificações HTTP de lote | 1 |

A mensagem de verificação foi encaminhada pelo
proxy e entregue ao receiver através do Mix.

O servidor HTTP respondeu com sucesso às duas
operações observadas.

O monitor confirmou a mensagem antes do timeout.

Todos os processos foram encerrados antes
da preservação das evidências.

## Limitações

Foi realizada uma única execução integrada.

O threshold unitário foi escolhido para isolar
o funcionamento do mecanismo de monitorização.

Esta configuração não representa as propriedades
de anonimato de um Mix com threshold superior.

A confirmação é observada localmente através
do receiver, sem um percurso de retorno independente.

O tempo observado inclui processamento,
comunicação e verificação local do receiver.

A monitorização periódica começa após
o retorno da função de envio.

A sincronização inicial utiliza uma espera fixa.

Os cenários de atraso e ausência de confirmação
foram avaliados separadamente no teste TCP
sintético, mas não nesta arquitetura integrada.

Não foi executado o ataque N-1.

Não foi demonstrada a eficácia da mitigação.

## Conclusão

Foi validada a integração funcional parcial
do Heartbeat no percurso normal das mensagens.

Os resultados complementam as experiências
anteriores de monitorização e timeout,
sem demonstrar eficácia contra um adversário.
