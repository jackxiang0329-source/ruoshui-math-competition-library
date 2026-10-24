# -*- coding: utf-8 -*-
"""中文阅读习惯与公式常见问题扫描：
1. 半角标点残留（中文句子中夹杂半角逗号/句号/分号，但排除 $...$ 数学内）
2. 常见直译/语序问题
3. 明显公式笔误模式
"""
import io, re, sys

lines = io.open(sys.argv[1], encoding='utf-8').read().split('\n')

print('==== 1. 中文句内半角标点残留（数学段外）====')
hits = []
for i, l in enumerate(lines, 1):
    if l.strip().startswith('%'):
        continue
    # 去掉 $...$ 数学段，检测残余半角标点
    cleaned = re.sub(r'\$[^$]*\$', 'XX', l)
    # 去掉 \text{...} 保留中文（数学内 text 算正文）
    for m in re.finditer(r'[\u4e00-\u9fff][^，。；：、\u3000]*[a-zA-Z]+,?[^，。]*', cleaned):
        pass
    # 简单模式：中文后紧跟半角逗号/句号/分号
    for m in re.finditer(r'[\u4e00-\u9fff][,;.:!?]', cleaned):
        hits.append((i, m.group(), l.strip()[:90]))
for i, g, t in hits[:50]:
    print(f'L{i}: {g!r} | {t}')
if not hits:
    print('无')

print()
print('==== 2. 常见直译/语序问题 ====')
pats = ['在处处', '之一者', '被...所', '关于...而言', '的的 ', '了了 ', '是是的', '进行求解', '进行证明']
for i, l in enumerate(lines, 1):
    for p in pats:
        if p in l:
            print(f'L{i} [{p}]: {l.strip()[:100]}')

print()
print('==== 3. 明显公式笔误模式 ====')
# 分数里 \frac12 带多余参数、重复括号等
pat3 = [r'\\frac\{[^}]*\}\{([^}]*)\}\{', r'\\frac12[a-zA-Z]\{', r'\\left\(\([^)]*\)\)']
for i, l in enumerate(lines, 1):
    for p in pat3:
        for m in re.finditer(p, l):
            print(f'L{i} {p!r}: {l.strip()[:100]}')
print('完成')
