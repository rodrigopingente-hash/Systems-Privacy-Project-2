# Rede Tor experimental

## Objetivo

Construir uma rede Tor privada e isolada para estudar
ameaças ao anonimato e avaliar contramedidas em
condições experimentais controladas.

## Arquitetura

Cada rede possui oito contentores:

- Três autoridades de diretório.
- Um relay designado Guard.
- Um relay designado Middle.
- Um relay Exit.
- Um cliente Tor.
- Um servidor web Nginx.

A designação dos relays não garante, por si só,
a respetiva posição nos circuitos estabelecidos.

## Ambiente experimental

- Windows 11.
- Docker Desktop com WSL2.
- Docker Compose.
- PowerShell 5.1.
- Debian 13.7.
- Tor 0.4.9.18.
- Nginx 1.31.10.

As versões detalhadas encontram-se em docs/environment.

## Redes experimentais

| Característica | Original | Reconstruída |
|---|---|---|
| Nome | testing-tor | testing-tor-repro |
| Sub-rede | 10.5.0.0/16 | 10.6.0.0/16 |
| Contentores | 8 | 8 |
| Construção | Manual | Automatizada |

Ambas utilizam redes Docker internas e volumes
persistentes independentes.

## Reconstrução automatizada

### Pré-requisitos

- Docker Desktop em execução.
- Docker Compose disponível.
- PowerShell disponível.
- Ligação à Internet para obter as imagens e dependências.
- Sub-rede 10.6.0.0/16 disponível.

Executar os comandos seguintes a partir da raiz
do repositório.

### 1. Construir a imagem base

    docker build -t testing-tor:latest ./tor-testnet

### 2. Obter a imagem Nginx

    docker pull nginx@sha256:6a3df739b6312289e87d70947d900669c1b3087474ece5814b9c01bbf2e6dde3

### 3. Inicializar a infraestrutura

    powershell.exe -NoProfile -ExecutionPolicy Bypass -File tor-testnet/scripts/Initialize-Infrastructure.ps1

### 4. Gerar as identidades criptográficas

    powershell.exe -NoProfile -ExecutionPolicy Bypass -File tor-testnet/scripts/Initialize-Identities.ps1

### 5. Gerar as configurações Tor

    powershell.exe -NoProfile -ExecutionPolicy Bypass -File tor-testnet/scripts/Generate-TorConfigs.ps1

### 6. Gerar a configuração Docker Compose

    powershell.exe -NoProfile -ExecutionPolicy Bypass -File tor-testnet/scripts/Generate-Compose.ps1

### 7. Iniciar a rede

    docker compose -f tor-testnet/generated/testing-tor-repro/compose.yaml up -d --pull never

### 8. Consultar o estado

    docker compose -f tor-testnet/generated/testing-tor-repro/compose.yaml ps -a

Aguardar pela formação do consenso e pelo bootstrap
completo do cliente Tor.

    docker logs repro-client1

### 9. Validar a comunicação

    docker exec repro-client1 curl --noproxy localhost --proxy socks5h://127.0.0.1:9050 -v http://10.6.1.50/

O resultado esperado é uma resposta HTTP 200.

Confirmar a origem do pedido:

    docker logs repro-webserver

O endereço de origem esperado é 10.6.1.30,
correspondente ao Exit Relay.

## Gestão da rede reconstruída

### Parar os contentores

    docker compose -f tor-testnet/generated/testing-tor-repro/compose.yaml stop

### Reiniciar os contentores

    docker compose -f tor-testnet/generated/testing-tor-repro/compose.yaml start

### Remover os contentores sem eliminar os volumes externos

    docker compose -f tor-testnet/generated/testing-tor-repro/compose.yaml down

Não eliminar os volumes persistentes caso se pretenda
preservar as identidades criptográficas existentes.

Os scripts de geração de identidades e configurações
devem ser executados com a rede reconstruída sem
contentores associados.

## Evidências experimentais

As evidências encontram-se em:

- results/validation/tor-authorities
- results/validation/tor-relays
- results/validation/webserver
- results/validation/tor-client
- results/validation/tor-reproducibility

A validação experimental demonstrou:

- Formação do consenso pelas três autoridades.
- Igualdade dos documentos de consenso recolhidos.
- Bootstrap completo do cliente e dos relays.
- Comunicação HTTP através da rede Tor.
- Preservação funcional da rede original.
- Reconstrução automatizada de uma segunda instância.

## Limitações

- Topologia reduzida relativamente à rede Tor pública.
- Existência de apenas um Exit Relay por rede.
- Possibilidade de seleção de circuitos alternativos.
- Dependências da imagem Tor não totalmente fixadas.
- Reconstrução validada num único computador.
- Equivalência estatística entre redes ainda não avaliada.
- Ocorrência de avisos durante a formação do consenso.
- Avisos recorrentes no Exit Relay da rede original.
- Ausência de verificação criptográfica independente
  das assinaturas dos documentos de consenso.

A validação funcional não constitui, por si só,
uma demonstração de garantias de anonimato.

## Segurança

As chaves privadas permanecem em volumes Docker.
Os ficheiros gerados localmente não integram o repositório.

O armazenamento local das passphrases juntamente com
as identidades constitui uma simplificação experimental
e não uma recomendação para ambientes de produção.

As redes destinam-se exclusivamente a experiências
controladas e não à utilização pública.
