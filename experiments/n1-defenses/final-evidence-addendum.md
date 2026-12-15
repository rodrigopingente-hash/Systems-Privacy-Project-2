# Defesas N-1 — Aditamento à avaliação científica

## Enquadramento

Este documento complementa consolidated-evidence.md
e final-assessment.md, preservando os registos
históricos das experiências anteriores.

## Evidências funcionais

A avaliação inclui 1400 avaliações sintéticas:
500 relativas a Dummy Messages e 900 a Heartbeat.

A validação TCP de Dummy Messages confirmou
a preservação das cinco mensagens originais,
com overhead de 40% para duas mensagens adicionais.

O HeartbeatObserver passou 30 experiências TCP,
sem alertas duplicados.

A validação integrada da entrega normal apresentou
uma latência observada de aproximadamente 130.08 ms.

## Agendamento periódico

O modelo periódico foi validado com relógio simulado.

Foram registados três heartbeats, uma conclusão
normal, duas expirações e dois alertas.

Foi também registada uma entrega tardia.

Não existem eventos pendentes no final da avaliação.

Esta validação não demonstra o funcionamento
de um emissor autónomo em rede.

## Atualização do contexto experimental

Existe um registo académico adicional do Lab 8 em:

experiments/lab8/experimental-evidence.md

A existência desse registo não estabelece uma
taxa de sucesso experimental representativa
nem uma avaliação comparativa das contramedidas.

## Limitações restantes

- Mensagens artificiais distinguíveis.
- Emissão periódica autónoma em rede por validar.
- Ausência e atraso no percurso completo por validar.
- Overhead contínuo de Heartbeat por medir.
- Eficácia das contramedidas por demonstrar.
- Melhoria efetiva do anonimato por demonstrar.

## Conclusão

As evidências sustentam a validade funcional
dos mecanismos nos cenários avaliados.

Os resultados permitem discutir preservação
de mensagens, overhead, latência, deteção
de indisponibilidade e falsos alarmes.

Não sustentam conclusões de superioridade
global em termos de segurança ou anonimato.
