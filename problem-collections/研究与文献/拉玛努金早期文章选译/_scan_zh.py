# -*- coding: utf-8 -*-
import io, sys, re
lines = io.open(sys.argv[1], encoding='utf-8').read().split('\n')
pats = ['的的', '了了', '是是', '在在', '于于', '，,', '。.', '所所',
        '进行一个', '加以进行', '其一在于', '可以被', '被我们所', '将将',
        '非常非常', '一个非常', '一个关于', '之间的之间']
for i, l in enumerate(lines, 1):
    for p in pats:
        if p in l:
            print(f'L{i} [{p}]: {l.strip()[:100]}')
print('DONE')
