# Experiência 03 — Rede integrada Tor + TGen

## Objetivo

Validar o funcionamento integrado do simulador Shadow, da rede Tor e do gerador de tráfego TGen, bem como avaliar a repetibilidade experimental das capturas de tráfego produzidas.

## Ambiente experimental

- Ubuntu 24.04 LTS sobre WSL2;
- Shadow v3.3.0;
- Tor v0.4.8.18;
- TGen v1.1.2;
- Python 3.12.3.

## Arquitetura

A experiência foi adaptada do exemplo oficial de integração Tor + TGen disponibilizado pelo projeto Shadow.

A rede é constituída por uma autoridade de diretório, dois exit relays, quatro relays intermédios, um cliente direto, um cliente Tor e um servidor TGen.

O cliente direto comunica diretamente com o servidor. O cliente Tor utiliza o proxy SOCKS local para estabelecer comunicação através da rede Tor simulada.

## Metodologia

Foram realizadas duas execuções independentes, mantendo a configuração experimental, a seed, as identidades criptográficas, os executáveis e os parâmetros de geração de tráfego.

A duração de cada simulação foi de 30 minutos simulados.

O script run.sh impede a substituição de execuções e logs existentes.

A integridade dos resultados foi verificada através de manifestos SHA-256.

## Resultados

Em ambas as execuções:

- Os oito processos Tor concluíram o bootstrap a 100%;
- O cliente direto realizou dez transferências com sucesso;
- O cliente Tor realizou dez transferências com sucesso;
- O servidor registou vinte transferências bem-sucedidas;
- Não foram registados erros de transferência TGen;
- Foram produzidas vinte capturas PCAP;
- O Shadow terminou com código de saída zero.

Os instantes simulados de conclusão do bootstrap coincidiram nas duas execuções.

As vinte capturas PCAP correspondentes apresentaram igualdade binária entre execuções. Os ficheiros sim-stats.json também apresentaram conteúdo idêntico.

## Repetição da experiência

Num ambiente Linux preparado com as versões indicadas e com os ficheiros de configuração e templates experimentais disponíveis:

```bash
./run.sh run-01
./run.sh run-02
python3 validate.py
```

As execuções devem utilizar diretórios de resultados ainda inexistentes.

O validador automático verifica o bootstrap, as transferências, a utilização do proxy SOCKS, os ficheiros PCAP e a igualdade das estatísticas internas.

## Limitações

Foram registados 29 avisos do Shadow em cada execução, incluindo limitações relacionadas com a frequência TSC, a emulação CPUID e o acesso a ficheiros do sistema.

Os resultados demonstram repetibilidade nas condições testadas, mas não garantem determinismo universal, portabilidade entre ambientes ou escalabilidade para redes de maior dimensão.

A análise detalhada dos pacotes e a avaliação dos mecanismos de correlação de tráfego serão realizadas em fases posteriores.

As identidades criptográficas utilizadas pertencem exclusivamente à rede experimental e não devem ser utilizadas na rede Tor pública.

## Organização e preservação dos resultados

O repositório Git contém os scripts, as configurações experimentais não sensíveis, as estatísticas e as evidências selecionadas das duas execuções.

A experiência completa encontra-se preservada localmente no diretório `data/raw/03-tor-tgen-network/`, excluído do controlo de versões.

Esta cópia inclui os templates, as identidades criptográficas experimentais, os ficheiros PCAP, os estados internos do Tor e os manifestos de integridade.

Foram preservados 1000 ficheiros abrangidos pelo manifesto SHA-256, cuja integridade foi confirmada após a transferência.

Para repetir a experiência com todos os artefactos disponíveis, deverá ser utilizada uma cópia de trabalho da experiência completa num ambiente Linux, sem substituir as execuções originais.

Os templates originais podem ser obtidos a partir do exemplo `examples/docs/tor` do Shadow v3.3.0, commit `5a05740bad995b6dbb90b8a16effecf59eceee09`.

A reconstrução requer a adaptação dos caminhos relativos nos templates, conforme a estrutura experimental adotada. Esta reconstrução a partir de um novo clone ainda não foi validada de forma independente.

A exclusão das identidades privadas e dos resultados brutos do Git constitui uma medida preventiva de segurança e de gestão da dimensão do repositório.

## Conclusão

A integração entre Shadow, Tor e TGen foi validada funcionalmente. A repetibilidade observada estabelece uma base experimental controlada para as fases seguintes do projeto.
