# Validação integral das capturas Shadow

## Proveniência

Experiência: 03-tor-tgen-network.
Execução: run-01.

Foram utilizados os manifestos SHA-256 originais
da experiência como referência de integridade.

## Resultados

| Indicador | Resultado |
|---|---:|
| Capturas verificadas | 20 |
| Hashes correspondentes | 20 |
| Capturas não vazias | 11 |
| Registos de pacotes | 147578 |
| Pacotes truncados | 0 |
| Inversões temporais | 0 |

## Evidência

results/metrics/lab7/shadow-capture-integrity.json

## Limitações

A validação demonstra integridade dos ficheiros,
consistência estrutural e ordenação temporal.

Não demonstra ausência de perdas durante a captura,
independência estatística das observações ou
correspondência entre comunicações.

A contagem representa registos de pacotes observados
nas interfaces, não pacotes únicos da rede.

A utilização destas capturas para avaliações de
identificação exige correspondências experimentais
previamente estabelecidas.
