# Integração funcional de Dummy Messages

## Objetivo

Validar o funcionamento do Mix defensivo na
arquitetura integrada do Lab 8, preservando
o proxy e os componentes originais.

## Configuração

- Ambiente isolado em localhost.
- Threshold de cinco mensagens.
- Duas mensagens artificiais geradas pelo Mix.
- Proxy em modo fail-closed.
- Servidor HTTP de controlo ativo.

## Resultados

| Indicador | Baseline | Dummy Messages |
|---|---:|---:|
| Mensagens originais | 5 | 5 |
| Mensagens originais recebidas | 5 | 5 |
| Mensagens artificiais | 0 | 2 |
| Tamanho do lote | 5 | 7 |
| Overhead de mensagens (%) | 0 | 40 |
| Consultas HTTP de mensagens | 5 | 5 |
| Notificações HTTP de lote | 1 | 1 |

A ordem de receção das mensagens originais
na execução defensiva foi 5, 4, 1, 3, 2.

As duas mensagens artificiais foram observadas
no lote entregue ao receiver.

O proxy recebeu o lote de sete mensagens
e notificou o servidor HTTP.

Todos os processos foram encerrados antes
da preservação das evidências.

## Incidente experimental

A primeira tentativa falhou devido à utilização
do argumento --host, não suportado pelo Mix
defensivo.

A implementação já restringia internamente
o endereço a 127.0.0.1.

Foi corrigido exclusivamente o argumento
de execução no teste de integração.

A tentativa falhada foi preservada juntamente
com o script original e os respetivos hashes.

## Limitações

Foi realizada uma única execução bem-sucedida.

As mensagens artificiais são distinguíveis
através dos seus campos.

O overhead de 40% refere-se ao número de
mensagens, não ao volume total de bytes.

Não foi medida a latência comparativa.

O servidor HTTP funciona como controlo neutro.

Não foi executado o ataque N-1.

Não foi demonstrada uma melhoria do anonimato
nem a eficácia da mitigação do ataque.

## Conclusão

A integração funcional das mensagens artificiais
foi validada, preservando a entrega das mensagens
originais nas condições experimentais avaliadas.
