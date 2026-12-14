# Sensibilidade dos IPAT à resolução temporal

## Metodologia

Foram analisadas as 11 capturas não vazias
da primeira execução da rede Tor simples
em Shadow.

Os intervalos entre pacotes foram quantizados
para resoluções de 1, 10, 100 e 1000 microssegundos.

As capturas originais permaneceram inalteradas.

## Resultados

Foram analisados 147567 IPAT, dos quais
131991 apresentam valor igual a zero.

A percentagem global ponderada de intervalos
iguais a zero é aproximadamente 89.44%.

Nas 44 combinações de captura e resolução,
não foram observadas alterações no número
de valores distintos nem na percentagem
de intervalos iguais a zero dentro de cada captura.

Nenhuma sequência completa se tornou constante
nas resoluções avaliadas.

## Interpretação

A elevada frequência de intervalos iguais
a zero encontra-se presente nos dados originais.

A quantização adicional não alterou os
indicadores descritivos considerados.

A existência de valores repetidos constitui
uma potencial limitação para a diferenciação
estatística dos padrões temporais.

## Limitações

A quantização dos IPAT não equivale à
simulação de diferentes relógios de captura.

Os resultados não estabelecem a resolução
interna do relógio do Shadow.

A invariância dos indicadores descritivos
não demonstra invariância dos coeficientes
de correlação.

O aviso do Scapy relativo ao tipo de ligação
não impediu a extração dos timestamps.

Não foi avaliada a identificação de fluxos,
nem estabelecida a correspondência verdadeira
entre comunicações independentes.

## Conclusão

Os resultados complementam a caracterização
temporal das capturas experimentais.

Não constituem uma demonstração de eficácia
das métricas de correlação.
