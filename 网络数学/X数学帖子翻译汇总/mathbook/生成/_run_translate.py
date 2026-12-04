# -*- coding: utf-8 -*-
r"""_run_translate.py —— 批量翻译 _todo.tsv 里的待译片段，结果并入 _tr_cache.json。

用法：python _run_translate.py [起始序号] [条数]
"""
import io
import os
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import llm_translate as T                                          # noqa: E402

start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
count = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9

rows = []
for l in io.open(os.path.join(D, '_todo.tsv'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t', 1)
    if len(p) == 2:
        rows.append(p[1])
rows = rows[start:start + count]
print('本轮 %d 条（总待译 %d）' % (len(rows), len(rows)))
t0 = time.time()
out = T.translate_lines(rows, workers=8, batch=20)
t1 = time.time()
print('用时 %.1fs' % (t1 - t0))
print(T.stats())
print('--- 抽查 ---')
n = 0
for a, b in zip(rows, out):
    if a != b and n < 12:
        print('IN :', a[:110])
        print('OUT:', b[:110])
        n += 1
