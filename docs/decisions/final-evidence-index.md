# Índice consolidado das evidências

## Infraestrutura

- tor-testnet/compose.yaml
- results/validation/tor-reproducibility/
- shadow/experiments/01-simple-network/
- shadow/experiments/03-tor-tgen-network/
- shadow/experiments/04-tornet-1percent/

## Correlacao

- correlation/src/
- results/metrics/lab7/
- results/metrics/improved-correlation/
- results/metrics/improved-correlation/synthetic-classification/

## Padding

- padding/src/
- results/metrics/padding/independent/
- results/metrics/padding/stability/
- experiments/padding/stability-assessment.md

## Lab 8

- n1-attack/reference/
- n1-attack/src/
- results/metrics/lab8/
- experiments/lab8/final-assessment.md

## Defesas

- n1-defenses/src/
- results/metrics/n1-defenses/consolidated-defensive-evidence.json
- experiments/n1-defenses/consolidated-evidence.md

## Conformidade

- docs/decisions/requirements-compliance.md
- docs/decisions/experimental-gaps.md
- results/metrics/requirements-compliance-summary.json

## Artigo

- report/main.tex
- report/sections/
- report/references.bib

A existencia de uma evidencia nao implica
o cumprimento integral do requisito associado.

A matriz de conformidade identifica o alcance
e as limitacoes dos resultados disponiveis.

## Evidências complementares de desempenho

- results/metrics/n1-defenses/e2e-latency.json
- results/metrics/n1-defenses/heartbeat-service-tcp.json

Estas evidências dizem respeito à avaliação
funcional e ao desempenho aplicacional.
Não constituem demonstrações de eficácia
dos mecanismos de anonimato.

## Navegação científica e documental

### Resultados consolidados

- [Classificação sintética](../../results/metrics/improved-correlation/synthetic-classification/summary.csv)
- [Resumo científico da correlação](../../results/metrics/improved-correlation/scientific-summary.json)
- [Resumo científico do padding](../../results/metrics/padding/stability/scientific-summary.json)
- [Resultados agregados do padding](../../results/metrics/padding/stability/summary.csv)
- [Avaliação de latência aplicacional](../../results/metrics/n1-defenses/e2e-latency.json)
- [Validação autónoma de heartbeats](../../results/metrics/n1-defenses/heartbeat-service-tcp.json)
- [Evidência defensiva consolidada](../../results/metrics/n1-defenses/consolidated-defensive-evidence.json)

### Artigo científico

- [Documentação do artigo](../../report/README.md)
- [Secção de avaliação](../../report/sections/06-evaluation.tex)
- [Referências bibliográficas](../../report/references.bib)
- [Figura editorial do padding](../../report/figures/stability-bursty.pdf)
- [Script editorial da figura](../../report/scripts/plot_padding_editorial.py)

### Auditoria e reprodutibilidade

- [Matriz de evidência do artigo](article-evidence-matrix.md)
- [Matriz de conformidade](requirements-compliance.md)
- [Resumo quantitativo de conformidade](../../results/metrics/requirements-compliance-summary.json)
- [Limitações experimentais](experimental-gaps.md)
- [Auditoria global de integridade](global-integrity-audit.md)
- [Ambientes experimentais](../environment/README.md)

## Interpretação das evidências

A presença de um ficheiro neste índice não
constitui demonstração de cumprimento integral
do requisito associado.

A matriz de evidência distingue resultados
verificados, parcialmente verificados,
não verificados e teóricos.

Os resultados consolidados devem ser interpretados
em conjunto com a metodologia e as limitações
documentadas.

A verificação de integridade não substitui
a validação científica nem a reprodução
independente das experiências.

## Síntese final das auditorias

A síntese consolida a revisão documental, o estado
da conformidade dos requisitos e as limitações
científicas identificadas.

- [Consultar a síntese final das auditorias](final-audit-summary.md)

O encerramento documental não implica a demonstração
integral da eficácia de segurança nem a reprodução
independente de todas as experiências.
