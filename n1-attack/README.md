# Lab 8 — Threshold Mix e análise N-1

## Objetivo

Estudar as limitações de anonimato de um Threshold Mix
num ambiente experimental local e controlado.

## Componentes originais

Os componentes disponibilizados pelo professor são
preservados na pasta reference/:

- mix_server.py: servidor Threshold Mix.
- proxy.py: intermediário experimental.
- receiver.py: recetor de lotes.

A integridade dos ficheiros é registada através
de um manifesto SHA-256.

## Ambiente

Python 3.12.3 em Ubuntu 24.04 através de WSL2.
Os componentes originais utilizam exclusivamente
a biblioteca padrão do Python.

## Configuração original

- Mix: 127.0.0.1:9000.
- Proxy: 127.0.0.1:9001.
- Threshold: 5 mensagens.
- Protocolo: JSON sobre TCP.

## Validação inicial

Foram executados oito testes automatizados,
todos concluídos com sucesso.

Os testes verificam principalmente a lógica
interna do Threshold Mix.

A comunicação integrada entre os componentes
ainda requer validação experimental.

## Limitações

O modelo utiliza mensagens JSON sem cifragem,
pseudónimos explícitos e filtragem no recetor.

Os resultados não devem ser extrapolados
diretamente para redes de anonimato reais.

Todas as experiências devem utilizar exclusivamente
participantes fictícios e mensagens sintéticas
num ambiente local controlado.
