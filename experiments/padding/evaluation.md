# Avaliacao experimental dos modelos de padding

## Metodologia

Foram utilizados tres perfis temporais sinteticos:
regular, bursty e aleatorio.

Cada perfil foi avaliado em 30 repeticoes,
com tres estrategias e tres intensidades.

Foram produzidas 810 avaliacoes e 90 referencias
sem padding.

## Indicadores

- Overhead em numero de eventos.
- Overhead modelado em bytes.
- Media e desvio padrao dos IPAT.
- Reducao do maior intervalo temporal.
- Numero de intervalos superiores a 0,5 segundos.

## Validacao PCAP

Foi realizada uma experiencia separada de leitura,
combinacao e escrita de capturas sinteticas.

A captura original foi preservada e a sua
integridade foi verificada por SHA-256.

Os pacotes artificiais utilizam um marcador
distinto para permitir a validacao laboratorial.

## Interpretacao

A reducao do maior IPAT caracteriza a alteracao
temporal provocada pelo modelo.

Nao constitui uma medida direta de anonimato
nem de eficacia contra ataques de correlacao.

As barras de erro representam desvios padrao,
nao intervalos de confianca.

## Limitacoes

As intensidades das estrategias nao representam
necessariamente overheads equivalentes.

O overhead em bytes assume eventos de igual tamanho.

A experiencia PCAP valida a infraestrutura,
nao uma implementacao integral das tres estrategias
sobre capturas Tor.

Nao foram avaliadas comunicacoes reais.

Constant-Rate Padding e Adaptive Padding sao
modelos simplificados.

A avaliacao de eficacia contra correlacao e a
validacao em capturas Tor permanecem pendentes.
