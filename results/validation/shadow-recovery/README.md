# Recuperação do simulador Shadow

## Data

9 de dezembro de 2026.

## Descrição do incidente

Durante uma verificação de integridade SHA-256,
a duplicação acidental de um comando com tee
provocou a sobrescrita de dois executáveis:

- build/src/main/shadow
- ~/.local/bin/shadow

Ambos passaram a conter 186 bytes de texto ASCII,
deixando de ser executáveis ELF válidos.

## Procedimento de recuperação

- Preservação dos ficheiros danificados.
- Preservação dos registos do incidente.
- Recuperação da compilação do Shadow.
- Instalação através do CMake.
- Verificação dos executáveis e bibliotecas.
- Execução da bateria completa de testes.
- Repetição da primeira experiência de simulação.

## Ambiente

- Ubuntu 24.04 LTS em WSL2.
- Shadow v3.3.0.
- Commit: 5a05740bad995b6dbb90b8a16effecf59eceee09.
- Configuração de compilação: Release.
- Código-fonte sem alterações locais.

## Identificação dos executáveis recuperados

SHA-256 do executável compilado:

35afdf0a9ba7c3227870456fd526dbc9b30f5173bfac6a6d91a50888f5326a06

SHA-256 do executável instalado:

525b564f3a6f3825b887fe2e562d28b15319d7dc656f5c910d487f89159b29c2

Build ID comum:

8ed7a2195e6a5533a6c109dc87575b4015bb22be

Os executáveis recuperados apresentam hashes
diferentes dos executáveis anteriores ao incidente.

As cinco bibliotecas instaladas mantiveram
os hashes SHA-256 da instalação original.

## Resultados dos testes

- Total: 216.
- Aprovados: 215.
- Falhados: 1.
- Taxa de aprovação: 99,54%.
- Testes com etiqueta shadow: 140/140.
- Código de saída do CTest: 8.

O teste ioctl-linux voltou a falhar no subteste
test_siocgstamp, com sock_type=2.

Diferenças temporais observadas:

- Teste original: 50,682954 ms.
- Repetição isolada: 50,126487 ms.
- Após recuperação: 50,060855 ms.
- Limite de aceitação: inferior a 1 ms.

O teste ioctl-shadow foi aprovado.

A causa de fundo da falha nativa não foi demonstrada.

## Validação experimental

Foi repetida a experiência 01-simple-network,
mantendo a configuração original.

- Tempo simulado: 20 segundos.
- Seed: 42.
- Paralelismo: 2.
- Código de saída: 0.
- Resposta HTTP: 200.
- Payload recebido: 65536 bytes.
- Payload original e recebido: idênticos.
- Capturas PCAP correspondentes: 4/4 idênticas.
- Estatísticas internas: idênticas.
- Avisos normalizados: idênticos.
- Integridade dos ficheiros históricos: 37/37.

## Limitações

A recuperação não reproduziu os executáveis
originais byte a byte.

Os resultados demonstram equivalência experimental
na experiência HTTP analisada, mas não garantem
equivalência em todos os cenários possíveis.

O ambiente WSL2 continua a ser utilizado de forma
provisória, sujeito à validação das experiências
posteriores com Tor e TGen.

## Conclusão

O simulador foi recuperado funcionalmente.
Não foram identificadas novas falhas na bateria
de testes nem diferenças nas capturas de tráfego
da experiência de referência.

As evidências históricas foram preservadas.
