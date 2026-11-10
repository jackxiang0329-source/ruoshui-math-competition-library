#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/check_questions_only.py
mkdir -p build
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error \
  -jobname=highschool-questions -outdir=build main-questions.tex
printf 'Questions-only PDF: %s/build/highschool-questions.pdf\n' "$PWD"
