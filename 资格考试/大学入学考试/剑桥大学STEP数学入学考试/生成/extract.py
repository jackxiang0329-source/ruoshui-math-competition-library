# -*- coding: utf-8 -*-
"""
把原始 PDF 的版式提取文本写入年度 JSON 归档，保留历史版本。

用的是 MiKTeX 自带的 poppler 工具（无需额外安装）：
    pdfinfo   取页数
    pdftotext -layout  按版式抽取正文

用法：python extract.py
"""
import os
import subprocess
import sys
from text_archive import save_text

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_DIR = os.path.join(ROOT, "原始资料")
TXT_DIR = os.path.join(ROOT, "原始资料")

PDFINFO = os.environ.get("PDFINFO", "pdfinfo")
PDFTOTEXT = os.environ.get("PDFTOTEXT", "pdftotext")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, timeout=180)
    return r.stdout, r.stderr


def main():
    os.makedirs(TXT_DIR, exist_ok=True)
    pdfs = sorted(f for f in os.listdir(PDF_DIR) if f.lower().endswith(".pdf"))
    print(f"待抽取 {len(pdfs)} 份 PDF -> {TXT_DIR}\n")

    ok = 0
    for name in pdfs:
        src = os.path.join(PDF_DIR, name)
        base = os.path.splitext(name)[0]

        out, _ = run([PDFINFO, src])
        pages = ""
        for line in out.decode("utf-8", "ignore").splitlines():
            if line.startswith("Pages:"):
                pages = line.split(":", 1)[1].strip()
                break

        result = subprocess.run([PDFTOTEXT, "-layout", "-enc", "UTF-8", src, "-"],
                                capture_output=True, timeout=180, check=True)
        text = result.stdout.decode("utf-8")
        dst = save_text(TXT_DIR, base + "-版式.txt", text)
        size = len(result.stdout)
        ok += 1
        flag = ""
        if size < 500:
            flag = "   <-- 文本极少，可能是扫描件/需 OCR"
        print(f"  {name}\n      {pages} 页 -> {dst.name}::{base}-版式.txt  ({size} bytes){flag}")

    print(f"\n完成：{ok} 份")


if __name__ == "__main__":
    main()
