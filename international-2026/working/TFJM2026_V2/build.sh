#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# All sources are in this same repository directory; no older round dependencies.
python3 ../../scripts/check_tfjm_round122.py
for f in Preamble Q1 Q2 Q3 Q4 Q5 Q6 Q7 Appendix; do
  ( cd sources
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error "$f.tex" > "$f-pass1.log" 2>&1
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error "$f.tex" > "$f-pass2.log" 2>&1
  )
done
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error TFJM2026_V2_full_working_corrected.tex > master-pass1.log 2>&1
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error TFJM2026_V2_full_working_corrected.tex > master-pass2.log 2>&1
echo 'All source compilation passes finished; human PDF visual/math checking still required.'
