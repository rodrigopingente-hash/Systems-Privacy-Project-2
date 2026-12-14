# Síntese científica dos mecanismos defensivos

## Dummy Messages

Foram realizadas 500 experiências sintéticas.

Todas as mensagens originais foram preservadas.

A introdução de uma, duas, três e cinco
mensagens artificiais num batch de cinco
mensagens legítimas produziu overheads
de 20%, 40%, 60% e 100%, respetivamente.

## Heartbeat

Foram realizadas 900 avaliações funcionais.

Para timeouts de 1, 2 e 5 segundos,
as taxas de falsos alarmes foram,
respetivamente, 48,5%, 37% e 10%.

Todas as interrupções simuladas foram
detetadas por construção do modelo.

O aumento do timeout de 1 para 5 segundos
reduziu os falsos alarmes em 38,5 pontos
percentuais, aumentando cinco vezes
o tempo de deteção simulado.

## Interpretação

Os resultados ilustram um compromisso
entre rapidez de deteção e falsos alarmes.

A distribuição dos atrasos foi definida
artificialmente e não estimada a partir
de medições de uma rede real.

As taxas obtidas dependem dessa distribuição
e da proporção de cenários experimentais.

## Limitações

- Ausência de integração das defesas no mix.
- Ausência de validação através do proxy.
- Mensagens artificiais distinguíveis.
- Tempos de deteção definidos pelo modelo.
- Ausência de avaliação do ataque N-1.
- Ausência de demonstração de melhoria do anonimato.
- Ausência de medição independente da latência.
- Figuras ainda por inspecionar visualmente.

## Estado

A implementação e a avaliação funcional
dos modelos estão concluídas.

A validação integral das defesas no sistema
de anonimato permanece pendente.

Os resultados não devem ser apresentados
como demonstração de eficácia contra N-1.
