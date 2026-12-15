# Padding — Consolidação das evidências científicas

## Âmbito

A avaliação integra três conjuntos de evidências:

- Experiências sintéticas de estabilidade.
- Validação funcional de ficheiros PCAP sintéticos.
- Avaliação offline de propriedades temporais Shadow.

## Estabilidade experimental

Foram realizadas 2700 avaliações, utilizando
300 baselines e 27 grupos experimentais.

Foram aprovadas 567 verificações numéricas.

## Validação de PCAP sintéticos

| Estratégia | Pacotes adicionais | Overhead de bytes |
|---|---:|---:|
| Random | 101 | 67.33% |
| Constant Rate | 70 | 46.67% |
| Adaptive | 45 | 30.00% |

Os 150 pacotes originais foram preservados
nas três estratégias.

A ordem cronológica foi validada e a captura
original permaneceu inalterada.

## Avaliação sobre Shadow

A captura original contém 10648 pacotes,
12109970 bytes capturados e uma duração
de 898.57 segundos.

| Estratégia | Eventos adicionais | Overhead estimado de bytes |
|---|---:|---:|
| Random | 2740 | 3.53% |
| Constant Rate | 2289 | 2.95% |
| Adaptive | 1524 | 1.96% |

O overhead de bytes foi estimado considerando
156 bytes por evento adicional.

Não foram transmitidos pacotes adicionais
nem produzidos PCAP Tor modificados nesta avaliação.

## Limitações científicas

Os conjuntos experimentais utilizam condições
distintas e não são diretamente equivalentes.

O modelo adaptativo utiliza informação offline.

As alterações temporais não demonstram, por si,
proteção contra identificação de fluxos.

Não foi estabelecida superioridade estatística
global de nenhuma estratégia.

Não foi demonstrada uma melhoria do anonimato.

## Evidências de referência

- results/metrics/padding/shadow-padding.json
- results/metrics/padding/stability/scientific-summary.json
- results/metrics/padding/pcap-strategies.json
- experiments/padding/final-assessment.md
- experiments/padding/stability-assessment.md

## Conclusão

As evidências sustentam a implementação funcional,
a preservação de dados sintéticos e a avaliação
dos custos das três estratégias.

As propriedades de segurança não demonstradas
devem permanecer explicitamente identificadas
como limitações experimentais no artigo.
