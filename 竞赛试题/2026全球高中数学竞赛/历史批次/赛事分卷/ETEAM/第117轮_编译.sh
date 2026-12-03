#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
f="第117轮_ETEAM2026_all9_Q1_figures_source_verified.tex"
for pass in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$f" > "第117轮_compile_pass${pass}.log" 2>&1
done
if grep -Eiq 'Overfull \\hbox|Missing character|LaTeX Error:|Emergency stop' 第117轮_compile_pass2.log; then
  echo "Compilation log has warnings; inspect 第117轮_compile_pass2.log" >&2
  exit 2
fi
echo "Completed two XeLaTeX passes. Render and check all pages independently."
