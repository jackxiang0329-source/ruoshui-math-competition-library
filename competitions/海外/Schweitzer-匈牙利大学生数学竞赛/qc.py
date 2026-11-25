# -*- coding: utf-8 -*-
"""中文与公式质检：标点、错漏、括号平衡、公式异常。
适配施魏策尔工程：按主稿顺序扫描 years-*.tex。"""
import io, re, glob, os

D = os.path.dirname(os.path.abspath(__file__))
TXT = D
files = sorted(glob.glob(os.path.join(D, "years-*.tex")), reverse=True)
if not files:
    raise SystemExit("未找到年代正文")
S = "\n".join(io.open(f, encoding="utf-8").read() for f in files)
lines = S.split("\n")
out = io.open(os.path.join(TXT, "qc-report.txt"), "w", encoding="utf-8")

# 统计
out.write("=== 概览 ===\n")
out.write("居中公式 \\[: %d\n" % len(re.findall(r"\\\[", S)))
out.write("gathered 断行: %d\n" % len(re.findall(r"\\begin\{gathered\}", S)))
out.write("vmatrix: %d\n" % len(re.findall(r"\\begin\{vmatrix\}", S)))
inline = re.findall(r"\$([^$]+)\$", S)
out.write("行内公式: %d\n" % len(inline))
out.write("最长行内公式: %d 字符\n" % (max((len(x) for x in inline), default=0)))

def report(name, items, limit=15):
    out.write("\n=== %s：%d 处 ===\n" % (name, len(items)))
    for ln, txt in items[:limit]:
        out.write("  L%d: %s\n" % (ln, txt.strip()[:150]))

# ---- 1. 标点：中文语境中的半角标点 ----
bad = []
for i, l in enumerate(lines, 1):
    if l.startswith("%"):
        continue
    for m in re.finditer(r"[\u4e00-\u9fff]([,.;:?!])", l):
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
    for m in re.finditer(r"\$([^$]+)\$", l):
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
    for ch in l:
        o = ord(ch)
        if 0x2070 <= o <= 0x209F or 0x00B0 <= o <= 0x00B9:
            if ch in "°":
                continue
            noise.append((i, "残留上下标字符 %r -> %s" % (ch, l.strip()[:100])))
report("残留 Unicode 上下标", noise)

# ---- 8. 全角/半角括号混用 ----
bad8 = [(i, l) for i, l in enumerate(lines, 1)
        if re.search(r"[\u4e00-\u9fff]\(", l) or re.search(r"\)[\u4e00-\u9fff]", l)]
report("中文旁的半角括号", bad8)

out.close()
print("ok")
