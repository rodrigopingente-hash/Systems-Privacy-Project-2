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

Foi apresentada uma execução experimental local
do ataque N-1, com resultado registado e logs
preservados. A generalização do resultado e a
avaliação comparativa das defesas permanecem pendentes.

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

- Avaliação repetida e comparativa do baseline N-1.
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


## Atualização final da conformidade

### Capturas Docker

Foram preservadas capturas diagnósticas do cliente
e do exit, acompanhadas por evidências Wireshark.

As capturas são sequenciais e não demonstram
correspondência entre fluxos.

### Correlação

A avaliação Top-1 foi realizada com dados sintéticos.

A identificação de fluxos Tor correspondentes
permanece por demonstrar.

### Padding

Os modelos temporais foram aplicados a uma captura
Shadow através de uma representação offline.

A geração de PCAP Tor modificados e a comparação
com o exit inalterado permanecem pendentes.

### Lab 8

A implementação e as evidências experimentais
foram versionadas nos commits 249dfe4 e 4ac33a8.

A documentação de reprodução necessita de revisão.

### Defesas

O agendamento periódico de heartbeats foi validado
com relógio simulado.

Não foi demonstrada emissão autónoma em rede,
indistinguibilidade das mensagens artificiais ou
mitigação efetiva do ataque.

## Atualização complementar das evidências defensivas

O serviço autónomo de heartbeats foi validado
através de transporte TCP local e relógio monotónico.

Foi quantificado o custo aplicacional nominal
em condições normais.

A integração integral do serviço autónomo na rede
de mistura permanece por demonstrar.

A avaliação complementar das mensagens artificiais
permitiu caracterizar a latência aplicacional
e o volume adicional de dados.

Estas avaliações não demonstram uma melhoria
efetiva do anonimato nem a mitigação de ataques.

## Distinção entre limitações históricas e atuais

As referências anteriores à ausência de emissão
autónoma de heartbeats correspondem ao estado
experimental anterior à validação do serviço TCP.

A emissão autónoma foi posteriormente demonstrada
em TCP local, separadamente da rede de mistura.

Foi também quantificado o custo aplicacional nominal
em condições normais, sem contabilizar o overhead
integral dos protocolos de transporte e rede.

Permanecem por demonstrar a integração completa,
a eficácia de segurança e o custo contínuo
numa implantação integral da defesa.

A avaliação comparativa histórica apresenta
resultados incompletos e cinco logs de heartbeat
vazios, cuja causa não foi estabelecida.

Esses resultados não devem ser confundidos com
as avaliações funcionais posteriores.

Consultar:

- [Proveniência histórica](../../results/metrics/n1-defenses/comparative-run-01/provenance/README.md)
- [Validação autónoma](../../results/metrics/n1-defenses/heartbeat-service-tcp.json)
- [Latência aplicacional](../../results/metrics/n1-defenses/e2e-latency.json)
- [Matriz de evidência](article-evidence-matrix.md)
