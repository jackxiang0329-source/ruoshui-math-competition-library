#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for f in 第116轮_ETEAM2026_all9_Q3_Q5_source_audited 第116轮_ETEAM2026_Q3_Q4_Q5_from_nine_source; do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$f.tex" > "$f.pass1.log" 2>&1
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$f.tex" > "$f.pass2.log" 2>&1
done
if grep -Ei 'Overfull \\hbox|Missing character:|LaTeX Error:' "第116轮_ETEAM2026_Q3_Q4_Q5_from_nine_source.pass2.log" "第116轮_ETEAM2026_all9_Q3_Q5_source_audited.pass2.log"; then
  echo "Investigate source/layout warnings"; exit 2
fi
echo 'XeLaTeX double-pass complete; inspect all PDF page images manually before final certification.'
