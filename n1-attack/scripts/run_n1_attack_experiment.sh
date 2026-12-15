#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
N1_DIR="$REPO_ROOT/n1-attack"
VENV_PYTHON="$REPO_ROOT/venvs/n1-attack/bin/python"

if [[ -x "$VENV_PYTHON" ]]; then
  PYTHON_BIN="$VENV_PYTHON"
else
  PYTHON_BIN="python3"
fi

VICTIM="${VICTIM:-alice}"
RECEIVER="${RECEIVER:-bob}"
THRESHOLD="${THRESHOLD:-5}"
MIX_PORT="${MIX_PORT:-9000}"
PROXY_PORT="${PROXY_PORT:-9001}"
ATTACK_PORT="${ATTACK_PORT:-8080}"

RUN_ID="$(date -u +%Y%m%dT%H%M%SZ)"
OUT_DIR="$REPO_ROOT/results/validation/n1-attack/run-$RUN_ID"
mkdir -p "$OUT_DIR"

PIDS=()

cleanup() {
  local exit_code=$?
  for pid in "${PIDS[@]:-}"; do
    if kill -0 "$pid" 2>/dev/null; then
      kill "$pid" 2>/dev/null || true
      wait "$pid" 2>/dev/null || true
    fi
  done

  if ls "$OUT_DIR"/*.log >/dev/null 2>&1; then
    (cd "$OUT_DIR" && sha256sum ./*.log > sha256.txt)
  fi

  echo "[*] Evidências guardadas em: $OUT_DIR"
  exit "$exit_code"
}
trap cleanup EXIT

wait_for_port() {
  local host="$1"
  local port="$2"
  local label="$3"
  local retries=50

  for _ in $(seq 1 "$retries"); do
    if "$PYTHON_BIN" -c "import socket; s=socket.create_connection(('${host}', ${port}), timeout=0.2); s.close()" 2>/dev/null; then
      echo "[+] ${label} pronto em ${host}:${port}"
      return 0
    fi
    sleep 0.1
  done

  echo "[!] Timeout à espera de ${label} em ${host}:${port}" >&2
  return 1
}

export PYTHONPATH="$N1_DIR/src:$N1_DIR/reference:${PYTHONPATH:-}"

echo "[*] A iniciar mix_server (threshold=$THRESHOLD, porta=$MIX_PORT)..."
"$PYTHON_BIN" "$N1_DIR/reference/mix_server.py" \
  --threshold "$THRESHOLD" \
  --port "$MIX_PORT" \
  >"$OUT_DIR/mix.log" 2>&1 &
PIDS+=("$!")
wait_for_port "127.0.0.1" "$MIX_PORT" "mix_server"

echo "[*] A iniciar attack_server (victim=$VICTIM, threshold=$THRESHOLD, porta=$ATTACK_PORT)..."
"$PYTHON_BIN" "$N1_DIR/src/attack_server.py" \
  --victim "$VICTIM" \
  --threshold "$THRESHOLD" \
  --mix-port "$MIX_PORT" \
  --port "$ATTACK_PORT" \
  >"$OUT_DIR/attack_server.log" 2>&1 &
PIDS+=("$!")
wait_for_port "127.0.0.1" "$ATTACK_PORT" "attack_server"

echo "[*] A iniciar proxy (porta=$PROXY_PORT -> mix=$MIX_PORT, attack-url=http://127.0.0.1:$ATTACK_PORT)..."
"$PYTHON_BIN" "$N1_DIR/reference/proxy.py" \
  --proxy-port "$PROXY_PORT" \
  --mix-port "$MIX_PORT" \
  --attack-url "http://127.0.0.1:$ATTACK_PORT" \
  >"$OUT_DIR/proxy.log" 2>&1 &
PIDS+=("$!")
wait_for_port "127.0.0.1" "$PROXY_PORT" "proxy"

echo "[*] A iniciar receiver (--name $RECEIVER --port $MIX_PORT --show-all)..."
"$PYTHON_BIN" "$N1_DIR/reference/receiver.py" \
  --name "$RECEIVER" \
  --port "$MIX_PORT" \
  --show-all \
  >"$OUT_DIR/receiver.log" 2>&1 &
PIDS+=("$!")
sleep 0.5

send_msg() {
  local sender="$1"
  local recipient="$2"
  local body="$3"
  "$PYTHON_BIN" "$N1_DIR/src/client.py" \
    --from "$sender" \
    --to "$recipient" \
    --body "$body" \
    --port "$PROXY_PORT" \
    >>"$OUT_DIR/clients.log" 2>&1 || true
}

echo "[*] A enviar mensagens de remetentes honestos..."
send_msg "bob" "carol" "hello"
send_msg "carol" "dave" "world"
send_msg "dave" "alice" "ping"
send_msg "eve" "bob" "test"

echo "[*] A enviar mensagem da vítima ($VICTIM)..."
send_msg "$VICTIM" "$RECEIVER" "my secret"

sleep 1.2

echo "=== LOG DO ATTACK SERVER ==="
cat "$OUT_DIR/attack_server.log"