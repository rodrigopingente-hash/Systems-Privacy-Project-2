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

Não foi concluída uma avaliação experimental
integral do ataque N-1.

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
