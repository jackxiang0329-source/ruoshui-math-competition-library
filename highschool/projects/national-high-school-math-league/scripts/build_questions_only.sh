#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/check_questions_only.py

mkdir -p build
output_dir="$PWD/build"
staging_dir="$(mktemp -d "$output_dir/questions-source.XXXXXX")"
trap 'rm -rf -- "$staging_dir"' EXIT
cp -R main-questions.tex league-tex "$staging_dir/"
mkdir -p "$staging_dir/scripts"
cp scripts/prepare_questions_publication.py "$staging_dir/scripts/"

cd "$staging_dir"
python3 scripts/prepare_questions_publication.py --in-place \
  --report publication_notes.json
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error \
  -jobname=highschool-questions main-questions.tex
mv highschool-questions.pdf publication_notes.json "$output_dir/"
printf 'Questions-only PDF: %s/highschool-questions.pdf\n' "$output_dir"
