# -*- coding: utf-8 -*-
"""
把 PDF 转成「保留下标/上标信息」的文本，作为翻译底本。

原理：pdftotext 只按区输出字符，上下标位置信息全丢（x² 变 x2、| 会消失）。
改用 poppler 的 pdftohtml -xml，它给出每个文本片的 字号 + top/left/宽高，
于是可以：
  * 用字号判断哪些是上下标（字号明显偏小者）；
  * 用底边位置判断是下标还是上标；
  * 按 left 还原行内顺序。
输出中下标写作 _{...}，上标写作 ^{...}。

用法：
    python xml2text.py <pdf 路径>            # 打印到屏幕
    python xml2text.py <pdf 路径> <输出txt>   # 写入文件
"""
import os
import re
import subprocess
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

PDFTOHTML = r"C:\soft\MiKTeX\miktex\bin\x64\pdftohtml.exe"

FONTSPEC = re.compile(r'<fontspec id="(\d+)" size="(\d+)"[^>]*family="([^"]*)"')
TEXT = re.compile(r'<text top="(-?\d+)" left="(-?\d+)" width="(\d+)" '
                  r'height="(\d+)" font="(\d+)">(.*?)</text>', re.S)
TAG = re.compile(r"<[^>]+>")


def run_xml(pdf):
    r = subprocess.run([PDFTOHTML, "-xml", "-i", "-stdout", pdf],
                       capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def plain(s):
    s = TAG.sub("", s)
    s = (s.replace("&amp;", "&").replace("&lt;", "<")
          .replace("&gt;", ">").replace("&quot;", '"').replace("&#39;", "'"))
    return re.sub(r"\s+", " ", s)


def parse(xml):
    sizes = {int(i): int(s) for i, s, _f in FONTSPEC.findall(xml)}
    pages = []
    for chunk in xml.split("<page ")[1:]:
        els = []
        for top, left, w, h, fid, body in TEXT.findall(chunk):
            txt = plain(body).strip()
            if not txt:
                continue
            els.append({"top": int(top), "left": int(left), "w": int(w),
                        "h": int(h), "size": sizes.get(int(fid), 10),
                        "text": txt})
        pages.append(els)
    return pages


def convert_page(els):
    if not els:
        return []
    weighted = Counter()
    for e in els:
        weighted[e["size"]] += len(e["text"])
    base = weighted.most_common(1)[0][0]

    big = [e for e in els if e["size"] >= base * 0.95]
    small = [e for e in els if e["size"] < base * 0.95]

    # 按 top 聚类成行
    big.sort(key=lambda e: (e["top"], e["left"]))
    lines, cur = [], []
    ref = None
    for e in big:
        if ref is None or e["top"] - ref <= 9:
            cur.append(e)
            ref = e["top"] if ref is None else min(ref, e["top"])
        else:
            lines.append(cur)
            cur, ref = [e], e["top"]
    if cur:
        lines.append(cur)

    # 把小块挂到对应的行上
    for s in small:
        best, bestd = None, 10 ** 9
        for i, ln in enumerate(lines):
            tops = [e["top"] for e in ln]
            lefts = [e["left"] for e in ln]
            rights = [e["left"] + e["w"] for e in ln]
            if min(lefts) - 12 <= s["left"] <= max(rights) + 12:
                d = abs(s["top"] - min(tops))
                if d < bestd:
                    best, bestd = i, d
        if best is not None and bestd <= 14:
            lines[best].append(s)
        else:
            lines.append([s])

    out = []
    for ln in lines:
        ln.sort(key=lambda e: e["left"])
        ends = [e["top"] + e["h"] for e in ln if e["size"] >= base * 0.95]
        refend = max(ends) if ends else max(e["top"] + e["h"] for e in ln)

        buf = ""
        prev_right = None
        for e in ln:
            t = e["text"]
            if e["size"] < base * 0.95:
                bottom = e["top"] + e["h"]
                mark = "_" if bottom > refend - 1 else "^"
                buf += f"{mark}{{{t}}}"
                prev_right = e["left"] + e["w"]
                continue
            # 依据水平间隙补空格（字号越大，空格越宽）
            gap = None if prev_right is None else e["left"] - prev_right
            need = gap is not None and gap >= max(2.0, base * 0.14)
            if need and buf and not buf.endswith(" ") and not t.startswith(
                    (" ", ".", ",", ")", "]", ";", ":", "!", "?", "'", "’",
                     "%", "^", "_")):
                buf += " "
            buf += t
            prev_right = e["left"] + e["w"]
        out.append(re.sub(r"\s+", " ", buf).strip())
    return out


def to_text(pdf):
    pages = parse(run_xml(pdf))
    blocks = []
    for i, els in enumerate(pages, 1):
        blocks.append(f"===== 第 {i} 页 =====")
        blocks.extend(convert_page(els))
        blocks.append("")
    return "\n".join(blocks), len(pages)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return

    if sys.argv[1] == "--all":
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        pdf_dir = os.path.join(root, "PDF")
        out_dir = os.path.join(root, "文本", "xml")
        os.makedirs(out_dir, exist_ok=True)
        names = sorted(f for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf"))
        for i, name in enumerate(names, 1):
            base = os.path.splitext(name)[0]
            try:
                text, npages = to_text(os.path.join(pdf_dir, name))
            except Exception as e:                 # noqa: BLE001
                print(f"[{i}/{len(names)}] 失败 {name}: {e}")
                continue
            with open(os.path.join(out_dir, base + ".txt"), "w",
                      encoding="utf-8", newline="\n") as f:
                f.write(text)
            print(f"[{i}/{len(names)}] {base}.txt  ({npages} 页, {len(text)} 字符)")
        print(f"\n全部完成 -> {out_dir}")
        return

    text, npages = to_text(sys.argv[1])
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print(f"已写出 {sys.argv[2]}（{npages} 页）")
    else:
        print(text)


if __name__ == "__main__":
    main()
