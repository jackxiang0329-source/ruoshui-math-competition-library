#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
name="第115轮_ETEAM2026_Q7_Q8_Q9_Chinese_sourcechecked"
xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$name.tex" > 第115轮_build_pass1.log 2>&1
xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$name.tex" > 第115轮_build_pass2.log 2>&1
if grep -Eiq 'Overfull|Missing character|LaTeX Error' 第115轮_build_pass2.log; then
  echo "QA FAILED: look for overflow, missing glyph or LaTeX error" >&2
  exit 2
fi
pdfinfo "$name.pdf" | grep Pages
echo "Rendered PDF must still be visually inspected page-by-page."
