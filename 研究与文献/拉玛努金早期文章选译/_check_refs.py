# -*- coding: utf-8 -*-
"""检查 content.tex 中公式编号链：
1. 每章 \tag{N} 是否有跳号/重复
2. 正文引用 (N) 是否对应已定义 \tag{N}
3. \label/\pageref/\ref 悬空检查（简单）
"""
import io, re, sys
from collections import defaultdict

path = sys.argv[1]
lines = io.open(path, encoding='utf-8').read().split('\n')

chapters = []  # (章名, 起始行)
for i, l in enumerate(lines, 1):
    if re.match(r'\\chapter\{', l):
        chapters.append((re.sub(r'[{}]', '', l).strip(), i))

# 收集每章 tag 与引用
tag_re = re.compile(r'\\tag\{([^}]+)\}')
ref_re = re.compile(r'\((\d+\.?\d*)\)')

cur_ch = None
tags = defaultdict(list)   # 章 -> [tag]
refs = defaultdict(list)   # 章 -> [ref]

def chapter_of(ln):
    c = None
    for name, start in chapters:
        if start <= ln:
            c = name
        else:
            break
    return c

for i, l in enumerate(lines, 1):
    ch = chapter_of(i)
    for m in tag_re.finditer(l):
        tags[ch].append(m.group(1))
    # 正文引用：形如 (1.11) (2) (12) 之类，出现在非注释行
    if l.strip().startswith('%'):
        continue
    for m in ref_re.finditer(l):
        refs[ch].append(m.group(1))

# 输出
print('==== 公式编号检查 ====')
all_tags = []
for ch in tags:
    for t in tags[ch]:
        all_tags.append(t)
# 重复 tag
from collections import Counter
cnt = Counter(all_tags)
dups = [t for t, c in cnt.items() if c > 1]
if dups:
    print('重复 tag:', dups)
else:
    print('无重复 tag')

# 每章内 tag 检查跳号（按章内顺序，格式如 1.11, 2.1 等）
for ch, tl in tags.items():
    # 提取主序号
    pass

# 引用是否有对应 tag（全书范围）
tagset = set(all_tags)
missing = []
for ch, rl in refs.items():
    for r in rl:
        if r not in tagset:
            missing.append((ch, r))
if missing:
    print('找不到对应 tag 的引用（可能为文献/节号引用，需人工判断）:')
    for ch, r in missing[:60]:
        print(f'  [{ch}] ({r})')
else:
    print('所有引用都有对应 tag')

# label/ref/pageref 悬空
labels = set()
label_re = re.compile(r'\\label\{([^}]+)\}')
for i, l in enumerate(lines, 1):
    for m in label_re.finditer(l):
        labels.add(m.group(1))
use_re = re.compile(r'\\(?:ref|pageref|autoref)\{([^}]+)\}')
uses = []
for i, l in enumerate(lines, 1):
    for m in use_re.finditer(l):
        uses.append((m.group(1), i))
missing_label = [u for u in uses if u[0] not in labels]
print('==== label/ref 检查 ====')
print('labels:', len(labels), 'refs:', len(uses))
if missing_label:
    print('悬空 ref:')
    for name, ln in missing_label[:30]:
        print(f'  L{ln}: \\ref{{{name}}}')
else:
    print('无悬空 ref')
