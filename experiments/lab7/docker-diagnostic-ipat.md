# Caracterização temporal das capturas Docker

## Objetivo

Validar a aplicação das funções de extração de
timestamps e cálculo de IPAT aos PCAP Docker
anteriormente inspecionados no Wireshark.

## Resultados

| Indicador | Cliente | Exit |
|---|---:|---:|
| Pacotes | 8 | 14 |
| IPAT | 7 | 13 |
| Duração observada (s) | 8.645427 | 4.086797 |
| IPAT médio (ms) | 1235.061 | 314.369 |
| IPAT mediano (ms) | 0.097 | 0.044 |
| IPAT máximo (ms) | 5510.416 | 4085.999 |
| IPAT iguais a zero (%) | 0 | 0 |

## Interpretação

A diferença entre média e mediana evidencia
intervalos de inatividade intercalados com
pacotes temporalmente próximos.

Não foram observados IPAT iguais a zero.

Nas experiências Shadow anteriores foram
observadas proporções superiores de IPAT nulos.

Contudo, as amostras, cargas e condições
experimentais não são diretamente comparáveis.

## Limitações

- Número reduzido de pacotes.
- Capturas sequenciais de diagnóstico.
- Presença de tráfego de manutenção Tor.
- Ausência de correspondência entre fluxos.
- Ausência de avaliação de identificação.
- Ausência de comparação controlada Docker/Shadow.

O Scapy utilizou a representação Raw devido
ao aviso de interpretação da camada Ethernet.

A análise utilizou exclusivamente timestamps,
não dependendo da interpretação dos protocolos.

Os resultados não permitem inferir eficácia
de correlação ou superioridade de um ambiente.

## Evidências

- results/metrics/lab7/docker-diagnostic-ipat.json
- results/validation/docker-lab7/
- data/raw/docker-lab7/run-01/
