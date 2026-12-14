# Agendamento periódico de heartbeats

## Objetivo

Complementar o mecanismo de monitorização de
disponibilidade com um agendador periódico.

## Metodologia

Foi reutilizado o HeartbeatObserver existente.

A experiência utiliza um relógio simulado,
um intervalo de emissão de 2 segundos,
um timeout de 1 segundo e verificações
a cada 100 milissegundos.

Foram considerados três casos:

- Entrega normal.
- Ausência de entrega.
- Entrega tardia.

## Resultados

Foram emitidos três eventos periódicos,
com dois alertas de disponibilidade.

A entrega normal foi reconhecida sem alerta.
A ausência de entrega originou um alerta.
A entrega tardia foi reconhecida após o alerta.

## Limitações

O agendador necessita de um ciclo externo
que invoque periodicamente o método tick.

A experiência utiliza um relógio simulado
e não constitui uma implementação autónoma
de comunicação periódica em rede.

Os alertas identificam falhas de disponibilidade,
mas não estabelecem a respetiva causa.

Não foi demonstrada mitigação efetiva
do ataque N-1.
