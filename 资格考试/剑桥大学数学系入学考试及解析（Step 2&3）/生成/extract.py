# -*- coding: utf-8 -*-
"""
把 PDF/ 下的每份试卷抽取为纯文本，存到 文本/ ，作为翻译底本。

用的是 MiKTeX 自带的 poppler 工具（无需额外安装）：
    pdfinfo   取页数
    pdftotext -layout  按版式抽取正文

用法：python extract.py
"""
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_DIR = os.path.join(ROOT, "PDF")
TXT_DIR = os.path.join(ROOT, "文本")

BIN = r"C:\soft\MiKTeX\miktex\bin\x64"
PDFINFO = os.path.join(BIN, "pdfinfo.exe")
PDFTOTEXT = os.path.join(BIN, "pdftotext.exe")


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
        dst = os.path.join(TXT_DIR, base + ".txt")

        out, _ = run([PDFINFO, src])
        pages = ""
        for line in out.decode("utf-8", "ignore").splitlines():
            if line.startswith("Pages:"):
                pages = line.split(":", 1)[1].strip()
                break

        with open(dst, "w", encoding="utf-8", newline="\n") as f:
            subprocess.run([PDFTOTEXT, "-layout", "-enc", "UTF-8", src, dst],
                           capture_output=True, timeout=180)
        size = os.path.getsize(dst)
        ok += 1
        flag = ""
        if size < 500:
            flag = "   <-- 文本极少，可能是扫描件/需 OCR"
        print(f"  {name}\n      {pages} 页 -> {base}.txt  ({size} bytes){flag}")

    print(f"\n完成：{ok} 份")


if __name__ == "__main__":
    main()
