# Matriz de conformidade — Systems Privacy Project 2

## Classificações

- C: cumprido com evidência disponível.
- P: parcialmente cumprido.
- N: não cumprido ou não demonstrado.
- V: por verificar.

A classificação representa o estado dos requisitos,
não uma estimativa da classificação académica.

## Lab 6 — Rede Tor

| ID | Requisito | Estado | Evidência ou trabalho em falta |
|---|---|---|---|
| L6-01 | Rede Tor privada | C | tor-testnet/compose.yaml |
| L6-02 | Directory Authorities | C | tor-testnet/config |
| L6-03 | Relays e consenso | C | results/validation/tor-relays |
| L6-04 | Servidor Web | C | results/validation/webserver |
| L6-05 | Comunicação através de Tor | C | results/validation/tor-client |
| L6-06 | Capturas Docker cliente e exit | C | Capturas diagnosticas cliente e exit; Wireshark validado; sem correspondencia de fluxos |
| L6-07 | Reconstrução da infraestrutura | C | results/validation/tor-reproducibility |

## Shadow e Tornettools

| ID | Requisito | Estado | Evidência ou trabalho em falta |
|---|---|---|---|
| SH-01 | Instalação Shadow | C | results/validation/shadow-installation |
| SH-02 | Instalação TGen | C | results/validation/tgen-installation |
| SH-03 | Rede simples | C | shadow/experiments/01-simple-network |
| SH-04 | Tor e TGen | C | shadow/experiments/03-tor-tgen-network |
| SH-05 | Tornettools | C | results/validation/tornettools-installation |
| SH-06 | Dados de outubro de 2026 | C | shadow/experiments/04-tornet-1percent |
| SH-07 | Rede de aproximadamente 1% | C | Configuração e execução piloto |
| SH-08 | Execução experimental prolongada | P | Execução interrompida |
| SH-09 | Capturas simuladas | C | Dados preservados em WSL |
| SH-10 | Correspondência experimental dos fluxos | N | Ground truth por validar |

## Lab 7 — Correlação

| ID | Requisito | Estado | Evidência ou trabalho em falta |
|---|---|---|---|
| L7-01 | Leitura PCAP | C | correlation/src/ipat.py |
| L7-02 | Extração de IPAT | C | correlation/src/ipat.py |
| L7-03 | Pearson | C | correlation/src/metrics.py |
| L7-04 | Cross-Correlation | C | correlation/src/metrics.py |
| L7-05 | Testes dos algoritmos | C | correlation/tests |
| L7-06 | Avaliação controlada | C | results/metrics/lab7 |
| L7-07 | Avaliação com capturas independentes | P | Capturas Shadow caracterizadas; correspondencia experimental independente por validar |

## Lab 8 — N-1

| ID | Requisito | Estado | Evidência ou trabalho em falta |
|---|---|---|---|
| L8-01 | Cliente TCP | C | n1-attack/src/client.py |
| L8-02 | Mix, proxy e receiver | C | n1-attack/reference |
| L8-03 | Interface HTTP | C | n1-attack/src/control_server.py |
| L8-04 | Integração funcional | C | results/metrics/lab8/integrated-control.json |
| L8-05 | Modelo de anonimato | C | n1-attack/src/anonymity_model.py |
| L8-06 | Servidor de ataque | C | Implementacao desenvolvida autonomamente; commit 249dfe4 |
| L8-07 | Evidência ATTACK RESULT | C | Resultado experimental apresentado; logs preservados no commit 4ac33a8 |
| L8-08 | Documentação de reprodução | P | RUNNING.md e registo experimental disponiveis; documentacao final por rever |
| L8-09 | Secção do artigo | C | Artigo: estudo do cenário N-1 |

## Project 2 — Part 1: Improved Correlation

| ID | Requisito | Estado | Evidência ou trabalho em falta |
|---|---|---|---|
| P1-01 | Métrica alternativa | C | correlation/src/rank_metrics.py |
| P1-02 | Método sem Machine Learning | C | Spearman |
| P1-03 | Comparação das três métricas | C | Avaliação controlada |
| P1-04 | Robustez ao ruído | C | results/metrics/improved-correlation |
| P1-05 | Custo computacional | C | Resultados de runtime |
| P1-06 | Pares correspondentes e não correspondentes | P | Classificacao sintetica de pares; ground truth Tor por validar |
| P1-07 | Taxa de identificação correta | P | Identificacao Top-1 sintetica avaliada; ground truth Tor pendente |
| P1-08 | True Positive Rate | P | TPR calculado em classificacao sintetica; avaliacao Tor pendente |
| P1-09 | False Positive Rate | P | FPR calculado em classificacao sintetica; avaliacao Tor pendente |
| P1-10 | Melhoria experimental demonstrada | P | Robustez e classificacao sintetica avaliadas; superioridade geral nao demonstrada |
| P1-11 | Fundamentação bibliográfica | C | Fundamentação de Spearman e bibliografia |

## Project 2 — Part 2: Padding

