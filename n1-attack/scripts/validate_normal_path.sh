#!/usr/bin/env bash
set -euo pipefail
set -o noclobber

cd "$(dirname "$0")/../.."

PYTHON="$HOME/systems-privacy/venvs/n1-attack/bin/python"
LOGS="results/validation/lab8/normal-path"

mkdir "$LOGS"

pids=()

cleanup() {
    for ((i=${#pids[@]}-1; i>=0; i--)); do
        pid="${pids[i]}"
        kill "$pid" 2>/dev/null || true
        wait "$pid" 2>/dev/null || true
    done
}

trap cleanup EXIT

echo "===== 1. VERIFICACAO DAS PORTAS ====="

if ss -ltn | awk '$4 ~ /:(8080|9000|9001)$/ {
    found=1
} END {exit !found}'; then
    echo "ERRO: Porta experimental ocupada"
    exit 1
fi

echo "===== 2. ARRANQUE DO MIX ====="

"$PYTHON" n1-attack/reference/mix_server.py \
    --host 127.0.0.1 \
    --port 9000 \
    --threshold 5 \
    > "$LOGS/mix.log" 2>&1 &

pids+=("$!")

sleep 1
kill -0 "${pids[0]}"

echo "===== 3. ARRANQUE DO PROXY ====="

"$PYTHON" n1-attack/reference/proxy.py \
    --proxy-host 127.0.0.1 \
    --proxy-port 9001 \
    --mix-host 127.0.0.1 \
    --mix-port 9000 \
    --attack-url http://127.0.0.1:8080 \
    > "$LOGS/proxy.log" 2>&1 &

pids+=("$!")

sleep 1
kill -0 "${pids[1]}"

echo "===== 4. ARRANQUE DO RECEIVER ====="

timeout 30s "$PYTHON" -u \
    n1-attack/reference/receiver.py \
    --host 127.0.0.1 \
    --port 9000 \
    --name synthetic-recipient \
    > "$LOGS/receiver.log" 2>&1 &

receiver_pid=$!
pids+=("$receiver_pid")

sleep 1

echo "===== 5. MENSAGENS SINTETICAS ====="

for index in 1 2 3 4 5; do
    "$PYTHON" n1-attack/src/client.py \
        --from "synthetic-client-$index" \
        --to synthetic-recipient \
        --body "normal-message-$index" \
        --port 9001
done > "$LOGS/client.log" 2>&1

wait "$receiver_pid"

echo "===== 6. VALIDACAO DA ENTREGA ====="

"$PYTHON" - <<'PY'
import json
from pathlib import Path

logs = Path("results/validation/lab8/normal-path")

responses = [
    json.loads(line)
    for line in (logs / "client.log").read_text().splitlines()
    if line.strip()
]

assert len(responses) == 5
assert all(r.get("type") == "ok" for r in responses)

received = (logs / "receiver.log").read_text()

for index in range(1, 6):
    assert f"normal-message-{index}" in received

print("CLIENT_RESPONSES_OK: 5/5")
print("RECEIVER_CONTENTS_OK: 5/5")
PY

echo "===== ENCERRAMENTO DOS SERVICOS ====="

cleanup
trap - EXIT

echo "===== 7. EVIDENCIAS ====="

cat "$LOGS/client.log"
cat "$LOGS/receiver.log"

sha256sum "$LOGS"/*.log > "$LOGS/sha256.txt"

sha256sum -c "$LOGS/sha256.txt"

echo "LAB8_NORMAL_PATH_VALIDATED"
