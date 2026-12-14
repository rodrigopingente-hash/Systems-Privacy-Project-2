# Avaliação da robustez estatística

A experiência compara Pearson, Cross-Correlation
e Spearman em séries numéricas artificiais.

São considerados três comprimentos, cinco níveis
de ruído e três tipos de associação.

Cada configuração é repetida 100 vezes.

Os métodos recebem as mesmas observações em cada
repetição e a sua ordem de execução é aleatorizada.

A variável dependente é normalizada antes da
introdução de ruído gaussiano.

São calculados média, mediana, desvio-padrão,
quantis empíricos e tempo mediano de execução.

## Limitações

As séries possuem comprimentos iguais.

A Cross-Correlation existente considera apenas
o deslocamento zero nestas condições.

Os quantis empíricos não representam intervalos
de confiança para a média.

Os tempos de execução são exploratórios.

A experiência avalia propriedades estatísticas,
não a identificação de utilizadores em rede.

Não demonstra superioridade geral de uma métrica.
