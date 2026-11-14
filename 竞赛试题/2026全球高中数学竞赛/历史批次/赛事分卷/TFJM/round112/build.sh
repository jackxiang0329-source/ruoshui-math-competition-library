#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p sources
for n in Preamble Q1 Q2 Q4 Q7 Appendix; do
  cp "../round109/sources/$n.tex" "sources/$n.tex"
done
for n in Preamble Q1 Q2 Q3 Q4 Q5 Q6 Q7 Appendix; do
  (cd sources && xelatex -interaction=nonstopmode -halt-on-error "$n.tex" > "$n-pass1.log" 2>&1)
  (cd sources && xelatex -interaction=nonstopmode -halt-on-error "$n.tex" > "$n-pass2.log" 2>&1)
done
xelatex -interaction=nonstopmode -halt-on-error TFJM2026_V2_full_working.tex > whole-pass1.log 2>&1
xelatex -interaction=nonstopmode -halt-on-error TFJM2026_V2_full_working.tex > whole-pass2.log 2>&1
echo "Built TFJM2026_V2_full_working.pdf; inspect warning logs and visually render every page"
