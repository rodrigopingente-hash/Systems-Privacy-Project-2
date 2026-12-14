# Avaliação da estabilidade experimental do padding

## Metodologia

Foram realizadas 2700 avaliações sintéticas,
distribuídas por 27 grupos experimentais.

Cada grupo contém 100 repetições.

Foram preservadas 300 baselines, com 150 eventos
originais por repetição e uma janela de 30 segundos.

A seed principal foi 20261215.

A geração dos perfis originais e do Random Padding
utilizou fluxos pseudoaleatórios separados.

Foram calculados intervalos de confiança aproximados
de 95% para as médias, utilizando a distribuição
t de Student.

## Resultados de intensidade média

| Perfil | Estratégia | Overhead (%) | Redução do IPAT máximo (%) |
|---|---|---:|---:|
| Regular | Random | 59.71 | 0.75 |
| Regular | Constant | 0.00 | 0.00 |
| Regular | Adaptive | 0.00 | 0.00 |
| Bursty | Random | 61.17 | 45.58 |
| Bursty | Constant | 46.67 | 85.42 |
| Bursty | Adaptive | 30.00 | 83.33 |
| Random | Random | 59.51 | 30.69 |
| Random | Constant | 11.36 | 48.74 |
| Random | Adaptive | 8.59 | 55.02 |

## Interpretação

No perfil Bursty, o modelo adaptativo apresentou
uma redução relativa do overhead de aproximadamente
35.71% face ao modelo Constant-rate, com uma perda
de aproximadamente 2.08 pontos percentuais na
redução do IPAT máximo.

No perfil Random, o modelo adaptativo apresentou
simultaneamente menor overhead e maior redução
do IPAT máximo na configuração média.

No perfil Regular, Random Padding apresentou
overhead elevado e reduzida alteração do maior IPAT.

Os valores negativos da redução do coeficiente
de variação representam aumentos da variabilidade
relativa dos intervalos temporais.

Os resultados são empiricamente consistentes com
os obtidos na experiência anterior de 30 repetições.

## Limitações

- Dados exclusivamente sintéticos.
- Tamanho uniforme dos eventos no modelo de bytes.
- Intensidades sem equivalência obrigatória de overhead.
- Modelo adaptativo offline simplificado.
- Constant-rate baseado no preenchimento de slots.
- Intervalos de confiança aproximados e marginais.
- Ausência de testes de superioridade entre estratégias.
- Ausência de correção para comparações múltiplas.
- Estatística KS utilizada apenas descritivamente.
- Ausência de avaliação de eficácia em Tor.

A redução dos intervalos máximos e a alteração
das distribuições não demonstram, por si só,
uma melhoria do anonimato.

## Reprodutibilidade

Script:
padding/scripts/evaluate_padding_stability.py

Resultados:
results/metrics/padding/stability/

Figuras:
results/figures/padding/stability/
