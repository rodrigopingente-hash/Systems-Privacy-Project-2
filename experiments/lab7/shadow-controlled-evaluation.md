# Avaliação controlada dos algoritmos

## Metodologia

Foram utilizados os primeiros 2000 IPAT da captura
torclient/eth0.pcap da experiência Shadow Tor + TGen.

As transformações artificiais utilizaram a seed 42.

## Resultados

- Sequência idêntica: Pearson e Cross-Correlation iguais a 1.
- Deslocamento artificial: Cross-Correlation igual a 1,
  com recuperação de 20 posições.
- Variação temporal: ambos os coeficientes aproximadamente
  iguais a 0.99999976.
- Permutação: ambos os coeficientes aproximadamente
  iguais a 0.025548.
- Sequência constante: ambos os coeficientes indefinidos.

## Limitações

A perturbação temporal corresponde a ruído gaussiano
com desvio-padrão de 1 ms e truncagem inferior em zero.

A avaliação utiliza uma única sequência de referência
e uma realização das transformações aleatórias.

A Cross-Correlation utiliza apenas janelas completas.
Para sequências de igual comprimento, existe uma
única janela e o resultado equivale ao Pearson.

A permutação constitui um controlo negativo artificial,
não um fluxo independente observado na rede.

Os resultados não demonstram eficácia de identificação
de comunicações Tor nem permitem estimar TPR ou FPR.
