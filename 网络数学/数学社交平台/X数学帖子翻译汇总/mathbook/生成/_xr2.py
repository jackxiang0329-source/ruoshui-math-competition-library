# -*- coding: utf-8 -*-
"""_xr2.py —— 汇总第二轮质检：统一整改规范全文、各类别条数、数学/OCR 全表。"""
import collections
import io
import sys
sys.stdout.reconfigure(encoding='utf-8')


def load(fn):
    rows = [l.rstrip('\n').split('\t') for l in io.open(fn, encoding='utf-8')]
    return rows[0], rows[1:]


print('===== 统一整改规范（全文）=====')
h, rs = load('_x2_统一整改规范.tsv')
for r in rs:
    print('  【%s】目标：%s' % (r[0] if r else '', r[1] if len(r) > 1 else ''))
    if len(r) > 2:
        print('      规范：%s' % r[2][:180])
    if len(r) > 3:
        print('      执行：%s' % r[3][:180])

print('\n===== 逐页修改清单：按类别 / 级别 =====')
h, rs = load('_x2_逐页修改清单.tsv')
print('  表头:', h)
cat = collections.Counter(r[4] for r in rs if len(r) > 4)
sev = collections.Counter(r[3] for r in rs if len(r) > 3)
src = collections.Counter(r[7] for r in rs if len(r) > 7)
print('  类别:', dict(cat))
print('  级别:', dict(sev))
print('  来源:', dict(src))

print('\n===== 数学与OCR（全 40 条）=====')
h, rs = load('_x2_数学与OCR.tsv')
print('  表头:', h)
for r in rs:
    if len(r) < 5:
        continue
    print('  p%-5s %-3s %-10s %s' % (r[0], r[2], r[3], r[4][:130]))

print('\n===== 版式专项：问题类别分布 =====')
h, rs = load('_x2_版式专项.tsv')
print('  表头:', h)
print(' ', dict(collections.Counter(r[2] for r in rs if len(r) > 2)))

print('\n===== 积分专项：状态分布 + 标准全文 =====')
h, rs = load('_x2_积分专项.tsv')
print('  表头:', h)
print(' ', dict(collections.Counter(r[4] for r in rs if len(r) > 4)))
if rs and len(rs[0]) > 5:
    print('  统一标准：', rs[0][5][:400])
