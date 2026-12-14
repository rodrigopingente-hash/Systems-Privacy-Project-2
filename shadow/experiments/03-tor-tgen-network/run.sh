
#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 run-NN" >&2
    exit 1
fi

run_id="$1"

if [[ ! "$run_id" =~ ^run-[0-9]+$ ]]; then
    echo "Invalid run identifier" >&2
    exit 1
fi

run_dir="runs/$run_id"
log_file="evidence/$run_id.log"

if [[ -e "$run_dir" || -e "$log_file" ]]; then
    echo "REFUSED: run or log already exists" >&2
    exit 1
fi

sha256sum -c evidence/config-sha256.txt
sha256sum -c evidence/reference-sha256.txt

echo "Starting experiment: $run_id"
echo "Log file: $log_file"

set -o noclobber

run_exit_code=0

shadow --template-directory shadow.data.template --data-directory "$run_dir" shadow.yaml > "$log_file" 2>&1 || run_exit_code=$?

printf '\nSHADOW_EXIT_CODE=%s\n' "$run_exit_code" >> "$log_file"

echo "SHADOW_EXIT_CODE=$run_exit_code"

exit "$run_exit_code"
