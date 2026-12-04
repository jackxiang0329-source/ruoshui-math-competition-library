# -*- coding: utf-8 -*-
"""中译稿质检：标点、错漏、括号平衡、公式异常、非译残留。
扫描按年度合订的 STEP 正文，报告写入 原始资料/_qc.txt。"""
import glob
import io
import os
import re

D = os.path.dirname(os.path.abspath(__file__))
TXT = os.path.join(os.path.dirname(D), "原始资料")
files = sorted(glob.glob(os.path.join(D, "????年STEP考试资料.tex")), reverse=True)
if not files:
    raise SystemExit("没有找到年度正文")
S = "\n".join(io.open(f, encoding="utf-8").read() for f in files)
lines = S.split("\n")
out = io.open(os.path.join(TXT, "_qc.txt"), "w", encoding="utf-8")

CODE = "\n".join(l for l in lines if not l.lstrip().startswith("%"))

out.write("=== 概览 ===\n")
out.write("居中公式 \\[: %d\n" % len(re.findall(r"\\\[", CODE)))
out.write("gathered 断行: %d\n" % len(re.findall(r"\\begin\{gathered\}", CODE)))
out.write("行内公式: %d\n" % len(re.findall(r"\\\((.*?)\\\)", CODE, re.S)))
out.write("\\\\subsection*: %d\n" % len(re.findall(r"\\subsection\*", CODE)))
out.write("待译占位符: %d\n" % len(re.findall(r"^\s*%\s*待译", S, re.M)))


def report(name, items, limit=15):
    out.write("\n=== %s：%d 处 ===\n" % (name, len(items)))
    for ln, txt in items[:limit]:
        out.write("  L%d: %s\n" % (ln, txt.strip()[:150]))


# ---- 1. 标点：中文语境中的半角标点 ----
bad = []
for i, l in enumerate(lines, 1):
    if l.lstrip().startswith("%"):
        continue
    for _m in re.finditer(r"[\u4e00-\u9fff]([,.;:?!])", l):
        bad.append((i, l))
report("中文后紧跟半角标点", bad)

# ---- 2. 重复/异常标点 ----
bad2 = [(i, l) for i, l in enumerate(lines, 1)
        if re.search(r"[，]{2,}|[。]{2,}|[、]{2,}|[；]{2,}|，，|。。", l)]
report("重复标点", bad2)

# ---- 3. 中文引号是否成对 ----
bad3 = []
for i, l in enumerate(lines, 1):
    if l.count("“") != l.count("”"):
        bad3.append((i, l))
report("中文引号不成对", bad3)

# ---- 4. 数学模式内的中文（应为 0）----
bad4 = []
for i, l in enumerate(lines, 1):
    if l.lstrip().startswith("%"):
        continue
    for m in re.finditer(r"\$([^$]+)\$", l):
        if re.search(r"[\u4e00-\u9fff]", m.group(1)):
            bad4.append((i, l))
    for m in re.finditer(r"\\\((.*?)\\\)", l):
        if re.search(r"[\u4e00-\u9fff]", m.group(1)):
            bad4.append((i, l))
report("数学模式内出现中文", bad4)

# ---- 5. 公式异常 ----
bad5 = []
for i, l in enumerate(lines, 1):
    for m in re.finditer(r"\$([^$]+)\$", l):
        e = m.group(1)
        if not e.strip():
            bad5.append((i, "空公式"))
        if re.search(r"\^\s*\^\s*\^|_\s*_\s*_", e) or re.search(r"\^\s*[)}]|_\s*[)}]", e):
            bad5.append((i, "上/下标异常: " + e))
        if re.search(r"(\+\+|--|\+-|-\+|==|//)", e):
            bad5.append((i, "连续运算符: " + e))
        if re.search(r"\\frac\{\s*\}\{\s*\}", e):
            bad5.append((i, "空分式: " + e))
        if e.count("(") != e.count(")"):
            bad5.append((i, "括号不平衡: " + e))
        if e.count("{") != e.count("}"):
            bad5.append((i, "花括号不平衡: " + e))
report("公式异常", bad5)

# ---- 6. 行内公式过长（>20 应居中而未居中）----
bad6 = [(i, l) for i, l in enumerate(lines, 1)
        for m in re.finditer(r"\$([^$]+)\$", l) if len(m.group(1)) > 20]
report("行内公式 >20 字符", bad6)

# ---- 7. 疑似 OCR 噪声：非常用符号残留 ----
noise = []
for i, l in enumerate(lines, 1):
    if l.lstrip().startswith("%"):
        continue
    for ch in l:
        o = ord(ch)
        if 0x2070 <= o <= 0x209F or 0x00B0 <= o <= 0x00B9:
            if ch in "°·":                    # 常用作分隔符，非残留
                continue
            noise.append((i, "残留上下标字符 %r -> %s" % (ch, l.strip()[:100])))
report("残留 Unicode 上下标", noise)

# ---- 8. 全角/半角括号混用 ----
bad8 = [(i, l) for i, l in enumerate(lines, 1)
        if re.search(r"[\u4e00-\u9fff]\(", l) or re.search(r"\)[\u4e00-\u9fff]", l)]
report("中文旁的半角括号", bad8)

# ---- 9. 未翻译的英文残留（连续 4 个以上英文单词的正文行）----
# 先标出「公式/绘图块」内部的行：换行后的续行不含反斜杠也无中文，
# 否则会被误判成"未翻译的英文"。涵盖 display 公式 \[ ... \] 与 tikzpicture。
in_math, in_tikz, math_lines = False, False, set()
for i, l in enumerate(lines, 1):
    if in_math or in_tikz:
        math_lines.add(i)
    if "\\begin{tikzpicture}" in l and "\\end{tikzpicture}" not in l:
        in_tikz = True
    elif "\\end{tikzpicture}" in l:
        in_tikz = False
    has_open, has_close = "\\[" in l, "\\]" in l
    if has_open and has_close:
        math_lines.add(i)
    elif has_open:
        in_math = True
        math_lines.add(i)
    elif has_close:
        in_math = False

res = []
for i, l in enumerate(lines, 1):
    s = l.strip()
    if not s or s.startswith("%") or "\\" in s or i in math_lines:
        continue
    if re.search(r"[\u4e00-\u9fff]", s):
        continue
    words = re.findall(r"[A-Za-z]{2,}", s)
    if len(words) >= 4:
        res.append((i, l))
report("疑似未翻译的英文行", res, limit=25)

out.close()
print("qc 完成 -> 原始资料/_qc.txt")
