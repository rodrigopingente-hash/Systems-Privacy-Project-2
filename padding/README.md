# Estratégias de padding

## Objetivo

Avaliar os custos e as alterações nas propriedades
temporais associados à introdução de eventos
artificiais em sequências experimentais.

## Estratégias avaliadas

- Padding aleatório.
- Padding de taxa constante.
- Padding adaptativo simplificado.

O modelo adaptativo não constitui uma implementação
integral de WTF-PAD.

## Avaliação experimental

A avaliação de estabilidade compreende 2700
avaliações sintéticas, distribuídas por 27 grupos,
com 100 repetições por grupo.

Foram analisados o overhead em eventos,
a redução do maior intervalo temporal e
a distância de Wasserstein.

### Resultados selecionados

Perfil em rajadas, configuração intermédia:

| Estratégia | Overhead | Redução do maior intervalo |
|---|---:|---:|
| Aleatória | 61,17% | 45,58% |
| Constante | 46,67% | 85,42% |
| Adaptativa | 30,00% | 83,33% |

Estes resultados ilustram compromissos entre
custos e alterações temporais.

Não demonstram diretamente uma melhoria
da proteção do anonimato.

## Organização

| Diretório | Conteúdo |
|---|---|
| src/ | Modelos temporais e tratamento de dados |
| tests/ | Testes unitários |
| scripts/ | Avaliação e representação de resultados |

## Documentação experimental

- [Modelos temporais](../experiments/padding/timing-models.md)
- [Modelo adaptativo](../experiments/padding/adaptive-model.md)
- [Avaliação de estabilidade](../experiments/padding/stability-assessment.md)
- [Evidência consolidada](../experiments/padding/consolidated-evidence.md)

## Evidências

- [Resumo científico](../results/metrics/padding/stability/scientific-summary.json)
- [Resultados agregados](../results/metrics/padding/stability/summary.csv)
- [Avaliações individuais](../results/metrics/padding/stability/evaluations.csv)

## Limitações

O overhead em eventos não equivale necessariamente
ao overhead em bytes transmitidos.

O modelo adaptativo avaliado opera sobre sequências
previamente disponíveis, não constituindo uma
implementação em tempo real.

A distância de Wasserstein quantifica diferenças
entre distribuições temporais, mas não mede
diretamente o anonimato.

A eficácia contra identificação de comunicações
não foi demonstrada integralmente.

## Informação técnica complementar

O módulo pcap_utils suporta operações sobre
capturas experimentais e a preservação
dos ficheiros originais.

A validação inicial considerou capturas
Ethernet sintéticas.

A preservação de metadados de outros formatos
PCAP e tipos de enlace não foi integralmente
validada.

O overhead em bytes serializados não representa
todos os custos de transmissão em rede.

O componente reutiliza o ambiente Python
da análise de correlação.
