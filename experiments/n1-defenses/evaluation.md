# Avaliacao funcional dos modelos defensivos

## Dummy Messages

Foram realizadas 500 experiencias sinteticas,
distribuidas por cinco configuracoes.

A avaliacao verifica a preservacao das mensagens
originais e o overhead introduzido.

## Heartbeat

Foram realizadas 900 avaliacoes, utilizando
tres timeouts e tres cenarios de disponibilidade.

Os mesmos cenarios sao reutilizados para
comparar os diferentes timeouts.

Sao calculadas taxas de detecao de interrupcoes,
taxas de falsos alarmes e tempos de detecao.

## Limitacoes

As interrupcoes e os atrasos sao simulados.

A verificacao do heartbeat ocorre exatamente
no instante do timeout quando este e excedido.

Consequentemente, o tempo de detecao representa
o comportamento definido pelo modelo, nao uma
medicao independente de desempenho em rede.

As mensagens artificiais sao distinguiveis
atraves do marcador experimental.

A preservacao das mensagens originais nao
demonstra uma melhoria do anonimato.

Nao foi avaliado o ataque N-1.

A integracao com o proxy e o mix permanece
pendente, assim como a avaliacao de eficacia
das defesas no sistema completo.
