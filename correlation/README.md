# Lab 7 — Correlação temporal de tráfego

## Objetivo

Implementar e avaliar métodos de correlação temporal
baseados nos intervalos entre pacotes consecutivos
(Inter-Packet Arrival Times — IPAT).

## Componentes

- src/ipat.py: extração de timestamps e cálculo de IPAT.
- src/metrics.py: Pearson e Cross-Correlation.
- src/analyze.py: interface de análise por linha de comandos.
- tests/: testes unitários e de integração.
- requirements.txt: dependências do ambiente experimental.

## Metodologia

Os timestamps são convertidos em valores relativos,
expressos em segundos, antes do cálculo dos IPAT.

O coeficiente de Pearson é calculado através da
biblioteca SciPy, utilizando sequências de igual comprimento.

A Cross-Correlation utiliza janelas completas da sequência
mais longa, procurando o maior coeficiente de Pearson
com sinal.

O deslocamento corresponde a posições na sequência
e não a uma duração temporal em segundos.

São exigidos pelo menos três valores IPAT para o cálculo
das métricas de correlação.

As sequências constantes são consideradas inadequadas
para o cálculo do coeficiente de Pearson.

## Utilização

A partir da raiz do repositório, com o ambiente
Python correspondente ativado:

    python correlation/src/analyze.py client.pcap exit.pcap

Para limitar os deslocamentos e guardar os resultados:

    python correlation/src/analyze.py client.pcap exit.pcap --max-lag 100 --output result.json

## Testes automatizados

    PYTHONPATH=correlation/src python -m pytest correlation/tests -v

A validação funcional inclui 34 testes:

- 11 testes de extração de timestamps e IPAT;
- 11 testes de Pearson e validação de sequências;
- 9 testes de Cross-Correlation;
- 3 testes de integração com PCAP sintéticos.

## Limitações

- Pearson exige sequências de igual comprimento.
- A Cross-Correlation não resolve diretamente inserções
  ou perdas de pacotes dispersas pela sequência.
- A pesquisa de múltiplas janelas pode produzir
  correlações elevadas por acaso.
- O custo computacional aumenta com o comprimento
  das sequências e o número de deslocamentos.
- Uma correlação elevada não demonstra, isoladamente,
  que dois fluxos pertencem à mesma comunicação.
- Os testes sintéticos demonstram correção funcional,
  mas não eficácia em condições experimentais Tor.

## Estado

Implementação e validação funcional concluídas.

A avaliação experimental nas redes Docker e Shadow
permanece pendente.
