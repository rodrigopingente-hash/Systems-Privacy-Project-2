#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
N1_DIR="$REPO_ROOT/n1-attack"
N1_DEF_DIR="$REPO_ROOT/n1-defenses"
VENV_PYTHON="$REPO_ROOT/venvs/n1-attack/bin/python"

if [[ -x "$VENV_PYTHON" ]]; then
  PYTHON_BIN="$VENV_PYTHON"
else
  PYTHON_BIN="python3"
fi

BASE_LOG_DIR="${BASE_LOG_DIR:-$N1_DEF_DIR/logs}"
RUN_PREFIX="${RUN_PREFIX:-run}"
CUSTOM_RUN_DIR="${RUN_DIR:-}"
REPEATS="${REPEATS:-1}"
CONDITION="${CONDITION:-baseline}"
DEFENSE="${DEFENSE:-none}"
DUMMY_COUNT="${DUMMY_COUNT:-2}"
THRESHOLD="${THRESHOLD:-5}"
MIX_PORT="${MIX_PORT:-9000}"
PROXY_PORT="${PROXY_PORT:-9001}"
ATTACK_PORT="${ATTACK_PORT:-8080}"
RECEIVER_NAME="${RECEIVER_NAME:-bob}"
VICTIM_NAME="${VICTIM_NAME:-alice}"
RECORD_RUN="${RECORD_RUN:-1}"
OUT_CSV="${OUT_CSV:-$REPO_ROOT/results/metrics/n1-defenses/experimental-runs.csv}"
OUT_JSON="${OUT_JSON:-$REPO_ROOT/results/metrics/n1-defenses/experimental-runs.json}"
EXTERNAL_ATTACK_CMD="${EXTERNAL_ATTACK_CMD:-}"

mkdir -p "$BASE_LOG_DIR"
export PYTHONPATH="$N1_DIR/src:$N1_DIR/reference:$N1_DEF_DIR/src:${PYTHONPATH:-}"

next_run_dir() {
  if [[ -n "$CUSTOM_RUN_DIR" ]] && [[ "$REPEATS" -eq 1 ]]; then
    printf '%s\n' "$CUSTOM_RUN_DIR"
    return 0
  fi

  local idx=1
  while true; do
    local candidate
    candidate="$(printf '%s/%s-%02d' "$BASE_LOG_DIR" "$RUN_PREFIX" "$idx")"
    if [[ ! -e "$candidate" ]]; then
      printf '%s\n' "$candidate"
      return 0
    fi
    idx=$((idx + 1))
  done
}

wait_for_port() {
  local host="$1"
  local port="$2"
  local label="$3"
  local attempts=50

  for _ in $(seq 1 "$attempts"); do
    if "$PYTHON_BIN" -c "import socket; s=socket.create_connection(('${host}', ${port}), timeout=0.2); s.close()" 2>/dev/null; then
      echo "[+] ${label} disponível em ${host}:${port}"
      return 0
    fi
    sleep 0.1
  done

  echo "[!] Timeout à espera de ${label} em ${host}:${port}" >&2
  return 1
}

