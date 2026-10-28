#!/usr/bin/env python3
"""Fail-closed structural checks: exercise/answer counts, source membership, PDF glyphs."""
from pathlib import Path
import subprocess,re,json,sys
root=Path(__file__).resolve().parents[1]
src=(root/'book/main.tex').read_text(encoding='utf8').split(r'\input{cover.tex}',1)[1]
num_problem=len(re.findall(r'\\problem\{HW\d+-\d+\}',src))
num_boxes=len(re.findall(r'\\begin\{taskbox\}\{',src))
num_solutions=len(re.findall(r'\\solution\b',src))+len(re.findall(r'\\ans\b',src))
items=json.loads((root/'meta/items.json').read_text(encoding='utf8'))
assert len(items)>=146, ('metadata items',len(items))
assert (num_problem,num_boxes,num_solutions)==(80,len(items)-80,len(items)),(num_problem,num_boxes,num_solutions,len(items))
assert len(set(x['record_id'] for x in items))==len(items),'duplicate stable record ids'
assert all(x['chapter'] and x['source_id'] and x['source_status'] for x in items)
assert len({x['source_id'] for x in items if x['source_id'].startswith('PKU-2017-HW')})>=20
assert all(x.get('source_url','').startswith('https://') for x in items if x['source_id'].startswith(('PKU-2017-HW03','PKU-2017-HW04','PKU-2017-HW06','PKU-2017-HW07','THU-2025-ONLINE')))
assert src.count('\\chapter{')>=10
pdf=root/'output/main.pdf'
assert pdf.is_file() and pdf.stat().st_size>100000,'missing compiled pdf'
info=subprocess.check_output(['pdfinfo',str(pdf)],text=True)
m=re.search(r'Pages:\s*(\d+)',info)
assert m and int(m.group(1))>20,'suspiciously short pdf'
text=subprocess.check_output(['pdftotext',str(pdf),'-'],text=True)
assert '高等数学与微积分' in text
assert text.count('解答')>=len(items)
assert f'第 {len(items)} 题' in text
print(f'PASS {len(items)} questions + {num_solutions} solutions; 80 PKU 2021; {num_boxes} later; PDF {m.group(1)} pages')