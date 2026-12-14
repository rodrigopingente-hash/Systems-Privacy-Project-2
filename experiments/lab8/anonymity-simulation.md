# Avaliação estatística do modelo de anonimato

## Objetivo

Avaliar a concordância numérica entre o modelo
analítico de anonimato e uma simulação de Bernoulli.

## Metodologia

- Thresholds: 3, 5, 10 e 20.
- Cenários: 38.
- Ensaios por cenário: 1000.
- Total de ensaios: 38000.
- Seed: 42.
- Intervalos de confiança: Wilson a 95%.

## Resultados

- Erro médio absoluto: 0,007414475667.
- Erro médio: 0,741448 pontos percentuais.
- Erro máximo: 2,3 pontos percentuais.
- Intervalos contendo o valor teórico: 36/38.
- Proporção observada: 94,74%.
- Testes estatísticos: 5/5.
- Testes acumulados do Lab 8: 32/32.

## Interpretação

Os resultados apresentam concordância numérica
com as probabilidades utilizadas na simulação.

A existência de dois intervalos que não contêm
o valor teórico não constitui, isoladamente,
uma falha do modelo estatístico.

## Limitações

As probabilidades utilizadas na simulação são
obtidas diretamente do modelo analítico.

Consequentemente, esta avaliação não constitui
uma validação independente das suas hipóteses.

Os ensaios não representam experiências de rede
nem medições da eficácia do ataque N-1.

A proporção de intervalos observada não permite
estabelecer formalmente a cobertura do método
de Wilson.

## Reprodutibilidade

O script simulate_anonymity.py utiliza apenas
a biblioteca padrão do Python e o modelo
analítico desenvolvido anteriormente.

Os resultados encontram-se em CSV e JSON
na pasta results/metrics/lab8.
