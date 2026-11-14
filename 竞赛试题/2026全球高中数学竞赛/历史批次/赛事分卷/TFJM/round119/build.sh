#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p sources
for f in Preamble Q1 Q2 Q4 Q5 Q6 Q7 Appendix; do
  cp "../round112/sources/$f.tex" "sources/$f.tex"
done
for f in Preamble Q1 Q2 Q3 Q4 Q5 Q6 Q7 Appendix; do
  ( cd sources && xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$f.tex" > "$f-pass1.log" 2>&1 && xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$f.tex" > "$f-pass2.log" 2>&1 )
done
xelatex -interaction=nonstopmode -halt-on-error -file-line-error TFJM2026_V2_full_working_corrected.tex > master-pass1.log 2>&1
xelatex -interaction=nonstopmode -halt-on-error -file-line-error TFJM2026_V2_full_working_corrected.tex > master-pass2.log 2>&1
echo "Full 2026 TFJM2 V2 working draft built; inspect and compare PDF pages with original before certifying."
