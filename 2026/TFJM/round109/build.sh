#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
echo "TFJM2 2026 V2 Chinese CC BY-SA 4.0; 9 TeX source files, 2 passes each"
for stem in Preamble Q1 Q2 Q3 Q4 Q5 Q6 Q7 Appendix; do
  echo "--- Compiling $stem ---"
  (cd sources && xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$stem.tex" > "$stem"_pass1.log 2>&1)
  (cd sources && xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$stem.tex" > "$stem"_pass2.log 2>&1)
done
xelatex -interaction=nonstopmode -halt-on-error TFJM2026_V2_full_working.tex > full_pass1.log 2>&1
xelatex -interaction=nonstopmode -halt-on-error TFJM2026_V2_full_working.tex > full_pass2.log 2>&1
if grep -Eiq 'Overfull \\hbox|Missing character' full_pass2.log; then echo 'WARNING: investigate layout log'; fi
echo "Build completed: TFJM2026_V2_full_working.pdf"
