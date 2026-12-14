# Estado das lacunas experimentais

## Infraestrutura Tor

A rede Docker foi implementada e validada.

A simulação piloto Shadow foi concluída.

A simulação de maior duração foi interrompida
devido a limitações de armazenamento.

## Correlação

A extração de IPAT e as três métricas foram
implementadas e avaliadas em dados sintéticos.

A avaliação integrada de identificação de
comunicações correspondentes permanece pendente.

## Padding

As três estratégias foram implementadas e
validadas em capturas PCAP sintéticas.

A eficácia contra a correlação não foi demonstrada.

## Lab 8

O cliente, os componentes de referência e o
servidor HTTP de controlo foram validados.

A execução integrada do ataque N-1 e o respetivo
resultado experimental permanecem pendentes.

## Defesas N-1

Dummy Messages e Heartbeat foram implementados
e avaliados funcionalmente.

A integração completa do Heartbeat permanece pendente.

A eficácia das defesas contra o ataque N-1
não foi demonstrada.

## Artigo científico

As conclusões devem distinguir resultados
experimentais, modelos teóricos e hipóteses.

Não devem ser apresentadas como demonstradas
propriedades que não foram avaliadas.

A consolidação documental não equivale ao
cumprimento integral dos requisitos experimentais.


## Atualizacao apos o reforco experimental

### Correlacao

Foram acrescentadas avaliacoes de robustez,
caracterizacao de capturas Shadow e classificacao
binaria de pares sinteticos.

Foram calculados TPR, FPR, accuracy, precision,
F1 e AUC em dados sinteticos.

A identificacao experimental de fluxos Tor
correspondentes permanece por demonstrar.

### Padding

Foram realizadas 2700 avaliacoes adicionais
de estabilidade das estrategias de padding.

A preservacao de pacotes, o overhead e as
alteracoes das distribuicoes temporais foram
avaliados.

A eficacia contra a correlacao de fluxos Tor
permanece por demonstrar.

### Defesas N-1

O HeartbeatObserver foi implementado e validado
atraves de testes deterministicos e 30 experiencias
TCP localhost.

A entrega normal foi validada no percurso
cliente, proxy, mix e receiver com threshold 5.

A resposta perante expiracao inclui um alerta
de indisponibilidade e o registo de entregas tardias.

As mensagens artificiais foram integradas no mix,
com preservacao das cinco mensagens originais
e overhead de 40% para duas mensagens adicionais.

Continuam pendentes:

- Baseline experimental do ataque N-1.
- Demonstracao de mitigacao do ataque.
- Indistinguibilidade das mensagens artificiais.
- Heartbeats periodicos autonomos.
- Ausencia e atraso no percurso completo do mix.
- Overhead continuo do Heartbeat.

### Interpretacao

A consolidacao funcional nao substitui
a demonstracao experimental de seguranca.

Os resultados devem ser apresentados no artigo
de acordo com o respetivo alcance experimental.
