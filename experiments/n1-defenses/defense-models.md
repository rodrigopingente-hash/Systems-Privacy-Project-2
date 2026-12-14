# Modelos defensivos contra N-1

## Dummy Messages

O modelo recebe um conjunto de mensagens
sinteticas e acrescenta mensagens artificiais.

As mensagens originais sao preservadas.

O conjunto resultante e baralhado e o overhead
e calculado relativamente ao numero original
de mensagens.

A seed permite reproduzir as experiencias.

## Heartbeat

O monitor regista mensagens de controlo
pendentes, confirmadas e expiradas.

Utiliza um relogio experimental monotonico.

Uma mensagem e considerada expirada quando
o tempo decorrido atinge o timeout configurado.

Confirmacoes tardias nao anulam o registo
de expiracao.

## Limitacoes

As mensagens artificiais possuem um marcador
explicito para validacao experimental.

O marcador torna-as distinguiveis neste modelo.

Nao foi demonstrada indistinguibilidade perante
um observador nem melhoria efetiva do anonimato.

O monitor de heartbeat nao implementa ainda
comunicacao atraves do proxy e do mix.

Os tempos utilizados sao simulados.

Uma expiracao indica uma anomalia de
disponibilidade, nao uma prova de ataque.

Nao existe ainda avaliacao de eficacia
contra o ataque N-1.

Os componentes originais do Lab 8
permanecem inalterados.
