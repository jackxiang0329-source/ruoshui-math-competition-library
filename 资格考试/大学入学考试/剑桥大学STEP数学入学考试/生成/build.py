# -*- coding: utf-8 -*-
"""编译流程：复制主文件为 _main.tex（ASCII 名）-> xelatex 两遍 -> 输出中文名 -> 日志质检 -> 清理。"""
import ctypes
import glob
import io
import os
import shutil
import subprocess

D = r"C:\MathTrans\step\生成"
MAIN = os.path.join(D, "step.tex")
TMP = os.path.join(D, "_main.tex")
PDF = os.path.join(D, "剑桥STEP数学入学考试题及解答.pdf")

shutil.copy2(MAIN, TMP)
os.chdir(D)
OUT = os.path.join(D, "_xelatex_console.txt")   # 勿用 _main.out：那是 LaTeX 自己的交叉引用文件
for _ in range(2):
    with open(OUT, "wb") as fo:
        r = subprocess.run(["xelatex", "-interaction=nonstopmode",
                            "-halt-on-error", "_main.tex"],
                           stdout=fo, stderr=subprocess.STDOUT)
    if r.returncode != 0:
        txt = io.open(OUT, encoding="utf-8", errors="replace").read()
        print(txt[-4000:])
        raise SystemExit("xelatex 失败")
if os.path.exists(PDF):
    os.remove(PDF)
os.replace(os.path.join(D, "_main.pdf"), PDF)

# 日志质检
log = io.open(os.path.join(D, "_main.log"), encoding="utf-8", errors="replace").read()
errs = [l for l in log.split("\n") if l.startswith("!")]
miss = [l for l in log.split("\n") if "Missing character" in l]
over = [l for l in log.split("\n") if "Overfull" in l]
print("错误:%d 缺字:%d Overfull:%d" % (len(errs), len(miss), len(over)))
for l in (errs + miss + over)[:30]:
    print("  ", l.strip()[:160])

# 清理 _main.*（用 DeleteFileW 永久删除）
k32 = ctypes.windll.kernel32
for f in glob.glob(os.path.join(D, "_main.*")) + [OUT]:
    if os.path.exists(f):
        k32.DeleteFileW(f)
print("OK ->", PDF)
