# Avaliação da latência fim a fim

## Metodologia

Foram realizados 20 ensaios TCP em localhost,
dez por condição, com threshold de cinco mensagens.

A ordem das condições foi alternada.

A latência foi medida entre o envio individual
e a leitura aplicacional do lote pelo recetor,
utilizando um relógio monotónico.

## Resultados

| Indicador | Baseline | Dummy |
|---|---:|---:|
| Ensaios | 10 | 10 |
| Mensagens legítimas recebidas | 50 | 50 |
| Mensagens artificiais | 0 | 20 |
| Aceitação média (ms) | 3.5695 | 3.8685 |
| Receção média (ms) | 11.0386 | 11.8111 |
| P95 de receção (ms) | 19.4119 | 21.4983 |
| Bytes aplicacionais por lote | 627.5 | 953.5 |

## Interpretação

O overhead observado foi de 40% em mensagens
e aproximadamente 51.95% em bytes aplicacionais.

A latência média de receção aumentou cerca de 7%.

Todas as mensagens legítimas foram recebidas.

## Limitações

A experiência não inclui o proxy.

A leitura do lote ocorre após as confirmações
de aceitação dos remetentes.

As amostras pertencentes ao mesmo lote
não são necessariamente independentes.

Os resultados são descritivos, sem demonstração
de significância estatística.

Não foi avaliada a eficácia de segurança
nem a indistinguibilidade das mensagens.
