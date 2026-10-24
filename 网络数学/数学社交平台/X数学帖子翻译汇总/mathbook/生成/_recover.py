# -*- coding: utf-8 -*-
r"""_recover.py —— 找回被略去的公式块（补括号 + 编译验证）。

背景：_skipped.tsv 里 32 块是早期 qa_check 判定"排不出来"而整块略去的。其中一部分
只是当时黑名单过严 / 规则尚未完善；另一部分是 OCR 丢/多了花括号。

策略（每块按需选一种，避免无谓编译）：
  A. 直接编译"实际渲染结果"-> 通过就把它从黑名单里摘掉（不改内容）；
  B. 报 "extra }"        -> 逐个删掉某一个 `}` 再试；
  C. 括号盈亏 >0（缺 `}`）-> 在候选位置补 `}` 再试；
修好的写 `_fix_blocks.json`（hash -> 修正后的原始 body），display_lines 会优先采用。

用法：python _recover.py [--budget 分钟]
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
os.chdir(D)
import make_content as M                                              # noqa: E402

BUDGET = float(sys.argv[sys.argv.index('--budget') + 1]) * 60 if '--budget' in sys.argv else 600
T0 = time.time()

PRE = (r"""\documentclass{article}
\usepackage[margin=2cm]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{newtxtext,newtxmath}
\usepackage{adjustbox}
\newcommand{\mbsym}[1]{\text{#1}}
\begin{document}
""", "\n" + r"\end{document}")


def split_records(txt):
    recs, cur = [], None
    for l in txt.split('\n'):
        if re.match(r"^[A-Za-z_0-9]+\t\S", l):
            if cur:
                recs.append(cur)
            p = l.split('\t', 2)
            cur = [p[0], p[1], p[2] if len(p) > 2 else ""]
        elif cur is not None:
            cur[2] += "\n" + l
    if cur:
        recs.append(cur)
    return recs


def compile_it(rendered):
    io.open('_probe.tex', 'w', encoding='utf-8').write(
        PRE[0] + "\n".join(rendered) + PRE[1])
    subprocess.run(['xelatex', '-interaction=nonstopmode', '-file-line-error',
                    '_probe.tex'], stdout=subprocess.DEVNULL,
                   stderr=subprocess.STDOUT)
    log = io.open('_probe.log', encoding='utf-8', errors='replace').read()
    errs = [l.strip() for l in log.split('\n')
            if re.match(r"^(?:!|_probe\.tex:\d+:)", l)]
    return (not errs), (errs[0][:90] if errs else '')


def render(body):
    return M.display_lines([x for x in body.strip().split('\n')])


def depth_of(s):
    d, i = 0, 0
    while i < len(s):
        if s[i] == '\\':
            i += 2
            continue
        if s[i] == '{':
            d += 1
        elif s[i] == '}':
            d -= 1
        i += 1
    return d


def open_sites(s):
    pos, d, i = [], 0, 0
    while i < len(s):
        if s[i] == '\\':
            i += 2
            continue
        if s[i] == '{':
            if d >= 1:
                pos.append(i)
            d += 1
        elif s[i] == '}':
            d -= 1
        i += 1
    return pos


M.BAD_BLOCKS, M.BAD2_BLOCKS, M.BAD3_BLOCKS = set(), set(), set()
recs = split_records(io.open('_skipped.tsv', encoding='utf-8').read())
fixes = json.load(io.open('_fix_blocks.json', encoding='utf-8')) \
    if os.path.exists('_fix_blocks.json') else {}
unblacklist = []
STAT = {'ok-as-is': 0, 'fixed': 0, 'fail': 0, 'timeout': 0}

for idx, (acct, name, body) in enumerate(recs, 1):
    raw = body.strip()
    key = hashlib.md5(raw.encode('utf-8')).hexdigest()[:12]
    if key in fixes:
        STAT['fixed'] += 1
        continue
    r = render(raw)
    if r:
        ok, info = compile_it(r)
    else:
        ok, info = False, 'REPAIR-FAIL'
    if ok:
        unblacklist.append(key)
        STAT['ok-as-is'] += 1
        print('%2d %-12s %-18s 无需修改即可排 -> 摘黑名单' % (idx, acct, name))
        continue
    if time.time() - T0 > BUDGET:
        STAT['timeout'] += 1
        print('%2d %-12s %-18s 跳过（超时预算）' % (idx, acct, name))
        continue
    # 选候选族
    cands = []
    if 'extra }' in info:
        cands = [raw[:m.start()] + raw[m.start() + 1:]
                 for m in list(re.finditer(r"(?<!\\)\}", raw))[:60]]
    d = depth_of(raw)
    if d > 0:
        sites = open_sites(raw)
        for p in sites[:40]:
            for k in range(1, min(d, 3) + 1):
                cands.append(raw[:p] + '}' * k + raw[p:])
        cands.append(raw + '}' * d)
    found = None
    for v in cands:
        rr = render(v)
        if not rr:
            continue
        ok2, _ = compile_it(rr)
        if ok2:
            found = v
            break
    if found:
        fixes[key] = found
        json.dump(fixes, io.open('_fix_blocks.json', 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=0)
        STAT['fixed'] += 1
        print('%2d %-12s %-18s 搜索修复成功（候选 %d）' % (idx, acct, name, len(cands)))
    else:
        STAT['fail'] += 1
        print('%2d %-12s %-18s 仍失败（%s）' % (idx, acct, name, info[:60]))

# 把"无需修改即可排"的块从黑名单摘掉（否则 display_lines 仍会略去它们）
if unblacklist:
    for fn in ('_bad_blocks.txt', '_bad2_blocks.txt', '_bad3_blocks.txt'):
        p = os.path.join(D, fn)
        if not os.path.exists(p):
            continue
        lines = [l.rstrip('\n') for l in io.open(p, encoding='utf-8')]
        before = len(lines)
        lines = [l for l in lines if not (l and any(
            l == k or l == 'D' + k[:11] or l == 'DD' + k[:10] for k in unblacklist))]
        if len(lines) != before:
            io.open(p, 'w', encoding='utf-8', newline='\n').write(
                "\n".join(lines) + ("\n" if lines else ""))
            print('%s: %d -> %d' % (fn, before, len(lines)))
print('统计:', STAT, ' 用时 %.0fs' % (time.time() - T0))
