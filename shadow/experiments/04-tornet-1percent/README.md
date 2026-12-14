# Rede Tor simulada à escala de 1%

## Objetivo

Construir uma rede Tor experimental através do Tornettools,
utilizando dados de outubro de 2026, e produzir capturas de
tráfego para posterior avaliação de ataques de correlação.

## Ambiente

- Ubuntu 24.04 LTS sobre WSL2.
- Shadow 3.3.0.
- Tor 0.4.8.18.
- TGen 1.1.2.
- Tornettools e OnionTrace com revisões Git fixadas.
- Python 3.12.3.
- Seed experimental: 42.

As versões, revisões e dependências encontram-se documentadas
em docs/environment/tornettools-environment.txt.

## Preparação dos dados

Foram utilizados consensos e descritores Tor de outubro
de 2026, estatísticas Tor Metrics e dados OnionPerf.

O processamento identificou 11221 relays distintos e uma
mediana de 9112 relays.

Dos 17 ficheiros OnionPerf disponíveis, dois apresentaram
erros de descompressão. Os restantes 15 foram utilizados
numa segunda execução do staging, concluída com sucesso.

Os dados OnionPerf disponíveis abrangiam apenas os últimos
quatro dias do mês. Consequentemente, não são considerados
representativos de todo o mês de outubro.

Os ficheiros originais inválidos foram preservados localmente.

## Geração da rede

A configuração utilizou network_scale=0.01,
process_scale=0.01, server_scale=0.1 e load_scale=1.0.

A rede gerada contém:

| Componente | Quantidade |
|---|---:|
| Autoridades de diretório | 3 |
| Relays | 90 |
| Clientes de tráfego | 100 |
| Clientes TorPerf | 100 |
| Servidores | 10 |
| Total de hosts | 303 |
| Processos Tor | 293 |
| Processos OnionTrace | 293 |
| Processos TGen | 210 |
| Total de processos | 796 |

Os 90 relays correspondem aproximadamente a 0,988% da
mediana de relays observada nos dados de origem.

## Experiência piloto

A experiência piloto utilizou uma duração virtual de
420 segundos, quatro threads de simulação e captura PCAP
em todos os hosts.

A geração de tráfego começou aos 300 segundos, deixando
120 segundos de atividade após a fase inicial de bootstrap.

A execução terminou com código de saída zero.

| Indicador | Resultado |
|---|---:|
| Duração virtual | 420 s |
| Duração real | 303,81 s |
| Hosts configurados | 303 |
| Processos Tor com bootstrap completo | 285/293 |
| Clientes Tor com bootstrap completo | 200/200 |
| Eventos TGen stream-success | 20640 |
| Eventos TGen stream-error | 62 |
| Capturas PCAP | 606 |
| Capturas com dados além do cabeçalho | 596 |
| Volume das capturas | 34603256829 bytes |

Os eventos TGen são contagens de registos e não uma
contagem de fluxos únicos.

Oito relays não apresentaram bootstrap completo nos logs.
A causa não foi demonstrada.

A execução terminou sem erros no log principal do Shadow,
mas apresentou 778 avisos, incluindo um aviso de memória
disponível reduzida.

## Experiência de maior duração

Foi preparada uma experiência de 3600 segundos virtuais,
mantendo a topologia e selecionando 237 hosts para captura.

Uma primeira configuração foi rejeitada pelo Shadow devido
ao uso incorreto do campo options. A configuração corrigida
utiliza host_options.

A execução foi interrompida por insuficiência de armazenamento.

O mecanismo inicial de encerramento não terminou todos os
processos descendentes, tendo sido necessário identificar
e terminar explicitamente o grupo de processos residual.

O último progresso registado foi de 21 minutos e 43,767
segundos virtuais, aproximadamente 36% da duração prevista.

Esta execução é considerada incompleta e não deve ser
apresentada como uma simulação de 60 minutos concluída.

## Preservação e recuperação

Foram inventariados 474 ficheiros PCAP, com um volume
aproximado de 387,979 GiB.

Uma amostragem por grupos, utilizando seed 42, selecionou
10 clientes, cinco relays e três servidores, preservando
as duas interfaces de cada host.

Foram preservados 36 ficheiros PCAP:

- 33 estruturalmente válidos;
- três com cabeçalhos inválidos;
- 37365063 registos de pacotes estruturalmente válidos.

Os três ficheiros inválidos correspondem a interfaces
loopback de servidores.

Após autorização explícita, foram eliminadas as restantes
438 capturas, libertando aproximadamente 346,8 GiB no Linux.

O disco virtual WSL2 foi posteriormente compactado:

| Indicador | Valor |
|---|---:|
| Disco virtual antes | 443,29 GiB |
| Disco virtual depois | 96,39 GiB |
| Redução | 346,90 GiB |
| Espaço livre final no Windows | 412,74 GiB |

Os 36 hashes das capturas preservadas foram verificados
com sucesso após a compactação.

A experiência piloto permaneceu preservada.

## Localização dos dados brutos

Os resultados brutos permanecem no sistema de ficheiros
nativo do Ubuntu, em:

~/systems-privacy/experiments/04-tornet-1percent/

As diretorias relevantes são:

- network/shadow.data-pilot/
- network/shadow.data-full/

Os dados originais do Tor Metrics encontram-se em:

~/systems-privacy/data/tor-metrics/2026-10/

Os dados brutos não são incluídos no Git devido à sua
dimensão e à presença de material criptográfico experimental.

Os manifestos originais referem-se à estrutura local
da experiência, não à estrutura reorganizada no Git.

## Limitações e validade experimental

A experiência piloto demonstra a execução funcional da
rede de 1%, mas não estabelece a sua representatividade
estatística para todas as condições da rede Tor real.

A execução de maior duração não foi concluída.

A estimativa inicial do armazenamento necessário foi
insuficiente para o volume de tráfego efetivamente gerado.

A amostra preservada não garante pares de tráfego
correspondentes e não constitui, isoladamente, uma base
de verdade para avaliar ataques de correlação.

A validação estrutural de PCAP não equivale à validação
dos protocolos ou à identificação de fluxos únicos.

A utilização de WSL2 permanece uma limitação do ambiente,
incluindo avisos relacionados com determinismo do Shadow.

A reprodução independente da configuração completa de
1% ainda não foi demonstrada.

As experiências de correlação deverão utilizar capturas
com correspondência de tráfego verificável e distinguir
resultados controlados de resultados exploratórios.
