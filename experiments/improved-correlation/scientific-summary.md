# Síntese científica da avaliação sintética

## Resultados

Foram realizadas 600 experiências artificiais,
correspondentes a 1800 avaliações de métricas.

No cenário monotónico não linear:

- Pearson: 0.858505.
- Spearman: 1.000000.
- Diferença absoluta: 0.141495.
- Diferença relativa: 16.4815%.

No cenário com ruído:

- Pearson: 0.944962.
- Spearman: 0.947072.
- Diferença absoluta: 0.002109.

## Interpretação

Spearman representa adequadamente a associação
monotónica não linear utilizada na experiência.

A diferença entre coeficientes não representa
uma taxa de sucesso de identificação.

Pearson e Cross-Correlation apresentam resultados
equivalentes porque as sequências possuem o mesmo
comprimento e apenas o lag zero é considerado.

## Custo computacional

Os tempos registados são exploratórios.

Spearman apresentou maior tempo mediano de
execução nos cinco cenários definidos.

## Limitações

- Avaliação exclusivamente sintética.
- Uma configuração de comprimento.
- Uma seed principal.
- Ausência de avaliação de desalinhamentos locais.
- Ausência de avaliação de comprimentos diferentes.
- Ausência de validação independente em rede.
- Ausência de demonstração de superioridade geral.
- Referências bibliográficas por verificar.
- Figuras ainda não inspecionadas visualmente.

## Estado

A implementação e a caracterização matemática
da métrica estão concluídas.

A avaliação integral da componente de correlação
em rede permanece pendente.
