# Primeira simulação autónoma no Shadow

## Objetivo

Validar o funcionamento básico do simulador Shadow e avaliar
preliminarmente a repetibilidade de uma transferência HTTP
em ambiente Ubuntu 24.04 LTS sobre WSL2.

## Configuração experimental

- Shadow: v3.3.0
- Topologia: 1_gbit_switch
- Hosts: um cliente e um servidor
- Protocolo: HTTP sobre TCP
- Duração simulada: 20 segundos
- Seed: 42
- Paralelismo: 2
- Conteúdo experimental: 65536 bytes
- Captura PCAP: ativa
- Número de execuções: 2

## Execução

A configuração utiliza caminhos absolutos específicos do
ambiente experimental original. Estes devem ser adaptados
quando a experiência for reproduzida noutra máquina.

Os diretórios de resultados não devem existir antes da
execução do Shadow.

    mkdir -p runs evidence
    set -o pipefail

    shadow --data-directory runs/run-01 shadow.yaml \
        2>&1 | tee evidence/run-01.log
    echo "SIMULATION_EXIT_CODE=$?" >> evidence/run-01.log

    shadow --data-directory runs/run-02 shadow.yaml \
        2>&1 | tee evidence/run-02.log
    echo "SIMULATION_EXIT_CODE=$?" >> evidence/run-02.log

    python3 validate.py

## Resultados

As duas transferências HTTP devolveram o código de estado 200.
O conteúdo recebido foi integralmente idêntico ao original.

As capturas PCAP correspondentes das duas execuções foram
comparadas byte a byte, não tendo sido identificadas diferenças.

As estatísticas internas do simulador também foram idênticas.

## Limitações

Foram identificados avisos relacionados com a emulação
de instruções do processador, a frequência TSC e o suporte
parcial de determinadas chamadas de sistema.

A igualdade dos resultados constitui evidência de
repetibilidade para esta configuração específica.

Não demonstra o determinismo geral do Shadow em WSL2,
nem garante resultados equivalentes em simulações Tor.

A utilização de apenas duas execuções limita a abrangência
da avaliação experimental.

A experiência não constitui um benchmark de desempenho.
