# Caracterização temporal — Tornettools 1%

## Metodologia

Foi reutilizada a simulação piloto de 420 segundos.

Foram selecionadas seis capturas eth0 com seed 42,
entre os ficheiros não vazios com tamanho máximo
de 100 MiB.

A análise utilizou leitura sequencial dos registos
binários PCAP e cálculo de hashes SHA-256.

## Resultados

Foram analisados 124393 registos de pacotes,
correspondentes a 124387 intervalos IPAT.

Não foram encontrados intervalos negativos.

A proporção agregada de IPAT nulos foi de
aproximadamente 74.98%.

Os resultados apresentam diferenças entre os
clientes Markov e os clientes de desempenho.

## Limitações

A restrição de tamanho introduz enviesamento
na seleção das capturas.

As proporções agregadas atribuem maior peso
às capturas com mais registos.

A amostra não representa necessariamente
a totalidade da rede simulada.

As diferenças entre ambientes não permitem
estabelecer relações causais.

A execução de 60 minutos permanece incompleta.

Esta caracterização não constitui uma avaliação
da eficácia dos algoritmos de correlação.
