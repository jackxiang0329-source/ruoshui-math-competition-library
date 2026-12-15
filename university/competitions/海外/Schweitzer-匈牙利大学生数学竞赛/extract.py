# -*- coding: utf-8 -*-
"""抽取某年 PDF 文本为干净 UTF-8：t_YYYY_p.txt(试题) / _s.txt(解析) / _e.txt(英文版)。"""
import pypdf, io, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(ROOT, "raw-pdf")
TXT = os.path.join(ROOT, "raw-text")
os.makedirs(TXT, exist_ok=True)

def clean(t):
    return "".join(c for c in t if c in "\n\t" or ord(c) >= 32)

def extract(src, year, kind):
    r = pypdf.PdfReader(src)
    txt = "\n\n".join((p.extract_text() or "") for p in r.pages)
    out = os.path.join(TXT, f"t_{year}_{kind}.txt")
    io.open(out, "w", encoding="utf-8").write(clean(txt))
    print(year, kind, "pages", len(r.pages), "chars", len(txt))

y = sys.argv[1]
if os.path.exists(os.path.join(PDF, f"schweitzer-{y}.pdf")):
    extract(os.path.join(PDF, f"schweitzer-{y}.pdf"), y, "p")
if os.path.exists(os.path.join(PDF, f"schweitzer-{y}-meg.pdf")):
    extract(os.path.join(PDF, f"schweitzer-{y}-meg.pdf"), y, "s")
if os.path.exists(os.path.join(PDF, f"schweitzer-{y}-eng.pdf")):
    extract(os.path.join(PDF, f"schweitzer-{y}-eng.pdf"), y, "e")
print("done", y)
