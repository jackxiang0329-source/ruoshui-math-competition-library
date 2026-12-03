# -*- coding: utf-8 -*-
"""在仓库内编译中文主文件，两遍成功后替换 PDF。"""
from pathlib import Path
import subprocess
import tempfile
import shutil

ROOT = Path(__file__).resolve().parent
MAIN = ROOT / "匈牙利大学生数学竞赛.tex"
PDF = ROOT / "匈牙利大学生数学竞赛.pdf"
with tempfile.TemporaryDirectory(prefix="schweitzer-") as tmp:
    for _ in range(2):
        subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error",
                        "-jobname=schweitzer", "-output-directory=" + tmp, str(MAIN)],
                       cwd=ROOT, check=True)
    log = (Path(tmp) / "schweitzer.log").read_text(encoding="utf-8", errors="replace")
    for label, pattern in [("错误", "!"), ("缺字", "Missing character"), ("Overfull", "Overfull")]:
        lines = [line for line in log.splitlines() if (line.startswith(pattern) if pattern == "!" else pattern in line)]
        print(label, len(lines))
        for line in lines[:10]:
            print(line)
    shutil.copyfile(Path(tmp) / "schweitzer.pdf", PDF)
print("OK ->", PDF)
