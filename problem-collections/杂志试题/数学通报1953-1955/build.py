# -*- coding: utf-8 -*-
"""编译合订主文件，两遍成功后更新同名 PDF。"""
from pathlib import Path
import subprocess
import tempfile
import shutil

ROOT = Path(__file__).resolve().parent
MAIN = ROOT / "数学通报-1953-1955-征解题汇总.tex"
PDF = ROOT / "数学通报-1953-1955-征解题汇总.pdf"
with tempfile.TemporaryDirectory(prefix="tongbao-") as tmp:
    for _ in range(2):
        subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "-jobname=tongbao", "-output-directory=" + tmp, str(MAIN)], cwd=ROOT, check=True)
    log = (Path(tmp) / "tongbao.log").read_text(encoding="utf-8", errors="replace")
    for label, pattern in [("错误", "!"), ("缺字", "Missing character"), ("Overfull", "Overfull")]:
        lines = [line for line in log.splitlines() if (line.startswith(pattern) if pattern == "!" else pattern in line)]
        print(label, len(lines))
        for line in lines[:10]:
            print(line)
    shutil.copyfile(Path(tmp) / "tongbao.pdf", PDF)
print("OK ->", PDF)
