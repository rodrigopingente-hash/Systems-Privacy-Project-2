# Análise de correlação temporal

## Objetivo

Estudar propriedades estatísticas dos intervalos
entre pacotes e comparar métricas de correlação
em ambientes experimentais controlados.

## Estado

O componente encontra-se implementado e avaliado
através de dados sintéticos e da caracterização
de capturas experimentais.

Foram consideradas três métricas:

- Correlação de Pearson.
- Correlação cruzada.
- Correlação de Spearman.

A avaliação distingue associação linear,
associação monotónica e robustez perante ruído.

## Resultados principais

A avaliação de classificação utilizou 600 pares
para calibração e 1200 pares para avaliação.

| Métrica | Accuracy | FPR | AUC |
|---|---:|---:|---:|
| Pearson | 91,08% | 3,50% | 0,967 |
| Correlação cruzada | 91,08% | 3,50% | 0,967 |
| Spearman | 90,92% | 4,50% | 0,965 |

Os resultados não demonstram uma superioridade
generalizada de Spearman.

A proximidade dos resultados também não estabelece
equivalência estatística entre as métricas.

## Organização

| Diretório | Conteúdo |
|---|---|
| src/ | Implementação das métricas e tratamento de IPAT |
| tests/ | Testes unitários |
| scripts/ | Avaliações e tratamento de resultados |
| requirements.txt | Dependências Python |

## Documentação experimental

- [Metodologia](../experiments/improved-correlation/methodology.md)
- [Avaliação sintética](../experiments/improved-correlation/synthetic-classification.md)
- [Robustez](../experiments/improved-correlation/robustness.md)
- [Avaliação final](../experiments/improved-correlation/final-assessment.md)
- [Ambiente Python](../docs/environment/correlation-environment.txt)

## Evidências

- [Resumo científico](../results/metrics/improved-correlation/scientific-summary.json)
- [Resultados de classificação](../results/metrics/improved-correlation/synthetic-classification/summary.csv)
- [Resultados de robustez](../results/metrics/improved-correlation/robustness-summary.csv)

## Limitações

A correspondência inequívoca entre fluxos reais
não foi estabelecida.

A implementação avaliada da correlação cruzada
considera desfasamento temporal nulo.

Os resultados sintéticos não devem ser interpretados
como uma demonstração de identificação de utilizadores
em redes Tor públicas.

## Informação metodológica complementar

Os módulos ipat.py, metrics.py e analyze.py
constituem componentes da implementação original.

A validação funcional inicial registou 34 testes,
incluindo testes unitários e integração com
capturas sintéticas.

Este número corresponde ao registo histórico,
não necessariamente à totalidade dos testes atuais.

As sequências constantes podem tornar os
coeficientes de correlação indefinidos.

Uma correlação elevada não demonstra, por si só,
que dois fluxos pertencem à mesma comunicação.
