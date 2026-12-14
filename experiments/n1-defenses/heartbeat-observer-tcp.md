# Validação experimental do HeartbeatObserver em TCP

## Metodologia

Foram realizadas 30 experiências em TCP localhost,
distribuídas por três cenários, com dez repetições
por cenário.

O timeout foi configurado para um segundo e o
intervalo de monitorização para 50 milissegundos.

Os atrasos foram introduzidos pelo serviço de teste.

Foi utilizado um relógio monotónico para medir
os tempos de entrega e deteção.

## Resultados

| Cenário | Testes aprovados | Alertas | Entrega média (ms) | Deteção média (ms) |
|---|---:|---:|---:|---:|
| Normal | 10/10 | 0 | 200.58 | N/A |
| Ausente | 10/10 | 10 | N/A | 1005.05 |
| Tardia | 10/10 | 10 | 1500.74 | 1005.11 |

Não foram observados alertas duplicados.

O atraso médio adicional de deteção foi de
aproximadamente 5.05 ms no cenário ausente
e 5.11 ms no cenário tardio.

O atraso máximo adicional observado foi
inferior a 7 ms.

## Interpretação

O observador identificou corretamente os eventos
de disponibilidade previstos nos cenários de teste.

As entregas tardias foram registadas sem eliminar
o histórico das expirações.

Os alertas representam violações do prazo de entrega
e não constituem evidência suficiente de um ataque.

## Limitações

- Comunicações exclusivamente em localhost.
- Mensagens sintéticas.
- Atrasos controlados experimentalmente.
- Apenas dez repetições por cenário.
- Ausência de carga concorrente representativa.
- Ausência de avaliação do percurso completo do mix.
- Ausência de demonstração de eficácia contra N-1.
- Resultados temporais dependentes do ambiente WSL.

## Reprodutibilidade

Script:
n1-defenses/scripts/validate_heartbeat_observer_tcp.py

Resultados:
results/metrics/n1-defenses/heartbeat-observer-tcp.json

Resumo:
results/metrics/n1-defenses/heartbeat-observer-tcp-summary.json
