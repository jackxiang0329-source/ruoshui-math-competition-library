# -*- coding: utf-8 -*-
"""编译流程：复制主文件为 _main.tex -> xelatex 两遍 -> 重命名回中文名 -> 清理。"""
import os, shutil, subprocess, glob, ctypes, io

D = r"C:\MathTrans\schweitzer\生成"
MAIN = os.path.join(D, "schweitzer.tex")
TMP = os.path.join(D, "_main.tex")
PDF = os.path.join(D, "施魏策尔竞赛试题及解答.pdf")

shutil.copy2(MAIN, TMP)
os.chdir(D)
for _ in range(2):
    r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error",
                        "_main.tex"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(r.stdout[-4000:])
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
for f in glob.glob(os.path.join(D, "_main.*")):
    k32.DeleteFileW(f)
print("OK ->", PDF)
