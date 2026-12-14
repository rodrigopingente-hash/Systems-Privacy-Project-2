# Avaliação dos custos de padding em Shadow

## Metodologia

Avaliação exclusivamente offline dos timestamps
de uma captura da rede Tor simples em Shadow.

Foram preservados os 10648 eventos originais.

Random: 3 eventos por segundo.
Constant-rate: 3 slots por segundo.
Adaptive: threshold de 0.5 segundos.

A janela Constant-rate foi prolongada em 1
microssegundo para incluir o último timestamp
original no intervalo semiaberto exigido
pela implementação.

O overhead de bytes foi estimado assumindo
156 bytes por evento artificial.

## Resultados

| Estratégia | Eventos adicionais | Overhead de pacotes (%) | Overhead estimado de bytes (%) | IPAT máximo (ms) |
|---|---:|---:|---:|---:|
| random | 2740 | 25.7325 | 3.5297 | 2426.4770 |
| constant | 2289 | 21.4970 | 2.9487 | 499.6670 |
| adaptive | 1524 | 14.3125 | 1.9632 | 746.3640 |

## Limitações

Não foram produzidos novos PCAP nem tráfego real.

O overhead de bytes é uma estimativa.

O modelo adaptativo utiliza conhecimento offline
dos intervalos entre eventos.

Não foi demonstrada eficácia contra correlação
nem melhoria efetiva do anonimato.

A captura original permaneceu inalterada.
