# -*- coding: utf-8 -*-
"""从本工程目录使用 XeLaTeX 编译两遍，不依赖本机绝对路径。"""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
for _ in range(2):
    subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=ROOT, check=True)
log = (ROOT / "main.log").read_text(encoding="utf-8", errors="replace")
for tag in ("Missing character", "Overfull"):
    lines = [line for line in log.splitlines() if tag in line]
    print(tag, len(lines))
print(ROOT / "main.pdf")
