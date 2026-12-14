# Avaliação distribucional das estratégias de padding

## Metodologia

Foram utilizadas quatro capturas PCAP sintéticas:
uma original e três modificadas pelas estratégias
Random, Constant e Adaptive.

A avaliação utilizou a distância de Wasserstein,
a estatística Kolmogorov-Smirnov e indicadores
descritivos das distribuições de IPAT.

## Resultados

| Estratégia | Overhead (%) | Wasserstein (ms) | KS | IPAT máximo (ms) |
|---|---:|---:|---:|---:|
| Original | 0.00 | 0.00 | 0.0000 | 2652.77 |
| Random | 67.33 | 161.41 | 0.2996 | 1502.17 |
| Constant | 46.67 | 219.03 | 0.3003 | 483.23 |
| Adaptive | 30.00 | 224.14 | 0.2179 | 442.13 |

Adaptive apresentou a maior distância de Wasserstein
e a maior redução do intervalo máximo.

Constant apresentou a maior estatística KS e o
menor coeficiente de variação.

As métricas produzem ordenações diferentes porque
caracterizam propriedades distintas das distribuições.

## Limitações

Foi utilizado um único perfil sintético de referência.

As estratégias apresentam diferentes overheads,
não constituindo uma comparação a custo equivalente.

As distribuições derivam da mesma captura original.

A estatística KS foi utilizada exclusivamente
como indicador descritivo.

Não foi demonstrada significância estatística.

A leitura Scapy apresentou avisos relativos ao
tipo de ligação Ethernet, recorrendo a pacotes Raw.

Os números de pacotes e os hashes correspondem
aos valores da validação anterior.

A avaliação distribucional não considera diretamente
a ordem temporal completa dos acontecimentos.

Não foi medida a taxa de sucesso de ataques.

## Conclusão

Os resultados complementam a avaliação funcional
e a caracterização do overhead das estratégias.

Não demonstram uma melhoria efetiva do anonimato
nem permitem estabelecer a superioridade de uma
estratégia contra ataques de correlação.
