# -*- coding: utf-8 -*-
"""编译指定题集；默认编译俄罗斯大学生数学竞赛题典。"""
from pathlib import Path
import argparse
import subprocess

ROOT = Path(__file__).resolve().parent
BOOKS = [
    "大学生数学竞赛试题选.tex",
    "俄罗斯大学生数学竞赛题典.tex",
    "普里霍多夫斯基大学生数学竞赛题集.tex",
    "全俄大学生网络奥林匹克竞赛备赛题集.tex"
]
parser = argparse.ArgumentParser()
parser.add_argument("book", nargs="?", choices=BOOKS, default=BOOKS[1])
parser.add_argument("--all", action="store_true", help="编译四本题集")
args = parser.parse_args()
for book in BOOKS if args.all else [args.book]:
    for _ in range(2):
        subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", book], cwd=ROOT, check=True)
