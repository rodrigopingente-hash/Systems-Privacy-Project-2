# Síntese da avaliação experimental do Lab 7

## Rede Docker

- 25 pedidos HTTP realizados através do Tor.
- 25 respostas HTTP 200.
- Respostas de 896 bytes.
- Tempo médio de resposta: 40.37108 ms.
- Mediana: 47.94 ms.

## Shadow Tor + TGen

- Seis capturas analisadas.
- 77005 registos de pacotes.
- 76999 intervalos IPAT.
- 93.3752% de IPAT nulos.
- Dez comunicações diretas bem-sucedidas.
- Dez comunicações Tor bem-sucedidas.

## Tornettools 1%

- Simulação piloto de 420 segundos.
- Seis capturas analisadas.
- 124393 registos de pacotes.
- 124387 intervalos IPAT.
- 74.9845% de IPAT nulos.
- Clientes Markov: 75.9115%.
- Clientes Performance: 22.2791%.

## Validação dos algoritmos

Foram aprovados 34 testes automatizados.

A avaliação controlada utilizou cinco cenários:
sequências idênticas, deslocamento conhecido,
variação temporal, permutação e sequência constante.

## Limitações e trabalho pendente

A caracterização temporal não demonstra a eficácia
da identificação de comunicações independentes.

A avaliação HTTP não substitui a análise dos IPAT.

A seleção das capturas Tornettools está condicionada
pelo limite de tamanho dos ficheiros.

A execução Tornettools de 60 minutos ficou incompleta.

A elegibilidade do Guard1 não foi esclarecida.

A reprodução integral das experiências numa
máquina independente não foi demonstrada.

Não se considera concluída a avaliação experimental
da eficácia dos algoritmos de correlação.

Todos os resultados dizem respeito exclusivamente
à infraestrutura experimental e a dados sintéticos.
