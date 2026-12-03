#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for pass in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error 第120轮_GitHub_verified_audit.tex > "round120_remote_pass${pass}.log" 2>&1
done
if grep -E 'Overfull|Missing character|LaTeX Error' round120_remote_pass2.log; then
  echo "Compile warnings/errors present" >&2
  exit 2
fi
pdfinfo 第120轮_GitHub_verified_audit.pdf | grep Pages
