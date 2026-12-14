# Avaliação científica consolidada

## Evidências disponíveis

- Rede Tor experimental em Docker.
- Rede Tor e TGen executada em Shadow.
- Simulação piloto da rede Tor de aproximadamente 1%.
- Extração e caracterização de intervalos entre pacotes.
- Comparação estatística de Pearson, Cross-Correlation
  e Spearman em sequências sintéticas.
- Avaliação de robustez com 4500 pares sintéticos,
  13500 avaliações e 45 configurações experimentais.

## Resultados

Spearman apresenta vantagens em determinadas relações
monotónicas não lineares.

A vantagem depende das condições experimentais,
nomeadamente da intensidade do ruído.

Pearson e Cross-Correlation coincidem na experiência
de robustez devido à utilização de sequências de
igual comprimento e janelas completas.

## Representatividade

As sequências sintéticas permitem controlar relações,
comprimentos e intensidades de ruído.

Não reproduzem necessariamente as propriedades
temporais das comunicações Tor.

As capturas Shadow permitem caracterizar o tráfego
simulado, mas a sua existência não demonstra por si
só a eficácia de um método de correlação.

A execução piloto da rede de aproximadamente 1%
foi concluída. A execução de maior duração foi
interrompida devido a limitações de armazenamento.

## Limitações

- Ausência de avaliação integrada da identificação
  de comunicações correspondentes.
- Ausência de taxas experimentais de identificação.
- Ausência de demonstração de superioridade geral.
- Comparações estatísticas predominantemente descritivas.
- Ausência de demonstração de significância estatística.
- Tempos de execução dependentes do ambiente utilizado.

## Conclusão

Spearman constitui uma alternativa estatística
pertinente para determinadas relações monotónicas.

Os resultados disponíveis não permitem concluir
que seja universalmente superior a Pearson ou
Cross-Correlation em redes Tor.

As limitações devem permanecer explícitas no artigo.
