# Validacao TCP do mix defensivo

Foram executados dois cenarios em localhost,
com zero e duas mensagens artificiais.

Cada cenario enviou cinco mensagens legitimas.

A validacao confirma a entrega TCP,
a preservacao do conteudo original
e a quantidade de mensagens artificiais.

## Limitacoes

A comunicacao foi realizada diretamente
com o mix, sem passagem pelo proxy.

Foi utilizada uma espera fixa para permitir
o registo do recetor.

A selecao de uma porta temporaria apresenta
uma pequena possibilidade de conflito.

As mensagens artificiais sao distinguiveis.

Nao foi avaliada a eficacia contra N-1.

O Heartbeat permanece por integrar na rede.
