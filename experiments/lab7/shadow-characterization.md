# Caracterização das capturas Shadow Tor/TGen

## Objetivo

Caracterizar individualmente as capturas da
primeira execução completa da experiência
Shadow Tor/TGen.

## Metodologia

Foram analisadas as capturas PCAP disponíveis
nas interfaces dos dez hosts simulados.

Os timestamps foram processados utilizando
representação decimal antes do cálculo dos IPAT.

Foram preservados os intervalos iguais a zero.

A integridade dos ficheiros originais foi
verificada através de SHA-256.

## Resultados

| Indicador | Valor |
|---|---:|
| Capturas analisadas | 20 |
| Capturas não vazias | 11 |
| Capturas vazias | 9 |
| Pacotes | 147578 |
| IPAT | 147567 |
| IPAT iguais a zero | 131991 |
| Percentagem de IPAT nulos | 89.44% |
| Capturas com amostra mínima e variabilidade | 11 |

## Interpretação

A elevada frequência de intervalos nulos
constitui uma característica relevante
dos dados experimentais.

Os valores repetidos podem influenciar
métricas baseadas em ordenação, como Spearman.

A caracterização não estabelece uma relação
causal entre os timestamps repetidos e
o desempenho das métricas.

## Limitações

Foi caracterizada uma única execução.

As capturas de interfaces completas podem
agregar comunicações distintas.

A resolução declarada no cabeçalho PCAP
não garante igual precisão temporal efetiva.

Não foi estabelecida correspondência
entre fluxos independentes.

Os totais representam observações nas
interfaces capturadas, não pacotes únicos
em toda a rede.

Não foi demonstrada eficácia de correlação.

## Reprodutibilidade

Scripts:

- correlation/scripts/characterize_shadow_captures.py
- correlation/scripts/plot_shadow_characterization.py

Resultados:

- results/metrics/lab7/shadow-capture-characterization.json
- results/figures/lab7/shadow-capture-characterization.png
- results/figures/lab7/shadow-capture-characterization.pdf
