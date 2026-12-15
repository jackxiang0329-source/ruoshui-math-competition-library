#!/usr/bin/env bash
# Build the three ElegantBook projects; never report success without PDFs.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
template="$root/books/chen-zhong-contest-2024"
out="${1:-$root/build/cmc-three-books}"
mkdir -p "$out"
out="$(cd "$out" && pwd)"
for cmd in xelatex latexmk kpsewhich pdfinfo; do
  command -v "$cmd" >/dev/null || { echo "Missing dependency: $cmd" >&2; exit 1; }
done
test -s "$template/elegantbook.cls"
export TEXINPUTS="$template//:${TEXINPUTS:-}"
for pkg in ctex.sty fontspec.sty amsmath.sty mathtools.sty tcolorbox.sty adforn.sty; do
  kpsewhich "$pkg" >/dev/null || { echo "Missing TeX package: $pkg" >&2; exit 1; }
done
for dir in yin-yang-cmc-review-2ed xu-lu-summer-camp-contest chen-cmc-exercises-3ed; do
  dest="$out/$dir"
  mkdir -p "$dest"
  echo "Building $dir"
  (
    cd "$root/books/$dir"
    rm -f "$dest/main.pdf"
    latexmk -gg -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir="$dest" main.tex
  ) 2>&1 | tee "$dest/build.log"
  test -s "$dest/main.pdf"
  pdfinfo "$dest/main.pdf" | tee "$dest/pdfinfo.txt"
  if grep -Ei 'Missing character:|Undefined control sequence|LaTeX Error:|Emergency stop|Fatal error' "$dest/main.log"; then
    echo "Blocking diagnostic in $dir" >&2
    exit 1
  fi
  grep -E 'Overfull|Underfull|LaTeX Warning|Package .* Warning' "$dest/main.log" > "$dest/layout-warnings.txt" || true
  echo "Compiled: $dir (visual inspection still required)"
done
echo "All three compiled successfully; inspect layout-warnings.txt and rendered pages before marking final acceptance."
