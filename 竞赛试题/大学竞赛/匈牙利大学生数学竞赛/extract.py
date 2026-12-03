# -*- coding: utf-8 -*-
"""抽取某年 PDF 文本为干净 UTF-8：YYYY-原文试题.txt / YYYY-原文题解.txt / YYYY-英文试题.txt。"""
import pypdf, io, os, sys
from pathlib import Path

PDF = str(Path(__file__).resolve().parent / "原始资料")
TXT = PDF

def clean(t):
    return "".join(c for c in t if c in "\n\t" or ord(c) >= 32)

def extract(src, year, kind):
    r = pypdf.PdfReader(src)
    txt = "\n\n".join((p.extract_text() or "") for p in r.pages)
    kind_name = {"p": "原文试题", "s": "原文题解", "e": "英文试题"}[kind]
    out = os.path.join(TXT, f"{year}-{kind_name}.txt")
    io.open(out, "w", encoding="utf-8").write(clean(txt))
    print(year, kind, "pages", len(r.pages), "chars", len(txt))

y = sys.argv[1]
if os.path.exists(os.path.join(PDF, f"{y}-原文试题.pdf")):
    extract(os.path.join(PDF, f"{y}-原文试题.pdf"), y, "p")
if os.path.exists(os.path.join(PDF, f"{y}-原文题解.pdf")):
    extract(os.path.join(PDF, f"{y}-原文题解.pdf"), y, "s")
if os.path.exists(os.path.join(PDF, f"{y}-英文试题.pdf")):
    extract(os.path.join(PDF, f"{y}-英文试题.pdf"), y, "e")
print("done", y)
