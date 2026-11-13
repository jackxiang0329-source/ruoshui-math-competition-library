#!/usr/bin/env bash
# Locked CC BY-SA 4.0 French TFJM2 V2 full-paper local build; no Actions required.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
while read -r name expected; do
  file="$ROOT/working/TFJM2026_V2/sources/$name.tex"
  got="$(git hash-object "$file")"
  test "$got" = "$expected" || { echo "SOURCE LOCK FAIL: $name expected $expected got $got" >&2; exit 2; }
done <<'LOCKS'
Preamble 42469ea678fcdbb41cd791333a29b41a5a416238
Q1 0763ad8c4b8036b1f8736482552168e0f5e4a7e9
Q2 f3c841565d007c33948a68f534a590eaf73b6538
Q3 b7f4b9320220ec9af7ca9f1effb532f3cced009e
Q4 8be0ce52f6f2dc4ea8f61084350de83641c32502
Q5 ce31caa0a98717e0d21bbde1b7e88d5587c97207
Q6 b472dbbd8b36a3d098dc8c9633616ca6c492786d
Q7 de593385c7d3242ae56cfa5051d03201ba9a222c
Appendix 39beb7f597968b3e78d407601f5ae45d1c43ae9f
LOCKS
test "$(git hash-object "$ROOT/certified/TFJM2026_V2_8research.tex")" = "fbba1d730d9b8eb1a2a5f41b320edaa61d9560ce" || { echo 'CERTIFIED MASTER SOURCE LOCK FAIL' >&2; exit 2; }
for name in Preamble Q1 Q2 Q3 Q4 Q5 Q6 Q7 Appendix; do
  (cd "$ROOT/working/TFJM2026_V2/sources"
   for pass in 1 2; do
     xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error "$name.tex" > "$name-cert-pass$pass.log" 2>&1 || { tail -35 "$name-cert-pass$pass.log" >&2; exit 3; }
   done)
done
(cd "$ROOT/certified"
 for pass in 1 2; do
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error TFJM2026_V2_8research.tex > "TFJM2026_V2-cert-pass$pass.log" 2>&1 || { tail -35 "TFJM2026_V2-cert-pass$pass.log" >&2; exit 3; }
 done
 pages="$(pdfinfo TFJM2026_V2_8research.pdf | awk '/^Pages:/ {print $2}')"
 test "$pages" = 19 || { echo "WRONG PAGE COUNT: $pages" >&2; exit 4; }
 ! grep -Eq 'Overfull \\hbox' TFJM2026_V2-cert-pass2.log || { echo 'OVERFULL HBOX' >&2; exit 5; }
 sha256sum TFJM2026_V2_8research.pdf)
echo 'PASS: nine exact-source TeX files and certified 19-page master each built twice.'
