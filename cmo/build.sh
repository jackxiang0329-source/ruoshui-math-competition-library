#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
name='CMO_1986-2026_中文试题汇编_65图精修版'
for i in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error "$name.tex"
done
printf 'Generated: %s.pdf\n' "$name"
