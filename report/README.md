# Artigo científico

## Identificação

**Título:** Systems Privacy Project 2: Threats to Anonymity

**Subtítulo:** Análise Experimental e Mecanismos de Defesa.

**Autor:** Rodrigo Simões.

**Número de aluno:** 77481.

**Instituição:** NOVA FCT — Faculdade de Ciências e Tecnologia,
Universidade NOVA de Lisboa.

## Estado

Artigo integralmente redigido, compilado e sujeito
a revisão científica e editorial.

O documento utiliza LaTeX, a classe ACM acmart,
o formato sigconf e bibliografia BibTeX com
o estilo ACM-Reference-Format.

A versão validada contém oito páginas, incluindo
as referências bibliográficas.

O enunciado estabelece um máximo de oito páginas,
excluindo referências.

## Compilação

A partir da raiz do repositório:

    bash report/build.sh

O PDF gerado encontra-se em:

`report/build/main.pdf`

As versões das ferramentas de compilação estão
documentadas em
[latex-environment.txt](../docs/environment/latex-environment.txt).

## Organização

| Ficheiro ou diretório | Conteúdo |
|---|---|
| main.tex | Estrutura e configuração do artigo |
| sections/ | Resumo e sete secções científicas |
| references.bib | Referências bibliográficas |
| build.sh | Compilação automatizada |
| figures/ | Figuras editoriais |
| scripts/ | Scripts de representação gráfica |
| build/ | Ficheiros gerados durante a compilação |

## Figuras

O artigo utiliza resultados gráficos preservados
em `results/figures/` e uma versão editorial da
figura de estabilidade do padding em `report/figures/`.

A figura editorial foi produzida a partir dos
resultados quantitativos existentes, sem alterar
os dados experimentais originais.

## Evidência científica

- [Matriz de evidência do artigo](../docs/decisions/article-evidence-matrix.md)
- [Matriz de conformidade](../docs/decisions/requirements-compliance.md)
- [Índice de evidências](../docs/decisions/final-evidence-index.md)
- [Limitações experimentais](../docs/decisions/experimental-gaps.md)

## Limitações

O artigo distingue resultados teóricos,
avaliações sintéticas, validações funcionais
e demonstrações experimentais.

Os resultados não estabelecem uma superioridade
generalizada da métrica alternativa de correlação,
nem demonstram integralmente a eficácia de segurança
das estratégias de padding e dos mecanismos defensivos.

A reprodução integral das experiências depende
da disponibilidade dos dados originais e dos
ambientes documentados.

## Validação editorial

A última compilação validada não apresentou
erros nem avisos tipográficos LaTeX.

Permanecem dois avisos bibliográficos relativos
a campos não preenchidos, cuja informação
não foi introduzida sem confirmação documental.

## Síntese final das auditorias

A síntese consolida a revisão documental, o estado
da conformidade dos requisitos e as limitações
científicas identificadas.

- [Consultar a síntese final das auditorias](../docs/decisions/final-audit-summary.md)

O encerramento documental não implica a demonstração
integral da eficácia de segurança nem a reprodução
independente de todas as experiências.
