# Ambientes experimentais e dependências

## Objetivo

Este documento centraliza a identificação dos
ambientes utilizados no desenvolvimento e na
avaliação experimental do projeto.

Os registos originais são preservados como
evidência histórica das configurações utilizadas.

## Ambiente geral

| Componente | Versão registada |
|---|---|
| Ubuntu WSL2 | 24.04.5 LTS |
| Docker Engine | 29.10.1 |
| Docker Compose | 5.8.1 |
| Python Windows | 3.12.10 |
| Python WSL | 3.12.3 |
| Arquitetura | x86_64 |

Consultar:

- [Versões gerais](versions.txt)
- [Ambiente Ubuntu WSL](ubuntu-wsl.txt)
- [Imagem Tor](tor-image.txt)
- [Imagem Nginx](nginx-image.txt)

## Ambiente de simulação

| Componente | Versão ou revisão |
|---|---|
| Shadow | 3.3.0 |
| Tor | 0.4.8.18 |
| TGen | 1.1.2 |
| Tornettools | e0b0b129 |
| OnionTrace | 3696db43 |
| TModel | a20f2be7 |
| Rust | 1.100.1 |
| GCC | 13.3.0 |
| CMake | 3.28.3 |

Registos detalhados:

- [Instalação Shadow](shadow-installation.txt)
- [Dependências Shadow](shadow-dependencies.txt)
- [Instalação Tor](tor-installation.txt)
- [Instalação TGen](tgen-installation.txt)
- [Ambiente Tornettools](tornettools-environment.txt)

Os registos incluem revisões de código-fonte,
dependências, configurações e hashes dos
executáveis em diferentes momentos.

## Ambiente de análise Python

| Dependência | Versão |
|---|---|
| Python | 3.12.3 |
| NumPy | 2.5.5 |
| SciPy | 1.18.1 |
| Scapy | 2.8.0 |
| Pandas | 3.1.2 |
| Matplotlib | 3.11.2 |
| Pytest | 9.2.0 |

O componente de padding reutiliza o ambiente
Python da análise de correlação.

As dependências completas encontram-se em:

- [Ambiente de correlação](correlation-environment.txt)
- [Dependências Python](../../correlation/requirements.txt)
- [Ambiente das defesas](n1-defenses-environment.txt)
- [Ambiente Lab 8](n1-attack-environment.txt)

Os registos históricos de validação não
identificaram conflitos de dependências.

A figura editorial do artigo utiliza Pandas
e Matplotlib para representar resultados
quantitativos previamente preservados.

## Ambiente de compilação do artigo

| Componente | Versão |
|---|---|
| TeX Live | 2023/Debian |
| pdfTeX | 1.40.25 |
| Latexmk | 4.83 |
| BibTeX | 0.99d |
| Classe | acmart |
| Estilo bibliográfico | ACM-Reference-Format |

Consultar:

- [Ambiente LaTeX](latex-environment.txt)
- [Documentação do artigo](../../report/README.md)

A compilação do artigo não requer a repetição
das experiências, desde que as figuras e os
ficheiros de referência estejam disponíveis.

## Proveniência dos executáveis

O hash histórico do executável Shadow no
registo inicial de instalação difere do
registado posteriormente nos ambientes TGen
e Tornettools.

Os registos posteriores de TGen e Tornettools
apresentam o mesmo hash do executável Shadow.

A diferença deve ser interpretada considerando
o histórico de recuperação do ambiente.

A causa exata da alteração do hash não foi
estabelecida nesta auditoria documental.

Consultar:

- [Validação Shadow](../decisions/shadow-validation.md)
- [Recuperação de armazenamento](../decisions/shadow-storage-recovery.md)
- [Auditoria de integridade](../decisions/global-integrity-audit.md)

## Limites de reprodutibilidade

A identificação das versões e dependências
não garante, isoladamente, a reprodução
integral dos resultados.

Os caminhos absolutos presentes nos registos
históricos correspondem à máquina original
e podem exigir adaptação noutros ambientes.

A disponibilidade das capturas, dos dados
originais e dos recursos de armazenamento
condiciona a repetição das experiências.

Consultar:

- [Limitações experimentais](../decisions/experimental-gaps.md)
- [Índice de evidências](../decisions/final-evidence-index.md)
- [Matriz de evidência](../decisions/article-evidence-matrix.md)
