# Avaliação comparativa de séries sintéticas

## Objetivo

Comparar as propriedades matemáticas de Pearson,
Cross-Correlation e Spearman utilizando séries
numéricas artificiais.

## Configuração

- Seed: 42.
- Comprimento: 256 observações.
- Seis cenários experimentais.
- Cem repetições por cenário.
- Três métodos por experiência.
- Total: 1800 avaliações.

Os três métodos recebem exatamente os mesmos
pares de séries em cada repetição.

## Métricas

- Média do coeficiente.
- Desvio-padrão amostral.
- Mediana do tempo de execução.
- Número de resultados definidos e indefinidos.

Os resultados indefinidos não são substituídos
artificialmente por zero.

As barras de erro representam desvios-padrão,
não intervalos de confiança.

## Limitações

As séries possuem comprimentos iguais.
Consequentemente, a implementação atual de
Cross-Correlation considera apenas lag zero.

A comparação não avalia a capacidade de
compensar desalinhamentos temporais.

O cenário não linear foi escolhido para
demonstrar propriedades conhecidas de Spearman,
não para provar superioridade universal.

Os tempos de execução são exploratórios.
A ordem dos métodos é fixa e não existe
um protocolo independente de benchmarking.

Os resultados não constituem medições
de identificação de comunicações reais.

## Evidências

Os resultados completos encontram-se em CSV
e JSON na pasta results/metrics/improved-correlation.

As figuras encontram-se em PNG e PDF na pasta
results/figures/improved-correlation.
