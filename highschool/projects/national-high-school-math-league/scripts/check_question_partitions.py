#!/usr/bin/env python3
"""Guard six documented eras and watermark in question-only source."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
main=(root/'main-questions.tex').read_text(encoding='utf-8')
sty=(root/'league-tex/style.tex').read_text(encoding='utf-8')
pref=(root/'league-tex/frontmatter/questions-preface.tex').read_text(encoding='utf-8')
parts=[
('1981','创办与早期探索','1981—1993'),
('1994','竞赛大纲确立与规范化','1994—2005'),
('2006','大纲修订与赛制过渡','2006—2009'),
('2010','新赛制的稳定实施','2010—2016'),
('2017-A','A、B 卷并行时期','2017—2020'),
('2021-A1','赛事名称调整与多卷别时期','2021—2026'),
]
assert main.count(r'\part{')==6
for stem,title,dates in parts:
    part=f'\\part{{{title}（{dates}）}}'
    chapter=f'\\input{{league-tex/questions/{stem}}}'
    assert main.index(part)<main.index(chapter)
    assert main.count(part)==1
    assert re.sub(r'\s+', '', title) in re.sub(r'\s+', '', pref) and dates in pref
assert '公众号：三千弱水杂谈' in sty
assert r'\AddToHook{shipout/foreground}' in sty
assert '编者' in pref and '官方' in pref
print('PASS: Six chronological parts, explicit preface and watermark.')
