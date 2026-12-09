# Instalação e validação do TGen

## Objetivo

Instalar e validar o gerador de tráfego TGen para
utilização nas experiências com o simulador Shadow.

## Seleção da versão

Versão: v1.1.2

Commit:
816d68cd3d0ff7d0ec71e8bbbae24ecd6a636117

Esta revisão corresponde à utilizada nos testes
de integração do Shadow v3.3.0.

## Compilação

A compilação foi realizada em Ubuntu 24.04 LTS,
sobre WSL2, utilizando GCC e CMake.

Comandos utilizados:

    cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$HOME/.local"
    cmake --build build --parallel 4
    cmake --install build

A configuração, compilação e instalação terminaram
com código de saída zero.

Não foram efetuadas alterações ao código-fonte.

## Validação nativa

Foram executados os testes de modelos de Markov
e os testes de integração disponibilizados pelo TGen.

Resultados:

- Distribuição normal: 2/2.
- Distribuição lognormal: 2/2.
- Distribuição exponencial: 2/2.
- Distribuição Pareto: 2/2.
- Teste de integração singlefile: 10/10 streams.
- Teste de integração web: 20/20 streams.

Os oito resultados dos modelos de Markov coincidiram
com os ficheiros de referência.

Os dois testes de integração terminaram com sucesso.

## Validação no Shadow

A integração com o Shadow foi validada através
da experiência 02-tgen-network.

Foram realizadas duas simulações, cada uma com
cinco clientes e um servidor TGen.

Cada simulação concluiu 50 streams.

As 12 capturas PCAP correspondentes e as estatísticas
internas apresentaram conteúdo idêntico.

## Limitações

Os testes do TGenTools não foram executados nesta
etapa, por não serem necessários para a validação
funcional do gerador de tráfego.

A utilização de WSL2 permanece uma decisão
experimental sujeita a validação.

A repetibilidade observada não demonstra
determinismo universal.

## Referências

https://github.com/shadow/tgen
https://github.com/shadow/shadow
