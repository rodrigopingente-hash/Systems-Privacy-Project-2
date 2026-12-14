# Validação integrada do percurso normal do Lab 8

## Objetivo

Validar a comunicação conjunta entre o cliente,
o proxy original, o servidor HTTP de controlo,
o Threshold Mix e o receiver original.

## Configuração

- Ambiente isolado em localhost.
- Threshold de cinco mensagens.
- Proxy configurado em modo fail-closed.
- Servidor HTTP de controlo ativo.
- Cinco mensagens exclusivamente sintéticas.

## Resultados

Foram aceites cinco mensagens pelo cliente.

O receiver apresentou um lote de cinco mensagens,
todas destinadas ao destinatário sintético.

A ordem de envio foi 1, 2, 3, 4, 5.

A ordem de receção foi 2, 1, 3, 4, 5.

Todas as mensagens esperadas foram observadas.

Todos os processos foram encerrados antes
da preservação das evidências.

## Limitações

Foi realizada uma única execução integrada.

A sincronização inicial do receiver utiliza
uma espera fixa de 500 milissegundos.

A validação automática verifica a presença dos
corpos esperados, não a ausência de duplicados.

O servidor HTTP funciona como controlo neutro.

Não foi avaliada a execução do ataque N-1.

Não foi demonstrada mitigação do ataque.

## Conclusão

A comunicação normal entre os cinco componentes
foi validada funcionalmente em ambiente local.

Esta experiência constitui uma referência
funcional para a avaliação das defesas.
