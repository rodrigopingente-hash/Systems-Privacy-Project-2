# Instalação e validação do Tor

## Objetivo

Preparar uma versão controlada do Tor para utilização nas experiências do simulador Shadow.

## Versão selecionada

- Tor: 0.4.8.18
- Tag: tor-0.4.8.18
- Commit: 801ef23181a1c09c06701f49003b35825b9e9a5c
- Sistema operativo: Ubuntu 24.04 LTS sobre WSL2
- Compilador: GCC 13.3.0

A versão foi selecionada com base na configuração de integração contínua do Shadow v3.3.0.

## Compilação

A compilação foi realizada a partir do código-fonte oficial:

    ./autogen.sh
    CC=gcc ./configure --disable-asciidoc --enable-unittests --prefix="$HOME/.local"
    make -j4
    make -j2 check
    make install

## Validação nativa

Foram registadas 33 entradas na suite de testes Automake:

- PASS: 31
- SKIP: 2
- FAIL: 0
- ERROR: 0

Todos os testes efetivamente executados foram aprovados.

Os testes ignorados requeriam um corpus de fuzzing adicional ou privilégios de root.

## Limitações

Foi utilizado GCC em vez do Clang utilizado na configuração de integração contínua de referência.

As bibliotecas opcionais liblzma e libzstd não foram incluídas na compilação.

Não foram executados testes adicionais Chutney nem a análise ShellCheck.

Os resultados não constituem uma certificação integral da segurança do Tor.

## Validação integrada

O Tor foi posteriormente integrado com Shadow e TGen.

Duas execuções experimentais de 30 minutos simulados produziram resultados funcionalmente válidos e capturas PCAP correspondentes binariamente idênticas.

O validador automático da experiência integrada aprovou 84 de 84 verificações.

## Conclusão

A instalação foi considerada adequada ao ambiente experimental e aos objetivos definidos para esta fase do projeto.
