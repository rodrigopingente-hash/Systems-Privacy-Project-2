# Matriz de rastreabilidade experimental do artigo

## 1. Objetivo e âmbito

Este documento estabelece a correspondência entre
as afirmações científicas do artigo e as evidências
experimentais e documentais disponíveis no projeto.

A auditoria utiliza resultados consolidados,
documentação metodológica e registos de validação.

Não constitui uma repetição independente das
experiências nem uma reanálise integral dos dados brutos.

## 2. Critérios de classificação

- Verificado: correspondência confirmada com a
  evidência consultada.
- Parcialmente verificado: evidência disponível,
  mas insuficiente para sustentar toda a afirmação.
- Não verificado: correspondência ainda não confirmada
  no âmbito desta auditoria.
- Teórico: resultado matemático ou conceptual,
  distinto de uma medição experimental.

## 3. Infraestrutura experimental

| Afirmação | Evidência | Estado |
|---|---|---|
| 25 pedidos HTTP bem-sucedidos | docker-http-summary.json | Verificado |
| 10 comunicações diretas bem-sucedidas | shadow-tgen-summary.json | Verificado |
| 10 comunicações Tor bem-sucedidas | shadow-tgen-summary.json | Verificado |
| 20 capturas com hashes correspondentes | shadow-capture-integrity.json | Verificado |
| 4 capturas idênticas na experiência HTTP de recuperação | shadow-recovery/README.md | Verificado |
| Simulação piloto de 420 segundos | tornet-pilot-characterization.md | Verificado |
| Reprodução integral numa máquina independente | experimental-summary.md | Não demonstrado |

A integridade dos ficheiros não demonstra,
por si só, a reprodução independente das experiências.

## 4. Caracterização temporal

| Indicador | Valor | Evidência | Estado |
|---|---:|---|---|
| Capturas verificadas | 20 | shadow-capture-integrity.json | Verificado |
| Capturas não vazias | 11 | shadow-capture-characterization.json | Verificado |
| Registos de pacotes | 147578 | shadow-capture-characterization.json | Verificado |
| Intervalos IPAT | 147567 | temporal-resolution-summary.json | Verificado |
| Intervalos IPAT nulos | 131991 | temporal-resolution-summary.json | Verificado |
| Proporção de IPAT nulos | 89,44% | temporal-resolution-summary.json | Verificado |

As contagens representam registos observados
nas interfaces e não necessariamente pacotes
únicos da rede.

A correspondência inequívoca entre comunicações
não foi demonstrada.

## 5. Avaliação estatística

Fontes documentais de referência:

- results/metrics/improved-correlation/
- report/sections/06-evaluation.tex

Estado: parcialmente verificado.

Os resultados referem-se a dados sintéticos.

A comparação apresentada no artigo possui
natureza descritiva.

Não foi demonstrada equivalência estatística,
superioridade generalizada ou validade externa
dos resultados.

## 6. Avaliação das estratégias de padding

| Indicador | Valor | Estado |
|---|---:|---|
| Avaliações sintéticas | 2700 | Verificado |
| Sequências de referência | 300 | Verificado |
| Grupos experimentais | 27 | Verificado |
| Repetições por grupo | 100 | Verificado |
| Nível nominal de confiança | 95% | Verificado |

Fontes:

- results/metrics/padding/stability/summary.json
- results/metrics/padding/stability/scientific-summary.json
- experiments/padding/stability-assessment.md

A avaliação caracteriza propriedades temporais
e custos associados à introdução de eventos.

Não demonstra eficácia de proteção numa rede
Tor real.

A distância de Wasserstein caracteriza diferenças
entre distribuições e não constitui uma medida
direta de anonimato.

## 7. Modelo teórico de anonimato

Os resultados derivados de modelos matemáticos
devem ser distinguidos das observações experimentais.

As conclusões dependem dos pressupostos adotados,
incluindo as hipóteses sobre probabilidades.

Estado: teórico.

Não se generalizam os resultados de um cenário
controlado para sistemas reais.

## 8. Mensagens artificiais

| Indicador | Valor | Estado |
|---|---:|---|
| Ensaios TCP locais | 20 | Verificado |
| Ensaios por condição | 10 | Verificado |
| Mensagens legítimas por condição | 50 | Verificado |
| Receção média sem mensagens artificiais | 11,04 ms | Verificado |
| Receção média com mensagens artificiais | 11,81 ms | Verificado |
| Aumento da latência média | 7,00% | Verificado |
| Bytes aplicacionais médios sem mensagens artificiais | 627,5 | Verificado |
| Bytes aplicacionais médios com mensagens artificiais | 953,5 | Verificado |
| Aumento do volume aplicacional | 51,95% | Verificado |

Fonte:

results/metrics/n1-defenses/e2e-latency.json

A experiência decorreu em TCP local, sem passagem
pelo proxy.

O custo medido não representa o overhead total
da rede.

## 9. Heartbeats

