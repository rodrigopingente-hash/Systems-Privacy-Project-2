# Robustez das métricas sobre uma captura experimental

## Metodologia

Foi utilizada a captura torclient/eth0.pcap da
primeira execução da experiência 03-tor-tgen-network.

Foram extraídos 10647 IPATs.

Foram avaliados segmentos de 256, 512 e 1024 IPATs
em quatro cenários controlados: identidade, ruído,
permutação e diferença de comprimento.

Foram efetuadas 36 avaliações de métricas, das quais
30 produziram coeficientes definidos.

## Resultados perante ruído

| IPATs | Pearson | Cross-Correlation | Spearman |
|---:|---:|---:|---:|
| 256 | 0.997092 | 0.997092 | 0.667423 |
| 512 | 0.996710 | 0.996710 | 0.771643 |
| 1024 | 0.997192 | 0.997192 | 0.584104 |

Spearman apresentou coeficientes inferiores aos de
Pearson nos três cenários com ruído.

A elevada frequência de IPATs iguais a zero constitui
uma possível explicação para este comportamento,
devido à sensibilidade da ordenação a perturbações.

Esta hipótese não foi validada isoladamente.

## Comprimentos diferentes

Cross-Correlation recuperou o deslocamento artificial
de 20 posições nos três comprimentos avaliados.

Pearson e Spearman produziram resultados indefinidos
devido à exigência de comprimentos iguais.

## Limitações

As sequências foram derivadas da mesma captura.

Os segmentos sobrepõem-se e não constituem
observações independentes.

O cenário com comprimentos diferentes preserva
integralmente a sequência original, acrescentando
valores antes e depois da mesma.

Não foram avaliadas perdas distribuídas de pacotes.

A biblioteca Scapy apresentou um aviso relativo
ao tipo de ligação 101, utilizando pacotes Raw.

A extração temporal já tinha sido validada
separadamente através de leitura binária.

Não foi demonstrada superioridade generalizada
de nenhuma das métricas.

Não foi avaliada a identificação de comunicações
independentes.

## Conclusão

Os resultados complementam a avaliação sintética
anterior e demonstram que a vantagem de Spearman
depende das características das sequências e
das perturbações consideradas.
