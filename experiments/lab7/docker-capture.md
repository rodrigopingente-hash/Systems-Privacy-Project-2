# Captura de tráfego na rede Docker

## Objetivo

Validar a recolha, exportação, leitura e preservação
de capturas PCAP na infraestrutura Tor privada.

## Ambiente

- Rede Docker interna: testing-tor.
- Sub-rede: 10.5.0.0/16.
- Cliente: 10.5.1.60.
- Exit relay: 10.5.1.30.
- Servidor Web: 10.5.1.50.
- Interface de captura: eth0.
- tcpdump: 4.99.5.
- libpcap: 1.10.5.
- Inspeção gráfica: Wireshark no Windows.

## Resultados

| Indicador | Cliente | Exit |
|---|---:|---:|
| Duração nominal (s) | 10 | 10 |
| Pacotes capturados | 8 | 14 |
| Perdas reportadas pelo kernel | 0 | 0 |
| Tamanho PCAP (bytes) | 2240 | 1453 |
| Leitura tcpdump | OK | OK |
| Leitura Wireshark | OK | OK |
| Integridade SHA-256 | OK | OK |

## Evidência visual

A leitura dos ficheiros PCAP através do Wireshark
foi confirmada manualmente pelo operador.

Foram recolhidas duas screenshots para documentar
a utilização da ferramenta.

### Captura do cliente

![Captura de diagnóstico do cliente](../../results/validation/docker-lab7/wireshark-client-diagnostic.png)

Figura 1 — Inspeção da captura de diagnóstico
do cliente Tor através do Wireshark.

### Captura do exit

![Captura de diagnóstico do exit](../../results/validation/docker-lab7/wireshark-exit-diagnostic.png)

Figura 2 — Inspeção da captura de diagnóstico
do exit relay através do Wireshark.

## Limitações

As capturas foram realizadas sequencialmente,
sem uma carga HTTP experimental específica.

Não constituem pares de fluxos correspondentes
nem demonstram a eficácia de métodos de correlação.

As screenshots constituem evidência visual
complementar da utilização do Wireshark.

A versão do Wireshark não foi registada.

A ausência de perdas reportadas pelo kernel
não demonstra ausência de perdas na rede.

## Preservação

Os PCAP originais permanecem em:

data/raw/docker-lab7/run-01/

Os registos, screenshots e hashes encontram-se em:

results/validation/docker-lab7/

Os ficheiros PCAP originais não são alterados
durante a inspeção gráfica.
