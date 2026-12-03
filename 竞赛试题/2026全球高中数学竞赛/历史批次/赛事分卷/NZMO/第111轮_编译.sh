#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for r in 1 2; do
  f="第111轮_NZMO2026_R${r}_full_chinese_verified.tex"
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$f" > "第111轮_R${r}_pass1.log" 2>&1
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$f" > "第111轮_R${r}_pass2.log" 2>&1
  if grep -Eiq 'Overfull \\hbox|Missing character|LaTeX Error' "第111轮_R${r}_pass2.log"; then echo "check R$r warning"; exit 2; fi
done
