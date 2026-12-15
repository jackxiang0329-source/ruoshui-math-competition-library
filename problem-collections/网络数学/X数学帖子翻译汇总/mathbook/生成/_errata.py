# -*- coding: utf-8 -*-
r"""_errata.py —— 按用户 200 页勘误清单做的全量机械校验（全书 10 章，不抽样）。

覆盖类别：
 A 页眉页脚/水印是否真进了正文
 B 日期格式（空格、md 文件名残留）
 C 章标题缺空格
 D 未统一的特殊函数命令（arccot/arctanh/Res/PV/Li/sech）
 E 超几何/pochhammer 上下标（2F1、(c)m）
 F tan^{1} 少负号
 G 积分上下限相同
 H 空条目 / 无题面
 I 非数学内容关键词
 J 数值小数点丢失（= 大整数）
 K infty 被识别成 0/6（to 0.6 之类）
 L 黎曼和 (b-a)/2 应为 (b-a)/n
 M 重复条目（公式哈希）
"""
import collections
import glob
import hashlib
import io
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')
BS = chr(92)
FILES = sorted(glob.glob('accounts/*.tex'))
T = {}
for f in FILES:
    T[f] = io.open(f, encoding='utf-8', errors='replace').read()
ALL = "".join(T.values())
LINES = []
for f in FILES:
    for i, l in enumerate(T[f].split('\n')):
        LINES.append((f.split(BS)[-1], i + 1, l))

print('总文件 %d，总行数 %d\n' % (len(FILES), len(LINES)))


def cnt(pat, target=None, flags=0):
    return len(re.findall(pat, target if target is not None else ALL, flags))


print('=== A 页眉/页脚/水印 ===')
print('  tex 里"三千弱水杂谈" =', cnt('三千弱水杂谈'))
print('  tex 里"公众号"      =', cnt('公众号'))
mb = io.open('mathbook.tex', encoding='utf-8', errors='replace').read()
for k in ('三千弱水杂谈', 'fancyhead', 'fancyfoot', 'watermark', 'logo'):
    print('  mathbook.tex %-12s -> %d' % (k, mb.count(k)))

print('\n=== B 日期格式 ===')
print('  日期中夹空格 (2026- 02- 08) =', cnt(r'[0-9]{4}-[ ]+[0-9]'))
print('  md 文件名残留 (2026-02-08_001) =', cnt(r'[0-9]{4}-[0-9]{2}-[0-9]{2}_[0-9]{3}'))

print('\n=== C 章节标题格式 ===')
for m in re.finditer(r'\\chapter\{[^}]*\}', ALL):
    print('   ', m.group(0)[:70])

print('\n=== D 未统一的函数命令 ===')
for name in ('arccot', 'arctanh', 'arcsinh', 'arccosh', 'sech', 'csch',
             'Res', 'PV', 'Li', 'Li_', 'Ci', 'Si', 'Ei', 'erf', 'erfi', 'erfc',
             'li', 'sgn'):
    raw = cnt(BS + BS + name + r'(?![a-zA-Z])')
    op = cnt(BS + BS + r'operatorname\*?\{[ ]*' + name)
    if raw:
        print('  %-8s 裸命令 %3d 处，其中 operatorname %3d' % (name, raw, op))

print('\n=== E 超几何 / Pochhammer 上下标 ===')
print('  _{2}F_{1} 写法 =', cnt(BS + BS + '_\{2\}F_\{1\}'))
print('  {}_2F_1 写法   =', cnt(BS + BS + '\{\}_2F_1'))
print('  裸 2F_1 写法   =', cnt(r'(?<![{_])2F_1'))
print('  裸 2F1         =', cnt(r'(?<![{_])2F1(?![_0-9])'))
print('  Pochhammer (c)m =', cnt(r'\([a-zA-Z]\)[mn](?![a-zA-Z0-9_])'))

