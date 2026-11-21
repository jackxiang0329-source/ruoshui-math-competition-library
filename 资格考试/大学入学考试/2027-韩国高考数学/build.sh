#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
BUILD_DIR="$SCRIPT_DIR/.build"
mkdir -p "$BUILD_DIR"
unzip -o "$SCRIPT_DIR/source_and_figures.zip" -d "$BUILD_DIR" >/dev/null
cd "$BUILD_DIR"
xelatex -interaction=nonstopmode -halt-on-error main.tex >/dev/null
xelatex -interaction=nonstopmode -halt-on-error main.tex >/dev/null
cp main.pdf "$SCRIPT_DIR/rebuilt.pdf"
echo "Built: $SCRIPT_DIR/rebuilt.pdf"
