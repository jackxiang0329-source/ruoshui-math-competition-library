# -*- coding: utf-8 -*-
"""_vr2.py —— 核实第二轮质检的三项主张：参考文献页眉、空白条目、正文居中比例。"""
import glob
import io
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

print('== 1) 参考文献/前言等的页眉：有没有 markboth 之类 ==')
mb = io.open('mathbook.tex', encoding='utf-8', errors='replace').read()
print('   mathbook.tex 里 markboth 次数 =', mb.count('markboth'))
for f in ('refs.tex', 'preface.tex', 'symbols.tex', 'sources.tex'):
    t = io.open(f, encoding='utf-8', errors='replace').read()
    print('   %-12s chapter*=%d  markboth=%d  pagestyle=%d'
          % (f, t.count('chapter*'), t.count('markboth'), t.count('pagestyle')))

print('\n== 2) 空白条目：正文里有没有"只有编号、没有内容"的条目 ==')
ENT = re.compile(r'\\subsection\*\{([^}]*)\}(.*?)\\end\{entrybox\}', re.S)
n_empty, ex = 0, []
for f in sorted(glob.glob('accounts/*.tex')):
    for m in ENT.finditer(io.open(f, encoding='utf-8', errors='replace').read()):
        body = [l for l in m.group(2).split('\n') if l.strip()]
        body = [l for l in body if 'href' not in l and 'begin{entrybox}' not in l]
        if len(body) <= 1:
            n_empty += 1
            if len(ex) < 5:
                ex.append('%s 第%s条 -> %s' % (f.split('\\')[-1], m.group(1), body[:1]))
print('   内容≤1 行的条目 =', n_empty)
for x in ex:
    print('     ', x)

print('\n== 3) 居中比例：正文里居中块 vs 左对齐行 ==')
cen = left = 0
for f in sorted(glob.glob('accounts/*.tex')):
    t = io.open(f, encoding='utf-8', errors='replace').read()
    cen += t.count('\\begin{center}')
    left += len(re.findall(r'^\\noindent', t, re.M))
print('   \\begin{center} = %d   \\noindent 开头行 = %d   比例 = %.2f'
      % (cen, left, cen / max(1, left)))
centered_short = 0
for f in sorted(glob.glob('accounts/*.tex')):
    t = io.open(f, encoding='utf-8', errors='replace').read()
    for m in re.finditer(r'\\begin\{center\}.*?\$\\displaystyle\s*(.{0,60}?)\$.*?\\end\{center\}',
                         t, re.S):
        if len(m.group(1)) < 40:
            centered_short += 1
print('   其中"短公式仍单独居中"的块 ≈', centered_short)
