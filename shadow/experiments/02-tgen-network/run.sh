#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")"

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 run-NN"
    exit 1
fi

run_id="$1"

if [[ ! "$run_id" =~ ^run-[0-9]+$ ]]; then
    echo "Invalid run identifier"
    exit 1
fi

run_dir="runs/$run_id"
log_file="evidence/$run_id.log"

mkdir -p runs evidence

if [[ -e "$run_dir" || -e "$log_file" ]]; then
    echo "STOP: Output directory or log already exists"
    exit 1
fi

sha256sum -c evidence/config-sha256.txt

set -o noclobber

run_exit_code=0

shadow --data-directory "$run_dir" shadow.yaml \
    > "$log_file" 2>&1 || run_exit_code=$?

echo "SIMULATION_EXIT_CODE=$run_exit_code" >> "$log_file"
echo "SIMULATION_EXIT_CODE=$run_exit_code"

exit "$run_exit_code"
