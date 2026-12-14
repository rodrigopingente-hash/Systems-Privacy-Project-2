# Referência experimental HTTP — Docker

## Metodologia

Foram realizados 25 pedidos HTTP ao servidor
experimental através do proxy SOCKS do cliente Tor.

A experiência decorreu exclusivamente na rede
Docker interna testing-tor.

Foi utilizada a seed 42 para gerar os intervalos
de espera entre pedidos.

## Resultados

- Pedidos bem-sucedidos: 25/25.
- Taxa de sucesso observada: 100%.
- Tempo médio: 40.37108 ms.
- Mediana: 47.94 ms.
- Tempo mínimo: 4.86 ms.
- Tempo máximo: 52.377 ms.

## Limitações

A experiência representa uma única execução
num ambiente Docker local e isolado.

A seed fixa permite reproduzir os intervalos
de espera solicitados, mas não garante tempos
de resposta idênticos.

Os tempos HTTP não correspondem aos IPAT
dos pacotes da rede.

A experiência valida a comunicação HTTP,
mas não constitui uma avaliação experimental
da eficácia dos algoritmos de correlação.

A causa das diferenças temporais observadas
não foi determinada.
