#!/bin/bash

set -euo pipefail
umask 077

NICKNAME="${1:?Nickname obrigatorio}"
ADDRESS="${2:?Endereco obrigatorio}"

DATA="/var/lib/tor/.tor"
KEYS="$DATA/keys"
PASSPHRASE="$DATA/authority-passphrase"

mkdir -p "$KEYS"
chmod 700 "$DATA" "$KEYS"

# Reutilizar uma identidade completa
if [ -s "$KEYS/authority_identity_key" ] &&
   [ -s "$KEYS/authority_signing_key" ] &&
   [ -s "$KEYS/authority_certificate" ] &&
   [ -s "$KEYS/secret_id_key" ] &&
   [ -s "$KEYS/ed25519_master_id_secret_key" ] &&
   [ -s "$DATA/fingerprint" ] &&
   [ -s "$DATA/fingerprint-ed25519" ] &&
   [ -s "$PASSPHRASE" ]; then

    echo "[EXISTENTE] Identidade de $NICKNAME"

else

    # Proteger identidades incompletas
    if [ -n "$(find "$DATA" -mindepth 1 -type f -print -quit)" ]; then
        echo "ERRO: Estado incompleto em $NICKNAME" >&2
        exit 1
    fi

    # Gerar uma passphrase aleatoria
    openssl rand -hex 32 > "$PASSPHRASE"
    chmod 600 "$PASSPHRASE"

    # Gerar a identidade da autoridade
    cd "$KEYS"

    tor-gencert \
        --create-identity-key \
        -m 12 \
        -a "$ADDRESS:80" \
        --passphrase-fd 0 < "$PASSPHRASE"

    # Criar uma configuracao temporaria regular
    CONFIG=$(mktemp /tmp/tor-init.XXXXXX)

    trap 'rm -f "$CONFIG"' EXIT

    cat > "$CONFIG" <<EOF
TestingTorNetwork 1
AssumeReachable 1
AddressDisableIPv6 1
Nickname $NICKNAME
Address $ADDRESS
ContactInfo $NICKNAME AT localhost
ORPort 9001 IPv4Only
SocksPort 0
ExitRelay 0
DirAuthority placeholder 127.0.0.1:80 0000000000000000000000000000000000000000
EOF

    # Gerar a identidade RSA e Ed25519
    tor --list-fingerprint \
        -f "$CONFIG" \
        --DataDirectory "$DATA"

    echo "[CRIADA] Identidade de $NICKNAME"

fi

# Extrair exclusivamente informacao publica
V3IDENT=$(awk '$1 == "fingerprint" {print $2}' "$KEYS/authority_certificate")
FINGERPRINT=$(awk '{print $2}' "$DATA/fingerprint")

if [[ ! "$V3IDENT" =~ ^[A-Fa-f0-9]{40}$ ]]; then
    echo "ERRO: V3IDENT invalido" >&2
    exit 1
fi

if [[ ! "$FINGERPRINT" =~ ^[A-Fa-f0-9]{40}$ ]]; then
    echo "ERRO: Fingerprint invalido" >&2
    exit 1
fi

if ! grep -Fxq "dir-address $ADDRESS:80" "$KEYS/authority_certificate"; then
    echo "ERRO: Endereco do certificado incompativel" >&2
    exit 1
fi

echo "DirAuthority $NICKNAME orport=9001 no-v2 v3ident=$V3IDENT $ADDRESS:80 $FINGERPRINT"
