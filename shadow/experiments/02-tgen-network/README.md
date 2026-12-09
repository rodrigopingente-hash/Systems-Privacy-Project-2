# Experiência 02 — Geração de tráfego com Shadow e TGen

## 1. Objetivo

Validar a integração do gerador de tráfego TGen com
o simulador Shadow e avaliar a repetibilidade dos
resultados num cenário experimental controlado.

Esta experiência não utiliza ainda a rede Tor.

## 2. Ambiente experimental

- Ubuntu 24.04 LTS sobre WSL2.
- Shadow v3.3.0.
- TGen v1.1.2.
- Python 3.12.3.
- Seed: 42.
- Paralelismo: 2.

O TGen foi selecionado de acordo com a revisão
utilizada nos testes de integração do Shadow v3.3.0.

## 3. Configuração da rede

A experiência foi adaptada do exemplo oficial
traffic-generation do Shadow.

A rede é constituída por cinco clientes TGen e um
servidor TGen, utilizando uma topologia simulada
com um único nó de rede.

Parâmetros:

- Duração simulada: 600 segundos.
- Largura de banda de download: 140 Mbit/s.
- Largura de banda de upload: 18 Mbit/s.
- Latência: 50 ms.
- Probabilidade de perda de pacotes: 1%.
- Porta do servidor: 8888.
- Streams por cliente: 10.
- Dados enviados por stream: 1 MiB.
- Dados recebidos por stream: 1 MiB.
- Captura de tráfego PCAP ativa.

Os ficheiros GraphML originais foram preservados.
A configuração Shadow foi adaptada para controlar
a seed, o paralelismo, os caminhos dos ficheiros
e a captura de tráfego.

## 4. Execução

A partir do diretório desta experiência:

    ./run.sh run-01
    ./run.sh run-02

O script impede a reutilização de identificadores
quando os respetivos resultados ou logs já existem.

Para validar as duas experiências:

    python3 validate.py

A validação requer os resultados completos das
duas execuções no diretório runs/.

## 5. Resultados

Foram realizadas duas execuções com parâmetros
experimentais iguais.

Em cada execução:

- 50 streams concluídos pelos clientes.
- 50 streams confirmados pelo servidor.
- Nenhum erro de stream identificado.
- 12 ficheiros PCAP produzidos.

As duas execuções apresentaram:

- 12 de 12 capturas PCAP idênticas.
- Estatísticas internas do Shadow idênticas.
- 63 de 63 verificações automáticas aprovadas.
- 64 de 64 ficheiros com integridade confirmada
  relativamente aos manifestos SHA-256.

## 6. Armazenamento dos resultados

Os resultados completos encontram-se no diretório
runs/ do ambiente experimental Linux.

As duas execuções ocupam aproximadamente 496 MiB.

Os ficheiros de configuração, scripts, manifestos
SHA-256, estatísticas e evidências selecionadas
são mantidos no repositório Git.

As capturas PCAP e os restantes resultados
volumosos são preservados separadamente.

## 7. Limitações

A repetibilidade foi demonstrada para duas
execuções da mesma configuração e no mesmo ambiente.

Os resultados não demonstram determinismo universal
do Shadow nem garantem resultados idênticos noutros
sistemas operativos ou configurações.

O ambiente WSL2 apresenta avisos relacionados com
TSC, CPUID e emulação de instruções aleatórias.

O registo principal original da primeira execução
foi substituído durante uma tentativa de reutilização
do diretório de resultados.

A tentativa foi recusada pelo Shadow e os resultados
da primeira simulação permaneceram disponíveis.

A integridade dos resultados foi registada após
esse incidente e confirmada nas verificações seguintes.

As capturas PCAP foram comparadas byte a byte e
através de SHA-256, mas a estrutura individual dos
pacotes ainda não foi validada por um descodificador.

## 8. Referências

Shadow:
https://github.com/shadow/shadow

TGen:
https://github.com/shadow/tgen

Exemplo de referência:
examples/docs/traffic-generation

Shadow commit:
5a05740bad995b6dbb90b8a16effecf59eceee09

TGen commit:
816d68cd3d0ff7d0ec71e8bbbae24ecd6a636117
