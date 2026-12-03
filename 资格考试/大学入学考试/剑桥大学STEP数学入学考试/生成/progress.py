# -*- coding: utf-8 -*-
"""统计 papers/ 下每份文档的录入进度（用 Python 读 UTF-8，避免 PowerShell 按 GBK 误读）。"""
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

D = r"C:\MathTrans\step\生成"

done, pend = [], []
for f in sorted(glob.glob(os.path.join(D, "papers", "*.tex"))):
    s = io.open(f, encoding="utf-8").read()
    sub = len(re.findall(r"\\subsection\*", s))
    todo = len(re.findall(r"^\s*%\s*待译", s, re.M))
    name = os.path.basename(f)
    if todo == 0:
        done.append((name, sub))
    else:
        pend.append((name, sub, todo))

print(f"已录入完成: {len(done)} 份")
print(f"仍待录入  : {len(pend)} 份")
print(f"全书剩余占位符: {sum(p[2] for p in pend)}")

print("\n--- 待录入明细 ---")
for name, sub, todo in pend[:20]:
    print(f"  {name:<52} {sub - todo}/{sub} 题")
if len(pend) > 20:
    print(f"  ...（共 {len(pend)} 份）")

print("\n--- 已完成明细 ---")
print("  " + "、".join(n[:-4] for n, _ in done[:12]) + (" ..." if len(done) > 12 else ""))
