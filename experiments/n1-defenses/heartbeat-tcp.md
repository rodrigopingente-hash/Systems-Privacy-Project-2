# Validacao TCP do Heartbeat

O monitor de heartbeat foi validado utilizando
um servico TCP sintetico em localhost.

Foram considerados tres cenarios:

- Confirmacao normal.
- Ausencia de confirmacao.
- Confirmacao posterior ao timeout.

Foi utilizado um timeout de um segundo.

Os tempos foram medidos com um relogio
monotonico, ao contrario da avaliacao
anterior baseada num relogio simulado.

## Limitacoes

O servico de teste nao corresponde ao mix.

A comunicacao nao atravessa o proxy original.

A ausencia de confirmacao e o atraso
sao introduzidos deliberadamente.

No cenario tardio, a expiracao e verificada
quando a resposta chega, nao por um monitor
periodico independente.

Os tempos registados nao constituem
um benchmark de desempenho.

Nao foi avaliado o ataque N-1 nem
demonstrada a eficacia da defesa.
