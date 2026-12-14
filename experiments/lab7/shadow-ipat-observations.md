# Observações experimentais — Shadow Tor + TGen

## Origem dos dados

Experiência 03-tor-tgen-network, execução run-01.

Foram analisadas seis capturas PCAP produzidas
pela rede Tor simulada.

## Validação

A extração de timestamps através do Scapy foi
comparada com a leitura independente dos registos
binários PCAP.

Os dois métodos apresentaram concordância no
número de pacotes e no número de timestamps
consecutivos idênticos.

## Observação

Verificou-se uma elevada concentração de IPAT
iguais a zero.

Os valores foram preservados sem introdução
artificial de atrasos ou remoção de intervalos.

## Limitações

A causa da concentração temporal não foi demonstrada.

O aviso do Scapy relativo ao encapsulamento Raw IP
não comprometeu os resultados de extração temporal
verificados nesta experiência.

As capturas incluem tráfego de diferentes direções,
comunicações e operações de controlo.

Esta validação não demonstra a eficácia dos
algoritmos de correlação nem estabelece
correspondência entre fluxos.

Os resultados não devem ser generalizados para
redes Tor reais.
