#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

mkdir -p build

latexmk \
    -pdf \
    -outdir=build \
    -interaction=nonstopmode \
    -halt-on-error \
    main.tex

test -s build/main.pdf

echo "REPORT_BUILD_SUCCESS"
