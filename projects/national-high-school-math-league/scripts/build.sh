#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/check_manifest.py
python3 scripts/check_math.py
mkdir -p build
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex
printf '\nPDF built: %s/build/main.pdf\n' "$PWD"