| ID | Requisito | Estado | Evidência ou trabalho em falta |
|---|---|---|---|
| P2-01 | Random Padding | C | padding/src/timing_models.py |
| P2-02 | Constant-rate Padding | C | padding/src/timing_models.py |
| P2-03 | Adaptive Padding | P | Modelo simplificado |
| P2-04 | Inserção de pacotes PCAP | C | padding/src/pcap_utils.py |
| P2-05 | Preservação dos originais | C | Testes e manifestos |
| P2-06 | Ordenação temporal | C | Testes automatizados |
| P2-07 | Overhead | C | results/metrics/padding |
| P2-08 | Diferentes intensidades | C | 2700 avaliacoes adicionais de estabilidade com diferentes intensidades |
| P2-09 | Distribuições IPAT | C | pcap-distributions.json |
| P2-10 | Aplicação a capturas Tor | P | Modelo temporal offline aplicado a Shadow; PCAP Tor modificados pendentes |
| P2-11 | Comparação com exit inalterado | N | Avaliação em falta |
| P2-12 | Impacto nas três métricas | N | Avaliação em falta |
| P2-13 | Eficácia versus overhead | N | Overhead e alteracoes temporais quantificados; eficacia contra correlacao nao demonstrada |

## Project 2 — Part 3: Defending Against N-1

| ID | Requisito | Estado | Evidência ou trabalho em falta |
|---|---|---|---|
| P3-01 | Dummy Messages | C | n1-defenses/src/defensive_mix.py |
| P3-02 | Integração Dummy Messages | C | integrated-dummy.json |
| P3-03 | Modelo Heartbeat | C | n1-defenses/src/heartbeat_model.py |
| P3-04 | Integração Heartbeat | P | HeartbeatObserver integrado com threshold 5; entrega normal validada |
| P3-05 | Mensagens de loop periódicas | P | Serviço autónomo validado em TCP local, com 12 emissões em três cenários; integração completa no mix não demonstrada. [Evidência](../../results/metrics/n1-defenses/heartbeat-service-tcp.json) |
| P3-06 | Preservação do proxy | C | Componentes originais reutilizados |
| P3-07 | Preservação do servidor de ataque | N | Não demonstrado |
| P3-08 | Indistinguibilidade das mensagens | N | Mensagens artificiais identificáveis |
| P3-09 | Resposta perante deteção | P | Alertas de indisponibilidade e registo de entregas tardias implementados |
| P3-10 | Overhead | C | Resultados quantitativos disponíveis |
| P3-11 | Latência adicional | P | Avaliação comparativa de latência aplicacional em 20 ensaios TCP locais, dez por condição; sem avaliação do proxy nem demonstração de eficácia de segurança. [Evidência](../../results/metrics/n1-defenses/e2e-latency.json) |
| P3-12 | Tempo de deteção | P | Deteção de ausência e atraso quantificada em TCP local; validação separada do mix e sem demonstração de mitigação do ataque. [Evidência](../../results/metrics/n1-defenses/heartbeat-service-tcp.json) |
| P3-13 | Falsos alarmes | P | Ausência de alertas nas quatro emissões do cenário normal; resultado limitado à amostra experimental e sem validação integral no mix. [Evidência](../../results/metrics/n1-defenses/heartbeat-service-tcp.json) |
| P3-14 | Eficácia comparativa | N | Comparacao funcional consolidada; eficacia de seguranca nao demonstrada |
| P3-15 | Logs de ataque falhado ou detetado | N | Evidência em falta |

## Lab 9 — Artigo científico

| ID | Requisito | Estado | Evidência ou trabalho em falta |
|---|---|---|---|
| L9-01 | Ambiente LaTeX | C | Compilação inicial |
| L9-02 | ACM sigconf | C | report/main.tex |
| L9-03 | ACM-Reference-Format | C | report/main.tex |
| L9-04 | Estrutura do artigo | C | report/sections |
| L9-05 | Bibliografia completa | P | Onze referências; duas ressalvas BibTeX |
| L9-06 | Redação científica | C | Artigo integralmente redigido e compilado |
| L9-07 | Limite de páginas | C | 8 páginas; limite oficial exclui referências |
| L9-08 | Formatação original ACM | P | ACM sigconf; personalizações de autoria e equilíbrio |
| L9-09 | Configuração de copyright | C | report/main.tex |
| L9-10 | Identificação dos autores | C | Autor, número de aluno e instituição identificados |

## Critérios de encerramento

Um requisito experimental apenas pode ser marcado
como cumprido quando existem resultados adequados
ao objetivo correspondente.

Testes unitários, modelos abstratos e verificações
funcionais não substituem avaliações experimentais
especificamente exigidas.

Esta matriz constitui uma consolidação operacional
da auditoria e não uma transcrição literal do enunciado.

## Estado de referência

Auditoria M11 sobre o commit ea2942e e alterações locais.

A matriz deve ser atualizada após cada correção,
preservando a distinção entre implementação,
validação funcional e eficácia experimental.

## Resumo quantitativo atualizado

| Estado | Quantidade |
|---|---:|
| Cumprido | 56 |
| Parcial | 18 |
| Nao demonstrado | 8 |
| Por verificar | 0 |
| Total | 82 |

A contagem nao representa uma classificacao academica.
