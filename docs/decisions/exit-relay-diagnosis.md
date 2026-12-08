# Diagnóstico do Exit Relay

## Observações

Durante a validação da rede Tor experimental foram observados
avisos de seleção de Exit Relay no contentor exit1:

- All routers are down or won't exit.
- Failed to choose an exit server.

Os restantes nós não apresentaram estes avisos na última
janela de observação de dois minutos.

## Validação funcional

Foram realizados dez pedidos HTTP através do cliente Tor.
Todos obtiveram respostas HTTP 200.

Os registos do servidor Nginx confirmaram que os dez pedidos
tiveram como origem o endereço 10.5.1.30, correspondente ao
Exit Relay.

Um pedido adicional também obteve uma resposta HTTP 200.

## Hipótese explicativa

A existência de um único Exit Relay poderá limitar a
seleção de circuitos originados pelo próprio relay.

Esta hipótese não foi demonstrada experimentalmente.

## Limitações

A consulta da configuração efetiva através de dump-config
falhou, pelo que o diagnóstico permanece incompleto.

O número reduzido de pedidos não permite estabelecer
a estabilidade da rede a longo prazo.

A topologia experimental não representa a diversidade
de relays existente na rede Tor pública.

## Decisão técnica

Preservar a topologia experimental atual, sem adicionar
novos relays nem ocultar os avisos observados.

Monitorizar eventuais falhas durante as experiências
posteriores e considerar os avisos na interpretação
dos resultados.
