# -*- coding: utf-8 -*-
"""_cen.py —— 精确统计居中块：单行内容（短式）vs 多行（推导），并给出行内/左对齐比例。"""
import glob
import io
import re
import sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
BLOCK = re.compile(r'\\begin\{center\}(.*?)\\end\{center\}', re.S)
one, multi, widths = 0, 0, Counter()
for f in sorted(glob.glob('accounts/*.tex')):
    t = io.open(f, encoding='utf-8', errors='replace').read()
    for m in BLOCK.finditer(t):
        body = [l.strip() for l in m.group(1).split('\n')
                if l.strip() and not l.strip().startswith('%')
                and 'adjustbox' not in l and not l.strip().startswith('\\end')
                and not l.strip().startswith('\\begin')]
        if len(body) <= 1:
            one += 1
            widths[len(body[0]) if body else 0] += 1
        else:
            multi += 1
print('居中块：单行内容 = %d，多行 = %d' % (one, multi))
print('单行块的源码长度分布（前 8 档）:', widths.most_common(8))
left = 0
for f in sorted(glob.glob('accounts/*.tex')):
    t = io.open(f, encoding='utf-8', errors='replace').read()
    left += len(re.findall(r'^\\noindent', t, re.M))
print('左对齐行(\\noindent 起) =', left)
print('→ 居中:左对齐 ≈ %.2f : 1' % (one / max(1, left)))