run_single_trial() {
  local trial_idx="$1"
  local run_dir="$2"
  mkdir -p "$run_dir"
  local pids=()

  cleanup_trial() {
    for pid in "${pids[@]:-}"; do
      if kill -0 "$pid" 2>/dev/null; then
        kill "$pid" 2>/dev/null || true
        wait "$pid" 2>/dev/null || true
      fi
    done

    if [[ "$RECORD_RUN" == "1" ]] && [[ -f "$N1_DEF_DIR/scripts/record_defensive_run.py" ]]; then
      "$PYTHON_BIN" "$N1_DEF_DIR/scripts/record_defensive_run.py" \
        --run-dir "$run_dir" \
        --condition "$CONDITION" \
        --defense "$DEFENSE" \
        --threshold "$THRESHOLD" \
        --out-csv "$OUT_CSV" \
        --out-json "$OUT_JSON" \
        >"$run_dir/record_summary.json" 2>&1 || true
    fi
  }
  trap cleanup_trial RETURN

  echo "[*] Ensaio #${trial_idx} | Pasta: $run_dir | Condição: $CONDITION | Defesa: $DEFENSE"

  if [[ "$DEFENSE" == "dummy" ]] || [[ "$DEFENSE" == "both" ]]; then
    "$PYTHON_BIN" "$N1_DEF_DIR/src/defensive_mix.py" \
      --port "$MIX_PORT" \
      --threshold "$THRESHOLD" \
      --dummy-count "$DUMMY_COUNT" \
      >"$run_dir/mix.log" 2>&1 &
  else
    "$PYTHON_BIN" "$N1_DIR/reference/mix_server.py" \
      --threshold "$THRESHOLD" \
      --port "$MIX_PORT" \
      >"$run_dir/mix.log" 2>&1 &
  fi
  pids+=("$!")
  wait_for_port "127.0.0.1" "$MIX_PORT" "mix_server"

  if [[ -n "$EXTERNAL_ATTACK_CMD" ]]; then
    echo "[*] A executar servidor externo autónomo..."
    bash -c "$EXTERNAL_ATTACK_CMD" >"$run_dir/attack_server.log" 2>&1 &
    pids+=("$!")
    wait_for_port "127.0.0.1" "$ATTACK_PORT" "external_attack_server"
  elif [[ -f "$N1_DIR/src/control_server.py" ]]; then
    "$PYTHON_BIN" "$N1_DIR/src/control_server.py" \
      --port "$ATTACK_PORT" \
      >"$run_dir/control_server.log" 2>&1 &
    pids+=("$!")
    wait_for_port "127.0.0.1" "$ATTACK_PORT" "control_server"
  fi

  "$PYTHON_BIN" "$N1_DIR/reference/proxy.py" \
    --proxy-port "$PROXY_PORT" \
    --mix-port "$MIX_PORT" \
    --attack-url "http://127.0.0.1:$ATTACK_PORT" \
    --fail-closed \
    >"$run_dir/proxy.log" 2>&1 &
  pids+=("$!")
  wait_for_port "127.0.0.1" "$PROXY_PORT" "proxy"

  "$PYTHON_BIN" "$N1_DIR/reference/receiver.py" \
    --name "$RECEIVER_NAME" \
    --port "$MIX_PORT" \
    --show-all \
    >"$run_dir/receiver.log" 2>&1 &
  pids+=("$!")
  sleep 0.4

  send_client_msg() {
    local sender="$1"
    local recipient="$2"
    local body="$3"
    "$PYTHON_BIN" "$N1_DIR/src/client.py" \
      --from "$sender" \
      --to "$recipient" \
      --body "$body" \
      --port "$PROXY_PORT" \
      >>"$run_dir/clients.log" 2>&1 || true
  }

  local t_start t_end elapsed_ms
  t_start="$("$PYTHON_BIN" -c "import time; print(time.perf_counter())")"

  send_client_msg "bob" "carol" "msg-1"
  send_client_msg "carol" "dave" "msg-2"
  send_client_msg "dave" "alice" "msg-3"
  send_client_msg "eve" "bob" "msg-4"
  send_client_msg "$VICTIM_NAME" "$RECEIVER_NAME" "msg-5"

  sleep 1.0
  t_end="$("$PYTHON_BIN" -c "import time; print(time.perf_counter())")"
  elapsed_ms="$("$PYTHON_BIN" -c "print(f'{(${t_end} - ${t_start}) * 1000.0:.3f}')")"
  echo "END_TO_END_LATENCY_MS: ${elapsed_ms}" >>"$run_dir/clients.log"
  echo "[*] Concluído ensaio #${trial_idx} em ${elapsed_ms} ms -> $run_dir"
}

for t in $(seq 1 "$REPEATS"); do
  target_dir="$(next_run_dir)"
  run_single_trial "$t" "$target_dir"
done