print('\n=== F tan^{1} 少负号 ===')
for m in re.finditer(r'[\\]?tan[ ]*\^[ ]*\{?[ ]*1[ ]*\}?(?![0-9])', ALL):
    print('   ', ALL[max(0, m.start() - 40):m.end() + 25].replace('\n', ' '))

print('\n=== G 积分上下限相同 ===')
same = 0
for m in re.finditer(BS + BS + r'(?:int|sum|prod|oint|iint)(?:[_]\{([^{}]*)\})?'
                     r'(?:[\\]\[\{]([^{}]*)[\}])?', ALL):
    a, b = (m.group(1) or '').strip(), (m.group(2) or '').strip()
    if a and b and a == b and a not in ('0', '1'):
        same += 1
print('  上下限完全相同 =', same)

print('\n=== H 空条目 / 无题面 ===')
ENT = re.compile(BS + BS + r'subsection\*\{([^}]*)\}(.*?)' + BS + BS + 'end\{entrybox\}',
                 re.S)
empty = []
for f in FILES:
    txt = T[f]
    for m in ENT.finditer(txt):
        body = m.group(2)
        body = re.sub(BS + BS + r'hfill\{.*', '', body, flags=re.S)
        body = re.sub(r'%[^\n]*', '', body)
        body = re.sub(BS + BS + r'(begin|end)\{[a-zA-Z*]+\}', ' ', body)
        core = re.sub(r'[s]', '', body)
        core = re.sub(r'[{}$' + BS + BS + r'a-zA-Z0-9_^ .+-]', '', core)
        if len(core.strip()) < 4:
            empty.append((f.split(BS)[-1], m.group(1), len(body.strip())))
print('  正文几乎为空(去公式后<4字)的条目 =', len(empty))
for x in empty[:8]:
    print('     ', x)

print('\n=== I 非数学内容关键词 ===')
KW = ['Myrient', '订阅', '广告', '关闭', '信息共享', '无聊', '回复', '推特',
      'Twitter', '点赞', '转发', '关注我', '个人主页']
for k in KW:
    n = cnt(k)
    if n:
        print('  %-8s %d' % (k, n))

print('\n=== J 数值小数点丢失（= 大整数） ===')
big = []
for name, ln, l in LINES:
    for m in re.finditer(r'=[ ]*([0-9]{7,})[^0-9]', l):
        big.append((name, ln, m.group(1), l.strip()[:90]))
print('  等号后 7 位以上连续数字 =', len(big))
for x in big[:6]:
    print('     ', x[0], x[1], '->', x[2], '|', x[3][:70])

print('\n=== K infty 被识别成 0/6 ===')
for pat, desc in ((BS + BS + r'to[ ]*0[ ]*[.]?[ ]*6', 'to 0.6'),
                  ('到[ ]*6[ ]*的', '到 6 的距离')):
    hits = [(n, i, l.strip()[:90]) for n, i, l in LINES if re.search(pat, l)]
    print('  %-12s %d' % (desc, len(hits)))
    for h in hits[:3]:
        print('     ', h)

print('\n=== L 黎曼和 (b-a)/2 ===')
n = cnt(BS + BS + r'frac[ ]*\{[ ]*b[ ]*-[ ]*a[ ]*\}[ ]*\{[ ]*2[ ]*\}')
print('  (b-a)/2 出现 =', n)
print('\n=== M 重复条目 ===')
seen = collections.defaultdict(list)
for f in FILES:
    for m in ENT.finditer(T[f]):
        body = re.sub(r'%[^\n]*', '', m.group(2))
        body = re.sub(BS + BS + r'hfill\{.*', '', body, flags=re.S)
        key = hashlib.md5(re.sub(r'[ ]+', '', body).encode()).hexdigest()
        seen[key].append((f.split(BS)[-1], m.group(1)))
dups = {k: v for k, v in seen.items() if len(v) > 1}
print('  完全重复的条目组 =', len(dups))
for k, v in list(dups.items())[:5]:
    print('     ', v[:4])
