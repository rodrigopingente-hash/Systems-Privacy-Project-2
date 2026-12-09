# Validação experimental do Shadow v3.3.0

## Ambiente

- Ubuntu 24.04 LTS sobre WSL2.
- Arquitetura x86-64.
- Shadow v3.3.0.
- Commit: 5a05740bad995b6dbb90b8a16effecf59eceee09.

## Resultados dos testes

- Total de testes: 216.
- Testes aprovados: 215.
- Testes falhados: 1.
- Taxa de sucesso: 99,54%.
- Testes com etiqueta shadow: 140/140.
- Tempo total de execução: 100,88 segundos.

## Falha identificada

O teste ioctl-linux falhou no subteste test_siocgstamp
associado a um socket UDP.

A diferença temporal observada foi de 50,682954 ms,
superior à tolerância de 1 ms.

Na repetição isolada, a diferença foi de 50,126487 ms.

O teste ioctl-shadow passou em ambas as execuções.

A causa subjacente da falha não foi demonstrada.

## Limitações do ambiente

O simulador apresentou avisos relacionados com:

- Impossibilidade de determinar a frequência nativa TSC.
- Limitações na emulação de CPUID.
- Potencial impacto das instruções RDRAND e RDSEED
  no determinismo.

Os testes de determinismo executados foram aprovados.
Contudo, estes resultados não garantem o determinismo
de todas as simulações futuras.

## Decisão técnica

Manter provisoriamente o ambiente WSL2.

A utilização deste ambiente nas experiências científicas
fica condicionada à validação funcional e à avaliação
da repetibilidade das simulações com Tor e TGen.

Não foram introduzidas alterações ao código-fonte
para contornar a falha identificada.
