FROM debian:13.7

ENV DEBIAN_FRONTEND=noninteractive

# Instalar ferramentas de rede e dependencias
RUN apt-get update && apt-get install -y \
    apt-transport-https wget gpg iproute2 iputils-ping \
    sudo vim procps bash-completion curl tcpdump \
    bsdmainutils telnet ca-certificates

# Configurar o repositorio oficial do Tor
RUN echo "deb [signed-by=/usr/share/keyrings/deb.torproject.org-keyring.gpg] https://deb.torproject.org/torproject.org trixie main" > /etc/apt/sources.list.d/tor.list

RUN echo "deb-src [signed-by=/usr/share/keyrings/deb.torproject.org-keyring.gpg] https://deb.torproject.org/torproject.org trixie main" >> /etc/apt/sources.list.d/tor.list

# Importar a chave do repositorio
RUN wget -qO- https://deb.torproject.org/torproject.org/A3C4F0F979CAA22CDBA8F512EE8CBC9E886DDD89.asc | gpg --dearmor -o /usr/share/keyrings/deb.torproject.org-keyring.gpg

# Instalar o Tor e ferramentas de monitorizacao
RUN apt-get update && apt-get install -y \
    tor deb.torproject.org-keyring nyx

# Remover a configuracao original do Tor
RUN rm -f /etc/tor/torrc

# Limpar a cache do gestor de pacotes
RUN rm -rf /var/lib/apt/lists/*
