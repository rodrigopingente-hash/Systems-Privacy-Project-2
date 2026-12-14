# Diagnóstico de captura Docker

## Objetivo

Validar a cadeia de captura e processamento de
tráfego sintético na rede Tor privada.

## Configuração

- Rede Docker interna testing-tor.
- Cliente client1.
- Interface loopback.
- Porta SOCKS 9050.
- Servidor Web privado.
- Captura limitada temporalmente.

## Resultados

- Resposta HTTP 200.
- Transferência de 896 bytes na validação inicial.
- 14 pacotes capturados.
- Zero pacotes descartados pelo kernel.
- PCAP de 2449 bytes.
- Integridade SHA-256 validada.
- Extração de timestamps e IPAT validada.
- Interpretação Ethernet, IPv4 e TCP validada.

## Limitações

A captura corresponde à interface loopback
do cliente e tem finalidade de diagnóstico.

Não foi realizada uma captura simultânea no exit.

Esta experiência não demonstra correspondência
entre fluxos Tor nem eficácia de correlação.

O ficheiro PCAP original permanece em data/raw,
fora do controlo de versões Git.
