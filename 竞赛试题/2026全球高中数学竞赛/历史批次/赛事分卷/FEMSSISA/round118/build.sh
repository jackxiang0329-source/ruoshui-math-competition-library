#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
name=FEMSSISA_2026_Grade10_11_source_image_QA_report
for pass in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$name.tex" > "build_pass${pass}.log" 2>&1
  if grep -Eqi 'Overfull \\hbox|Missing character|LaTeX Error|Emergency stop' "build_pass${pass}.log"; then
    echo "Compilation issue in build_pass${pass}.log" >&2
    exit 2
  fi
done
echo "Completed 2-pass XeLaTeX: $name.pdf"
