# Aplicabilidade das metricas de correlacao

## Pearson

A implementacao exige sequencias de igual comprimento,
valores finitos e variancia nao nula.

Mede a intensidade e o sentido da associacao linear.

## Cross-Correlation

A implementacao utiliza janelas completas da sequencia
mais longa e calcula o coeficiente de Pearson.

O deslocamento representa indices, nao segundos.

Para sequencias de igual comprimento, apenas existe
uma janela completa e o resultado coincide com Pearson.

## Spearman

A implementacao exige sequencias de igual comprimento
e mede a associacao monotonica atraves de postos.

Nao resolve diretamente diferencas de comprimento
nem desalinhamentos entre observacoes.

## Implicacoes experimentais

As experiencias sinteticas de robustez utilizam
sequencias de igual comprimento.

A igualdade entre Pearson e Cross-Correlation resulta
da metodologia implementada.

Spearman apresenta vantagens em determinadas relacoes
monotonicas nao lineares, mas essas vantagens dependem
das condicoes de ruido.

Nao foi demonstrada superioridade universal.

Os coeficientes obtidos nao representam diretamente
probabilidades de identificacao ou medidas de anonimato.

A avaliacao integrada em rede permanece uma limitacao.
