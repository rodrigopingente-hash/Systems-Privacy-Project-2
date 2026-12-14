# Padding e Chaff Traffic

## Objetivo

Avaliar mecanismos de protecao da privacidade
atraves da introducao offline de trafego artificial.

## Estrategias previstas

- Random Padding.
- Constant-Rate Padding.
- Adaptive Padding.

## Infraestrutura

O modulo pcap_utils permite:

- Ler capturas sinteticas.
- Validar a ordenacao temporal.
- Combinar pacotes sem modificar os originais.
- Escrever novos ficheiros PCAP.
- Impedir a substituicao de capturas existentes.
- Calcular overhead em pacotes e bytes.

## Ambiente

Python 3.12 e Scapy.

Utiliza-se o ambiente virtual de correlacao
ja instalado e validado anteriormente.

## Limitacoes

A validacao inicial utiliza capturas Ethernet
sinteticas, sem comunicacao em rede.

O overhead em bytes considera os bytes
serializados dos pacotes, nao todos os custos
de transmissao na rede.

A preservacao de metadados de outros formatos
PCAP e tipos de enlace ainda nao foi validada.

As estrategias de padding ainda nao foram
implementadas nesta etapa.
