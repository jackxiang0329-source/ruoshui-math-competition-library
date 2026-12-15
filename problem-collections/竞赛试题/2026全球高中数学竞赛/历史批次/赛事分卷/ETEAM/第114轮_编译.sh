#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for base in 第114轮_ETEAM2026_Q2_standalone_figure_sourcechecked 第114轮_ETEAM2026_Q6_standalone_figure_sourcechecked; do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$base.tex" > "$base.pass1.log" 2>&1
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$base.tex" > "$base.pass2.log" 2>&1
  if grep -Eiq 'Overfull \\hbox|Missing character|LaTeX Error' "$base.pass2.log"; then
    echo "Review second-pass warnings in $base.pass2.log"; exit 2
  fi
done
echo 'Q2 and Q6 two-pass XeLaTeX succeeded; check page-count and inspect PDF renders.'
