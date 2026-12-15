#!/usr/bin/env bash
# Build both verified ElegantBook transcription starter projects.
# Requirements: XeLaTeX, latexmk, Chinese fonts and TeX Live packages.
set -euo pipefail
cd "$(dirname "$0")/.."
for book in \
  "books/chen-zhong-contest-2024" \
  "books/cai-suilin-training-2ed"
do
  echo "== Building $book =="
  (
    cd "$book"
    latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
    test -s main.pdf
  )
done
echo "Both starter books compiled. This does NOT mean original full books were transcribed."
