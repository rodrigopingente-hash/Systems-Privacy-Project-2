# Encerramento da fase técnica

## Enquadramento

A fase de desenvolvimento experimental foi encerrada
para permitir a preparação do artigo científico.

O encerramento não implica o cumprimento integral
dos requisitos do enunciado.

## Resultados demonstrados

- Rede Tor experimental em Docker.
- Instalação e validação funcional do Shadow.
- Rede Tor simples com TGen.
- Experiência piloto Tornettools a 1%.
- Extração e caracterização de IPAT.
- Implementação de Pearson, Cross-Correlation e Spearman.
- Avaliação de robustez e classificação sintética.
- Validação funcional da infraestrutura de mix.
- Implementação de três modelos de padding.
- Manipulação de PCAP sintéticos.
- Avaliação temporal de padding sobre dados Shadow.
- Implementação de mensagens artificiais no mix.
- Monitorização de disponibilidade por heartbeat.
- Agendamento periódico com relógio simulado.

## Resultados complementares

A caracterização temporal das capturas Shadow
abrangeu 147567 IPAT de 11 capturas.

O padding adaptativo apresentou menor overhead
de eventos na captura Shadow selecionada.

O padding constant-rate apresentou menor
intervalo máximo entre eventos.

O agendador de heartbeats foi validado nos
cenários normal, ausente e tardio.

## Limitações científicas

A experiência Shadow de duração completa
foi interrompida devido a limitações de armazenamento.

Não foi demonstrada a correspondência verdadeira
entre fluxos independentes da rede Tor.

A avaliação de classificação das métricas
utilizou dados sintéticos.

A avaliação de padding sobre Shadow utilizou
representações temporais offline, sem gerar
novos PCAP modificados.

Não foi demonstrada eficácia do padding
contra a correlação de tráfego.

Foi registada uma execução experimental local
do ataque N-1. Não foi realizada uma avaliação
repetida e comparativa da eficácia das defesas.

O agendamento periódico de heartbeats foi
validado com um relógio simulado.

Não foi demonstrada emissão periódica
autónoma através da rede.

Não foi demonstrada mitigação efetiva
do ataque N-1.

## Transição para o artigo

O artigo deverá distinguir explicitamente:

1. Resultados experimentais observados.
2. Resultados obtidos por simulação.
3. Estimativas dependentes de hipóteses.
4. Limitações e requisitos não demonstrados.

Não deverão ser apresentadas conclusões
de segurança sem evidência experimental.

## Evidência complementar

- results/metrics/technical-closure.json
- experiments/lab7/temporal-resolution.md
- experiments/padding/shadow-padding.md
- experiments/n1-defenses/periodic-heartbeat.md
- docs/decisions/requirements-compliance.md
- docs/decisions/experimental-gaps.md
- docs/decisions/final-evidence-index.md


## Atualização final da conformidade

A revisão documental posterior ao encerramento
técnico incorporou:

- Capturas diagnósticas Docker e evidências Wireshark.
- Avaliação sintética de identificação Top-1.
- Registo experimental local do Lab 8.
- Consolidação dos resultados de padding.
- Consolidação das evidências defensivas.

### Estado quantitativo

| Classificação | Quantidade |
|---|---:|
| Cumprido | 51 |
| Parcialmente cumprido | 19 |
| Não demonstrado | 11 |
| Por verificar | 1 |
| Total | 82 |

A conformidade integral corresponde a 62,20%.

A conformidade integral ou parcial corresponde
a 85,37%.

Estes indicadores não representam uma previsão
da classificação académica.

A transição para a redação científica não elimina
as limitações experimentais identificadas.

## Evidências complementares posteriores

Após o encerramento técnico inicial, foram
consolidadas avaliações adicionais de desempenho
aplicacional e monitorização de disponibilidade.

A emissão autónoma de heartbeats foi validada
em TCP local, separadamente da rede de mistura.

O custo aplicacional nominal foi quantificado.

As limitações relativas à integração completa
e à eficácia de segurança permanecem aplicáveis.

## Estado documental posterior — auditoria M11

As secções anteriores preservam o estado histórico
do encerramento técnico e das primeiras auditorias.

A matriz de conformidade atualizada apresenta:

| Classificação | Quantidade |
|---|---:|
| Cumprido | 56 |
| Parcialmente cumprido | 18 |
| Não demonstrado | 8 |
| Por verificar | 0 |
| Total | 82 |

A conformidade integral corresponde a 68,29%.
A conformidade integral ou parcial corresponde a 90,24%.

Estes indicadores não constituem uma estimativa
da classificação académica.

O ficheiro technical-closure.json representa
o estado histórico do encerramento técnico.

Os seus indicadores não devem ser interpretados
como uma descrição integral do estado posterior.

A emissão autónoma de heartbeats foi posteriormente
validada em TCP local, separadamente do mix.

A integração completa e a eficácia de segurança
continuam por demonstrar.

Consultar:

- [Matriz atualizada](requirements-compliance.md)
- [Resumo atualizado](../../results/metrics/requirements-compliance-summary.json)
- [Matriz de evidência](article-evidence-matrix.md)
- [Validação autónoma](../../results/metrics/n1-defenses/heartbeat-service-tcp.json)
