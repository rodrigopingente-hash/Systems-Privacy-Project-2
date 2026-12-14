# Avaliação consolidada do Lab 8

## Componentes implementados

- Cliente TCP experimental.
- Componentes de referência do professor.
- Servidor HTTP de controlo.
- Modelo matemático do conjunto de anonimato.
- Simulação estatística Monte Carlo.

## Evidências experimentais

A comunicação normal através do proxy foi validada.

A interface HTTP foi validada separadamente.

O modelo matemático considera um conjunto de
candidatos indistinguíveis e equiprováveis.

A simulação Monte Carlo caracteriza o comportamento
esperado sob as hipóteses desse modelo.

## Limitações

O servidor de controlo não implementa o ataque N-1.

A simulação estatística não demonstra a execução
integrada de um ataque contra o threshold mix.

Não existe uma taxa experimental de sucesso do
ataque que permita estabelecer uma baseline real
para comparar as defesas.

Os resultados teóricos não substituem essa baseline.

## Implicações para a avaliação das defesas

Os mecanismos defensivos podem ser avaliados quanto
à preservação de mensagens, overhead, latência,
deteção de interrupções e falsos alarmes.

A eficácia contra o ataque N-1 completo permanece
por demonstrar.
