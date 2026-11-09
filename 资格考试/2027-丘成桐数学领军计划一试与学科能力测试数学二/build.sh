#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v xelatex >/dev/null 2>&1; then
  echo "错误：未找到 xelatex，请安装 TeX Live 或 MiKTeX。" >&2
  exit 1
fi
mkdir -p build
for pass in 1 2 3; do
  printf 'XeLaTeX 编译 %s/3 ...\n' "$pass"
  xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
done
echo "编译完成：build/main.pdf（请再人工检查整本排版和数学内容）"