| Indicador | Valor | Estado |
|---|---:|---|
| Emissões autónomas | 12 | Verificado |
| Alertas em condições normais | 0 | Verificado |
| Alertas na condição de ausência | 4 | Verificado |
| Alertas na condição de atraso | 4 | Verificado |
| Tempo médio de deteção na ausência | 1003,85 ms | Verificado |
| Tempo médio de deteção no atraso | 1004,16 ms | Verificado |
| Bytes aplicacionais por ciclo normal | 53 | Verificado |
| Custo aplicacional nominal | 26,5 B/s | Verificado |

Fonte:

results/metrics/n1-defenses/heartbeat-service-tcp.json

A validação do serviço autónomo foi realizada
separadamente da rede de mistura.

A deteção de uma anomalia de disponibilidade
não demonstra a sua causa nem a mitigação
de um ataque.

## 10. Indicadores pendentes

Os seguintes indicadores não foram integralmente
confirmados nesta auditoria documental:

| Afirmação do artigo | Valor |
|---|---:|
| Autoridades de diretório Docker | 3 |
| Capturas idênticas entre execuções Tor + TGen | 20 |
| Hosts Tornettools | 303 |
| Nós de encaminhamento Tornettools | 90 |
| Eventos de sucesso TGen no piloto | 20640 |
| Eventos de erro TGen no piloto | 62 |
| Volume das capturas | 32,2 GiB |

A ausência de confirmação nesta auditoria
não demonstra que estes valores estejam incorretos.

As afirmações deverão ser sustentadas por evidência
adicional ou qualificadas antes da entrega final.

## 11. Conclusão

A auditoria confirma a correspondência de diversos
resultados quantitativos com os resumos experimentais
disponíveis.

A rastreabilidade permanece parcial relativamente
a determinados indicadores da infraestrutura e
à verificação integral da avaliação estatística.

A validação funcional, a caracterização temporal
e a avaliação de desempenho não constituem,
isoladamente, demonstrações de eficácia de segurança.

As limitações identificadas devem ser preservadas
na interpretação científica e na versão final
do artigo.

## 12. Documentação complementar

- [Índice consolidado das evidências](final-evidence-index.md)
- [Matriz de conformidade](requirements-compliance.md)
- [Limitações experimentais](experimental-gaps.md)
- [Auditoria de integridade](global-integrity-audit.md)
- [Ambientes experimentais](../environment/README.md)
- [Documentação do artigo](../../report/README.md)

A consulta destes documentos complementa
a rastreabilidade das afirmações do artigo,
sem alterar a classificação científica
atribuída nesta matriz.

## 13. Resolução dos indicadores quantitativos

A revisão editorial posterior resolveu os sete
indicadores anteriormente identificados na secção 10.

| ID | Indicador original | Resolução |
|---|---|---|
| Q01 | Três autoridades de diretório | Sustentação documental com ressalvas |
| Q02 | Vinte capturas idênticas entre execuções | Reformulado como verificação de vinte hashes |
| Q03 | 303 hosts | Valor retirado do artigo |
| Q04 | 90 relays | Valor retirado do artigo |
| Q05 | 20640 eventos de sucesso | Valor retirado do artigo |
| Q06 | 62 eventos de erro | Valor retirado do artigo |
| Q07 | 32,2 GiB | Valor retirado; limitação de armazenamento preservada |

### Registos de consenso

Os três documentos de consenso preservados apresentam
conteúdo idêntico, com 5130 bytes e 88 linhas cada.

SHA-256 comum:

    d892d76bc4ea23acdc0e372b07541ff0f72f46bbf91a6aabe345ec9f9f46748d

Esta correspondência não demonstra independentemente
a participação individual de cada autoridade na votação.

### Caracterização da experiência piloto

| Indicador | Valor |
|---|---:|
| Capturas elegíveis | 243 |
| Capturas selecionadas | 6 |
| Registos de pacotes | 124393 |
| Intervalos temporais | 124387 |
| Intervalos temporais nulos | 93271 |
| Percentagem de intervalos nulos | 74,98% |

Os resultados caracterizam exclusivamente a amostra
selecionada e não demonstram a sua representatividade
relativamente à totalidade da simulação.

### Evidência documental

- [Primeiro consenso](../../results/validation/tor-reproducibility/da1-consensus.txt)
- [Segundo consenso](../../results/validation/tor-reproducibility/da2-consensus.txt)
- [Terceiro consenso](../../results/validation/tor-reproducibility/da3-consensus.txt)
- [Integridade das capturas](../../results/metrics/lab7/shadow-capture-integrity.json)
- [Caracterização do piloto](../../results/metrics/lab7/tornet-pilot-characterization.json)

### Decisão científica

Os valores históricos foram preservados nesta matriz
para garantir a transparência da revisão.

A retirada de valores do artigo não demonstra que
estes estejam incorretos, mas reflete a insuficiência
da evidência consultada para os confirmar.

Não foram realizadas novas experiências nem alterados
os resultados experimentais originais.
