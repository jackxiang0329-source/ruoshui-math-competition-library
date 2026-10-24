# -*- coding: utf-8 -*-
"""编译流程：复制主文件为 _main.tex（ASCII 名）-> xelatex 两遍
-> 输出 PDF 到 ..\\成品\\ -> 日志质检 -> 清理中间文件。

用法：python build.py [--pilot]
    --pilot 时不动内容（试点范围由 mathbook.tex 里的 \\includeonly 控制）。
"""
import ctypes
import glob
import io
import os
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(D)                      # c:\MathTrans\mathbook
MAIN = os.path.join(D, "mathbook.tex")
TMP = os.path.join(D, "_main.tex")
OUTPDF = os.path.join(ROOT, "成品")
PDF_NAME = "X数学推文合集.pdf"

os.makedirs(OUTPDF, exist_ok=True)

shutil.copy2(MAIN, TMP)
os.chdir(D)

CONSOLE = os.path.join(D, "_xelatex_console.txt")   # 勿用 _main.out：那是 LaTeX 的交叉引用文件
# 三遍：第一遍写 label/aux，第二遍解析 \pageref（手工目录页码），第三遍稳定页眉与页码
PASSES = 3
if "--passes" in sys.argv:                 # qa_check.py 回收错误时用 1 遍即可（快 3 倍）
    PASSES = int(sys.argv[sys.argv.index("--passes") + 1])
# 真错误行：-file-line-error 下形如 "./accounts/X.tex:45: Undefined control sequence."
# 或 "! LaTeX Error: ..."。正常读取文件的行以 "(" 开头，不会误报。
ERRPAT = re.compile(r"^(?:!|[\w./\\-]+\.(?:tex|sty|cls|def):\d+:)", re.M)
for i in range(PASSES):
    with open(CONSOLE, "wb") as fo:
        r = subprocess.run(["xelatex", "-interaction=nonstopmode",
                            "-file-line-error", "_main.tex"],
                           stdout=fo, stderr=subprocess.STDOUT)
    txt = io.open(CONSOLE, encoding="utf-8", errors="replace").read()
    errs_i = [l for l in txt.split("\n") if ERRPAT.match(l)]
    # 保留每遍 log：第二遍会覆盖第一遍，出错时无从查证
    logf = os.path.join(D, "_main.log")
    if os.path.exists(logf):
        shutil.copyfile(logf, os.path.join(D, "_pass%d.log" % (i + 1)))
    print("pass %d/%d  exit=%d  错误行=%d" % (i + 1, PASSES, r.returncode, len(errs_i)),
          flush=True)
    for l in errs_i[:20]:
        print("    ", l.strip()[:200], flush=True)
    if not os.path.exists(os.path.join(D, "_main.pdf")):
        print(txt[-5000:])
        raise SystemExit("xelatex 未产出 PDF")

dst = os.path.join(OUTPDF, PDF_NAME)
if os.path.exists(dst):
    os.remove(dst)
os.replace(os.path.join(D, "_main.pdf"), dst)

# 留一份末遍 log 供 qa_check.py 做"错误块回收"（_main.* 稍后会被清掉）
shutil.copyfile(os.path.join(D, "_main.log"), os.path.join(D, "_build.log"))

# ---- 日志质检 ----
log = io.open(os.path.join(D, "_main.log"), encoding="utf-8", errors="replace").read()
lines = log.split("\n")
# -file-line-error 的报错形如 "accounts/X.tex:123: Missing $ inserted."
# 老写法只看 "^!" 会漏掉 99% 的真错误（那次"错误:0"其实有 932 处）
errs = [l for l in lines if ERRPAT.match(l) or l.startswith("!")]
miss = [l for l in lines if "Missing character" in l]
over = [l for l in lines if "Overfull" in l]
under = [l for l in lines if "Underfull" in l]
pg = [l for l in lines if l.startswith("Output written")]
rep = ["错误:%d  缺字:%d  Overfull:%d  Underfull:%d" % (len(errs), len(miss), len(over), len(under))]
rep += [l.strip()[:200] for l in pg]
rep.append("")
rep += ["== 错误 =="] + [l.strip()[:200] for l in errs[:60]]
rep += ["", "== 缺字（去重） =="]
seen = []
for l in miss:
    k = l.strip()[:120]
    if k not in seen:
        seen.append(k)
rep += seen[:40]
io.open(os.path.join(D, "_build_report.txt"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
print("\n".join(rep[:3]))

# ---- 清理 _main.* ----
k32 = ctypes.windll.kernel32
for f in glob.glob(os.path.join(D, "_main.*")) + [CONSOLE]:
    if os.path.exists(f):
        k32.DeleteFileW(f)
print("OK ->", dst)
