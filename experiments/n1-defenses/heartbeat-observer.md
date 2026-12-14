# Observador de entregas Heartbeat

## Objetivo

Complementar o HeartbeatMonitor com mecanismos
de observacao de entregas tardias, registo de
alertas e deteção de eventos duplicados.

## Comportamentos suportados

- Entrega normal dentro do prazo.
- Expiração de mensagens pendentes.
- Registo de alertas de indisponibilidade.
- Observação de entregas posteriores à expiração.
- Identificação de entregas duplicadas.
- Identificação de mensagens desconhecidas.
- Monitorização de múltiplas mensagens pendentes.

Uma entrega exatamente no instante do timeout
é considerada tardia, preservando a semântica
do modelo HeartbeatMonitor original.

O histórico de expirações é preservado mesmo
quando ocorre uma entrega tardia.

## Validação

Foram implementados nove testes determinísticos
para verificar os comportamentos do observador.

Os testes utilizam um relógio experimental
controlado.

## Limitações

O observador identifica eventos de indisponibilidade,
mas não determina a respetiva causa.

Um atraso legítimo pode originar um alerta.

A integração do observador no percurso completo
de comunicação ainda necessita de validação.

Os resultados não demonstram eficácia contra
o ataque N-1.

O histórico permanece em memória e não possui
uma política de retenção limitada.

## Reprodutibilidade

Implementação:
n1-defenses/src/heartbeat_observer.py

Testes:
n1-defenses/tests/test_heartbeat_observer.py
