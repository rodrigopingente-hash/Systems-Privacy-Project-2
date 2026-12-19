# Revisão de evidências experimentais históricas

**Projeto:** Systems Privacy Project 2 — Threats to Anonymity  
**Autor do projeto:** Rodrigo Simões — NOVA FCT  
**Âmbito:** revisão documental da entrega RC1 e complementos, 19/12/2026.

## 1. Referências e âmbito da revisão

- Artigo final: [Systems-Privacy-Project-2.pdf](../../report/Systems-Privacy-Project-2.pdf).
- SHA-256 do PDF analisado: `68aaef26ca4ea3f89667a9eb1f2924421387d372c5dc2b57f0d2d70fec24089e` (509 537 bytes; oito páginas).
- Inventário remoto exportado antes dos dois complementos documentais/configuração: 922 ficheiros, commit `d6cfdaac8e75e5ad7a5e83418281e8e8a387605b`.
- Último commit remoto confirmado pelo autor na auditoria: `7b998a9`. A configuração LFS e a nota [submission-evidence.md](submission-evidence.md) foram adicionadas depois do inventário inicial.
- Arquivo histórico privado: `evidencias_experimentais.zip`. SHA-256: `9c00c58e51c6324d33992c3b9eb6edd061a5a4805c4ae45d48cbec8fb6786245`. O arquivo não integra este documento nem constitui uma lista de publicação.
- Comparação por caminhos, não por conteúdo integral do remoto. Foram lidos apenas os campos necessários para agregar os 15 resumos históricos; não foram reexecutadas experiências.

## 2. Inventário das evidências

| Área | Ficheiros no inventário remoto inicial | No arquivo histórico | Correspondência de caminhos com o remoto inicial |
|---|---:|---:|---:|
| data | 0 | 1079 | 0 |
| n1-defenses | 147 | 223 | 147 |
| n1-attack | 24 | 36 | 24 |

O ficheiro de configuração `data/.gitattributes` foi incluído posteriormente. A sua presença não comprova o envio de dados via Git LFS. Os 12 ficheiros adicionais de n1-attack identificados na comparação são bytecode Python. Dos 76 itens adicionais em n1-defenses, 25 são bytecode, 35 logs, 15 resumos JSON e um script. A sua ausência não demonstra por si só insuficiência científica ou documental.

O arquivo histórico contém dados brutos que exigem revisão específica antes de qualquer partilha. A auditoria local anterior detetou 64 ocorrências de chaves privadas em 64 ficheiros e confirmou que esses ficheiros estavam abrangidos pelas exclusões Git. O arquivo também contém ficheiros de palavras-passe. O material original deve permanecer preservado separadamente; não se presume apto para distribuição.

## 3. Consolidação dos resumos históricos

Agregação de 15 registos `record_summary.json`, cinco por condição, pertencentes ao conjunto histórico ausente do inventário inicial. Os resultados abaixo são exclusivamente os registados nesses resumos.

| Condição | Registos | Mensagens legítimas registadas como enviadas | Registadas como entregues | Proporção registada | Mensagens adicionais registadas | Alertas registados |
|---|---:|---:|---:|---:|---:|---|
| Baseline | 5 | 25 | 5 | 20% | 0 | Não registados |
| Dummy | 5 | 25 | 5 | 20% | 0 | Não registados |
| Heartbeat | 5 | 25 | 5 | 20% | 0 | 0 |

O valor nulo nos campos de alerta das duas primeiras condições não significa zero. Na condição heartbeat, cinco registos apresentam o valor zero para alertas e falsos alertas. Os 15 resumos registam zero identificações confirmadas; esse valor não prova que tenha ocorrido uma avaliação adversarial bem-sucedida ou uma mitigação. Em particular, a baixa proporção registada de entrega e a falta de tráfego adicional impedem interpretar estes registos como evidência conclusiva de eficácia comparativa.

A proporção de 20% calcula-se a partir dos campos de envio e entrega dos próprios resumos e não constitui uma medição independente da perda de mensagens.

## 4. Distinção face aos resultados do artigo

A secção 6.8 descreve uma avaliação funcional com 25 mensagens legítimas observadas por condição e, na condição de mensagens artificiais, dez mensagens adicionais (40%). A avaliação TCP complementar da mesma secção apresenta 50 mensagens legítimas em cada condição. A secção 6.9 descreve uma avaliação TCP separada do serviço de heartbeat, com alertas perante confirmações ausentes ou atrasadas.

Os 15 registos históricos agregados na secção 3 não reproduzem esses valores. Não devem ser usados como fonte para as tabelas funcionais do artigo, nem os valores funcionais devem substituir os valores históricos. Confirmar a proveniência exata das tabelas exige consultar os ficheiros agregados correspondentes no repositório, e não apenas verificar que os seus caminhos existem.

O inventário remoto inicial inclui, entre outros:

- [Resumo funcional comparativo](../../results/metrics/n1-defenses/comparative-run-01/functional-validation.json)
- [Resumo da avaliação comparativa](../../results/metrics/n1-defenses/comparative-run-01/defensive-evaluation-summary.json)
- [Resumo de mensagens artificiais](../../results/metrics/n1-defenses/dummy-summary.csv)
- [Resumo do observador de heartbeat](../../results/metrics/n1-defenses/heartbeat-observer-tcp-summary.json)
- [Resumo de heartbeat](../../results/metrics/n1-defenses/heartbeat-summary.csv)

Esta revisão confirma a presença dos caminhos no inventário, não a equivalência numérica do conteúdo desses ficheiros com o artigo.

## 5. Relação com os requisitos académicos

O inventário remoto inicial inclui a documentação das três componentes científicas, 90 ficheiros de métricas, 56 de figuras e 298 de validação, além do artigo e dos respetivos fontes editoriais. Consultar a [matriz de evidências](article-evidence-matrix.md), a [matriz de conformidade](requirements-compliance.md), o [índice de evidências](final-evidence-index.md) e as [lacunas experimentais](experimental-gaps.md).

A matriz de conformidade anteriormente consolidada contabiliza 56 requisitos cumpridos, 18 parciais e oito não demonstrados, num total de 82. Estes números não representam uma nota nem são alterados pela inclusão desta revisão.

É necessário distinguir a existência de materiais para avaliação da demonstração efetiva de todos os requisitos. A avaliação funcional e o estudo de overhead não provam, isoladamente, eficácia de segurança. A ausência de ensaios adversariais comparáveis e a limitação da generalização dos resultados são explicitadas no artigo científico. Não se atribui cumprimento a resultados não demonstrados.

## 6. Conclusão

A revisão complementa a entrega com uma agregação transparente dos 15 registos históricos, preservando a distinção relativamente às avaliações funcionais do artigo. Não altera o PDF RC1, os dados originais ou os resultados previamente publicados. Não substitui a validação do conteúdo dos resultados agregados no remoto nem a avaliação académica pelo docente.
