#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for r in 1 2; do
  f="NZMO2026_R${r}_full_chinese_verified.tex"
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$f" > "R${r}_pass1.log" 2>&1
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$f" > "R${r}_pass2.log" 2>&1
  if grep -Eiq 'Overfull \\hbox|Missing character|LaTeX Error' "R${r}_pass2.log"; then echo "check R$r warning"; exit 2; fi
done
