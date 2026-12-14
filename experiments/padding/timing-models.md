# Modelos temporais de padding

## Random Padding

Modelo de Poisson homogeneo numa janela finita.

O numero de eventos segue uma distribuicao
de Poisson com media igual a taxa multiplicada
pela duracao da observacao.

Condicionalmente ao numero de eventos, os seus
instantes sao amostrados uniformemente na janela
e posteriormente ordenados.

## Constant-Rate Padding

A janela de observacao e dividida em intervalos
de duracao inversamente proporcional a taxa.

Cada intervalo vazio recebe um evento artificial
no seu ponto medio.

Os eventos originais permanecem inalterados.

## Decisoes metodologicas

- Simulacao exclusivamente numerica e offline.
- Seed configuravel para Random Padding.
- Taxa zero como referencia sem padding.
- Limite de 100000 eventos por simulacao.
- Preservacao dos eventos originais.
- Tratamento explicito de intervalos parciais.

## Limitacoes

O modelo de taxa constante preenche intervalos
vazios, mas nao limita o numero de eventos
originais presentes num intervalo.

Nao constitui uma implementacao completa
de um escalonador de transmissao.

Os modelos ainda nao foram integrados
com a infraestrutura de escrita de PCAPs.

Nao foram avaliadas comunicacoes reais
nem demonstrada eficacia contra correlacao.
