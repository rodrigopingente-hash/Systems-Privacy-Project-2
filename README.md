# Projeto 2 de Privacidade de Sistemas — Ameaças ao Anonimato

## Enquadramento

Este projeto investiga as ameaças ao anonimato em sistemas
de comunicação anónima e avalia possíveis contramedidas
através de experiências controladas e reproduzíveis.

## Objetivos

- Construir uma rede Tor privada de testes.
- Simular redes Tor utilizando o Shadow.
- Avaliar técnicas de correlação de tráfego.
- Investigar e implementar um método alternativo de correlação.
- Avaliar estratégias de traffic padding.
- Estudar o ataque N-1 e os respetivos mecanismos de defesa.

## Princípios experimentais

- Utilização de ambientes experimentais controlados.
- Reprodutibilidade das configurações e experiências.
- Preservação dos dados experimentais originais.
- Avaliação quantitativa dos ataques e mecanismos de defesa.
- Análise crítica dos resultados e das limitações experimentais.
- Fundamentação das decisões através de literatura científica.

## Estado do projeto

O projeto encontra-se em fase de validação final.

A infraestrutura experimental, os modelos de análise,
os mecanismos defensivos e o artigo científico foram
desenvolvidos e avaliados com diferentes níveis de validação.

A auditoria de conformidade distingue implementação,
validação funcional e eficácia experimental.

Consultar a [matriz de conformidade](docs/decisions/requirements-compliance.md)
e a [matriz de evidência do artigo](docs/decisions/article-evidence-matrix.md)
para identificar os resultados demonstrados e as limitações.

## Ambiente de desenvolvimento

Consultar docs/environment/versions.txt.


## Documentação técnica

- [Rede Tor experimental e instruções de reconstrução](tor-testnet/README.md)

## Rede Tor simulada com Shadow

Foram implementadas e validadas experiências com:

- Rede HTTP simples.
- Geração de tráfego com TGen.
- Integração Tor e TGen.
- Rede Tor à escala de 1% com Tornettools.

A experiência piloto de 1% foi concluída. Uma execução
de maior duração foi interrompida por limitações de
armazenamento, tendo sido preservadas as evidências
e uma amostra das capturas.

Consultar shadow/experiments/04-tornet-1percent/README.md
para os resultados, limitações e localização dos dados.

## Resultados experimentais consolidados

### Estado dos componentes

| Componente | Estado |
|---|---|
| Rede Tor privada | Validada |
| Reconstrução da rede Tor | Validada |
| Shadow HTTP e TGen | Validado |
| Shadow Tor e TGen | Validado |
| Tornettools à escala de 1% | Piloto concluído |
| Extração de IPAT | Implementada e validada |
| Pearson e Cross-Correlation | Implementadas |
| Spearman | Implementada e avaliada |
| N-1 | Demonstração experimental isolada |
| Random Padding | Avaliado experimentalmente |
| Constant Padding | Avaliado experimentalmente |
| Adaptive Padding | Modelo simplificado avaliado |
| Dummy Messages | Validação funcional |
| Heartbeat | Validação autónoma e integração pontual |
| Artigo científico | Redigido e compilado; em revisão final |

### Correlação temporal

Foram implementadas métricas de Pearson,
Cross-Correlation e Spearman.

A avaliação incluiu dados sintéticos,
análise de robustez e caracterização
de capturas experimentais.

A classificação de comunicações reais
com correspondência integral de fluxos
não foi demonstrada.

### Traffic Padding

Foram avaliadas três estratégias:

- Random Padding.
- Constant Padding.
- Adaptive Padding simplificado.

A avaliação quantificou overhead e alterações
nas distribuições dos intervalos entre pacotes.

A alteração de propriedades temporais não
constitui, isoladamente, uma demonstração
de melhoria efetiva do anonimato.

### Defesas N-1

Foram implementados mecanismos experimentais
de Dummy Messages e Heartbeat.

A avaliação incluiu preservação de mensagens,
overhead, latência e deteção de confirmações
ausentes ou tardias.

Na avaliação TCP final, as Dummy Messages
introduziram 40% de overhead em mensagens
e 51.95% em bytes aplicacionais por lote.

A latência média de receção aumentou
de 11.0386 ms para 11.8111 ms.

O Heartbeat autónomo foi validado através
de TCP, mas a integração periódica completa
no mix permanece parcialmente demonstrada.

### Limitações experimentais

- Execução prolongada de Shadow interrompida
  por limitações de armazenamento.
- Correspondência integral de fluxos reais
  não demonstrada na avaliação de correlação.
- Adaptive Padding simplificado, não equivalente
  a uma implementação integral de WTF-PAD.
- Eficácia do padding contra identificação
  de comunicações não demonstrada integralmente.
- Mensagens artificiais distinguíveis.
- Eficácia comparativa das defesas N-1
  por demonstrar.
- Resultados de desempenho predominantemente
  descritivos.

## Organização do repositório

| Diretório | Conteúdo |
|---|---|
| tor-testnet/ | Rede Tor privada |
| shadow/ | Configurações e experiências Shadow |
| correlation/ | Métricas e análise temporal |
| n1-attack/ | Componentes experimentais N-1 |
| padding/ | Modelos e estratégias de padding |
| n1-defenses/ | Mecanismos defensivos |
| experiments/ | Metodologias e avaliações |
| results/metrics/ | Resultados quantitativos |
| results/figures/ | Representações gráficas |
| results/validation/ | Evidências e integridade |
| docs/environment/ | Ambiente experimental |
| docs/decisions/ | Decisões metodológicas |
| report/ | Artigo científico |

## Documentação complementar

- [Ambientes experimentais](docs/environment/README.md)

- [Componente de correlação](correlation/README.md)
- [Estratégias de padding](padding/README.md)
- [Mecanismos defensivos](n1-defenses/README.md)
- [Matriz de conformidade](docs/decisions/requirements-compliance.md)
- [Matriz de evidência científica](docs/decisions/article-evidence-matrix.md)
- [Índice de evidências](docs/decisions/final-evidence-index.md)
- [Limitações experimentais](docs/decisions/experimental-gaps.md)

- [Instruções da rede Tor](tor-testnet/README.md)
- [Experiência Tornettools](shadow/experiments/04-tornet-1percent/README.md)
- [Instruções funcionais locais](n1-attack/RUNNING.md)
- [Avaliação consolidada das defesas](experiments/n1-defenses/consolidated-evidence.md)
- [Avaliação histórica das defesas](experiments/n1-defenses/final-assessment.md)
- [Avaliação da estabilidade do padding](experiments/padding/stability-assessment.md)
- [Avaliação de latência](experiments/n1-defenses/e2e-latency.md)
- [Artigo científico](report/README.md)

## Reprodutibilidade

As configurações, implementações, resultados
selecionados e manifestos de integridade
encontram-se versionados.

As capturas de grande dimensão são mantidas
separadamente do repositório Git.

A reprodução integral depende da disponibilidade
dos dados originais e das versões documentadas
das ferramentas utilizadas.

As experiências destinam-se exclusivamente
a ambientes privados, locais e autorizados.

## Síntese final das auditorias

A síntese consolida a revisão documental, o estado
da conformidade dos requisitos e as limitações
científicas identificadas.

- [Consultar a síntese final das auditorias](docs/decisions/final-audit-summary.md)

O encerramento documental não implica a demonstração
integral da eficácia de segurança nem a reprodução
independente de todas as experiências.
