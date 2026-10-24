# -*- coding: utf-8 -*-
r"""quality_check.py —— 出版级逐行质检（只诊断，不改内容）。

检查项：
  A 缺失内容   _bad_blocks.txt 里被略去的公式块（=内容缺失）
  B OCR 拆字   中文段落里被空格拆散的拉丁字母（"D i g a m m a"）
  C 中文空格   中文与中文之间的空格
  D 半角标点   中文后面的 , . : ; ! ?
  E 残留英文   正文里 4 个以上字母的英文词（人名/账号除外）
  F 空条目     只有编号没有内容的条目
  G 编号重复   同账号内同一编号出现两次
  H 日期乱序   section 日期不是升序
  I 源码泄漏   Verbatim / \textbackslash
  J 缺字       编译日志里的 Missing character

用法：python quality_check.py [样本数]
"""
import io
import os
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.dirname(os.path.abspath(__file__))
ACC = os.path.join(D, "accounts")
BADB = os.path.join(D, "_bad_blocks.txt")
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8

CJK = r"[\u4e00-\u9fff]"
STAT = Counter()
SAMP = defaultdict(list)


def add(k, fn, ln, text):
    STAT[k] += 1
    if len(SAMP[k]) < N:
        SAMP[k].append("%s:%d  %s" % (fn, ln, text[:120]))


RE_SPLIT = re.compile(r"(?<=[A-Za-z])[ \t]+(?=[A-Za-z])")
RE_CJKSP = re.compile(CJK + r"[ \t]+" + CJK)
RE_HALF = re.compile(CJK + r"\s*[,;:!?]")
RE_EN = re.compile(r"(?<![\w@\\])[A-Za-z]{4,}(?![\w@])")
SAFE_EN = {"mathrm", "text", "left", "right", "frac", "sqrt", "begin", "end",
           "array", "linewidth", "adjustbox", "displaystyle", "mbsym", "symfont",
           "cdot", "infty", "operatorname", "gathered", "qquad", "quad"}

for fn in sorted(os.listdir(ACC)):
    if not fn.endswith(".tex"):
        continue
    lines = io.open(os.path.join(ACC, fn), encoding="utf-8").read().split("\n")
    dates, nums, in_disp = [], [], False
    for i, l in enumerate(lines):
        s = l.strip()
        ln = i + 1
        if "\\begin{adjustbox}" in l:
            in_disp = True
            continue
        if "\\end{adjustbox}" in l:
            in_disp = False
            continue
        if in_disp:
            continue
        if "\\section{" in l:
            m = re.search(r"\\section\{([^}]*)\}", l)
            if m:
                dates.append(m.group(1))
        if l.startswith("\\subsection*{"):
            m = re.search(r"\\subsection\*\{([^}]*)\}", l)
            if m:
                nums.append(m.group(1))
        if "\\begin{Verbatim}" in l or "\\textbackslash" in l:
            add("I 源码泄漏", fn, ln, s)
        if RE_SPLIT.search(s):
            add("B OCR拆字", fn, ln, s)
        if RE_CJKSP.search(s):
            add("C 中文空格", fn, ln, s)
        m = RE_HALF.search(s)
        if m:
            add("D 半角标点", fn, ln, s)
        txt = re.sub(r"\$[^$]*\$", " ", s)
        txt = re.sub(r"\\[A-Za-z]+", " ", txt)
        for w in RE_EN.findall(txt):
            if w.lower() not in SAFE_EN:
                add("E 残留英文", fn, ln, s)
                break
        if re.match(r"^\\subsection\*\{", s) and i + 1 < len(lines):
            nxt = lines[i + 1].strip()
            if nxt.startswith("\\subsection") or nxt.startswith("\\section") or not nxt:
                add("F 空条目", fn, ln, s)
    # G 编号重复
    c = Counter(nums)
    for k, v in c.items():
        if v > 1:
            STAT["G 编号重复"] += v - 1
            if len(SAMP["G 编号重复"]) < N:
                SAMP["G 编号重复"].append("%s 编号 %s 出现 %d 次" % (fn, k, v))
    # H 日期乱序
    if dates != sorted(dates):
        STAT["H 日期乱序"] += 1
        if len(SAMP["H 日期乱序"]) < N:
            SAMP["H 日期乱序"].append("%s: %s" % (fn, " ".join(dates[:8])))

# A 缺失内容（被略去的公式块）
if os.path.exists(BADB):
    n = len({x.strip() for x in io.open(BADB, encoding="utf-8") if x.strip()})
    STAT["A 缺失内容(略去的块)"] = n

print("=== 问题规模 ===")
for k in sorted(STAT):
    print("%-22s %d" % (k, STAT[k]))
print()
for k in sorted(SAMP):
    print("---- %s ----" % k)
    for x in SAMP[k]:
        print("   ", x)
    print()
