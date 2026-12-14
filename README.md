# Projeto 2 de Privacidade de Sistemas — Ameaças ao Anonimato

## Enquadramento

Este projeto investiga as ameaças ao anonimato em sistemas
de comunicação anónima e avalia possíveis contramedidas
através de experiências controladas e reproduzíveis.

## Objetivos

- Construir uma rede Tor privada de testes.
- Simular redes Tor utilizando o Shadow.
- Avaliar técnicas de correlação de tráfego.
- Investigar e implementar um método alternativo de correlação.
- Avaliar estratégias de traffic padding.
- Estudar o ataque N-1 e os respetivos mecanismos de defesa.

## Princípios experimentais

- Utilização de ambientes experimentais controlados.
- Reprodutibilidade das configurações e experiências.
- Preservação dos dados experimentais originais.
- Avaliação quantitativa dos ataques e mecanismos de defesa.
- Análise crítica dos resultados e das limitações experimentais.
- Fundamentação das decisões através de literatura científica.

## Estado do projeto

Rede Tor experimental implementada e validada, incluindo a reconstrução automatizada de uma segunda instância.

## Ambiente de desenvolvimento

Consultar docs/environment/versions.txt.


## Documentação técnica

- [Rede Tor experimental e instruções de reconstrução](tor-testnet/README.md)

## Rede Tor simulada com Shadow

Foram implementadas e validadas experiências com:

- Rede HTTP simples.
- Geração de tráfego com TGen.
- Integração Tor e TGen.
- Rede Tor à escala de 1% com Tornettools.

A experiência piloto de 1% foi concluída. Uma execução
de maior duração foi interrompida por limitações de
armazenamento, tendo sido preservadas as evidências
e uma amostra das capturas.

Consultar shadow/experiments/04-tornet-1percent/README.md
para os resultados, limitações e localização dos dados.

