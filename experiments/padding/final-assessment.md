# Avaliação científica consolidada do padding

## Metodologia

A versão corrigida das experiências constitui a
referência principal para a avaliação científica.

Foram realizadas 810 avaliações, distribuídas por
27 grupos experimentais, com 30 repetições por grupo.

Foram preservadas 90 baselines e 540 resultados
determinísticos. As 270 avaliações de Random Padding
foram repetidas com fluxos pseudoaleatórios separados.

## Resultados de intensidade média

| Perfil | Estratégia | Overhead (%) | Redução do intervalo máximo (%) |
|---|---|---:|---:|
| Regular | Random | 60.42 | 0.81 |
| Regular | Constant | 0.00 | 0.00 |
| Regular | Adaptive | 0.00 | 0.00 |
| Bursty | Random | 61.69 | 43.86 |
| Bursty | Constant | 46.67 | 85.41 |
| Bursty | Adaptive | 30.00 | 83.33 |
| Random | Random | 59.53 | 30.00 |
| Random | Constant | 11.51 | 49.80 |
| Random | Adaptive | 8.42 | 55.84 |

## Validação em PCAP

As três estratégias foram validadas numa captura
sintética de 150 pacotes originais.

Random adicionou 101 pacotes, Constant adicionou 70
e Adaptive adicionou 45.

Todos os pacotes originais foram preservados.
A ordem cronológica foi validada.
A captura original permaneceu inalterada.

## Interpretação

Adaptive Padding apresenta um compromisso favorável
entre overhead e redução dos intervalos máximos
nos perfis Bursty e Random, nas configurações médias.

Random Padding apresenta um custo elevado no perfil
Regular, com reduzida alteração do intervalo máximo.

Os resultados dependem do perfil temporal original.

## Limitações

A redução do intervalo máximo não constitui uma
medida direta de eficácia contra correlação.

As intensidades das estratégias não representam
necessariamente níveis equivalentes de overhead.

A igualdade entre overhead de pacotes e de bytes
resulta do tamanho uniforme dos pacotes sintéticos.

O modelo adaptativo utiliza conhecimento offline
dos intervalos e não reproduz integralmente uma
implementação de padding adaptativo em tempo real.

A separação dos fluxos pseudoaleatórios não constitui
uma demonstração formal de independência estatística.

Não foi demonstrada uma melhoria do anonimato em Tor.

## Conclusão

As três estratégias encontram-se funcionalmente
implementadas e caracterizadas quanto ao overhead
e à alteração das propriedades temporais.

A eficácia contra ataques de correlação permanece
uma limitação experimental do trabalho.
