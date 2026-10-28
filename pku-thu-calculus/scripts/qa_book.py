#!/usr/bin/env python3
"""Single-source Chinese LaTeX collection checks; optional compiled PDF validation."""
from pathlib import Path
import re,json,argparse,subprocess
root=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser()
ap.add_argument('--source-only', action='store_true')
args=ap.parse_args()
tex=(root/'book'/'main.tex').read_text(encoding='utf-8')
assert r'\\input{cover.tex}' not in tex, 'cover must be embedded in main.tex'
assert tex.count(r'\begin{document}')==1 and tex.count(r'\end{document}')==1
body=tex.split(r'\begin{document}',1)[1].split(r'\end{document}',1)[0]
n_p=len(re.findall(r'\problem\{HW\d+-\d+\}',body))
n_box=len(re.findall(r'\begin\{taskbox\}\{',body))
n_answer=len(re.findall(r'\solution\b|\ans\b',body))
items=json.loads((root/'meta'/'items.json').read_text(encoding='utf-8'))
n=len(items)
assert n>=185, ('regression in item count',n)
assert n_p+n_box==n_answer==n, (n_p,n_box,n_answer,n)
assert len(set(x['record_id'] for x in items))==n
assert len({x['source_id'] for x in items if x['source_id'].startswith('PKU-2017-HW')})>=20
assert all(x.get('chapter') and x.get('source_status') and x.get('source_id') for x in items)
chapters=re.findall(r'\chapter\{([^}]+)\}',body)
assert len(chapters)==13 and len(set(chapters))==13,chapters
for name in ['HW02','HW11']:
    assert name in json.dumps(items)
if not args.source_only:
    pdf=root/'output'/'main.pdf'
    assert pdf.exists() and pdf.stat().st_size>100000, 'PDF missing or suspiciously small'
    info=subprocess.check_output(['pdfinfo',str(pdf)],text=True)
    pages=int(re.search(r'Pages:\s*(\d+)',info).group(1))
    assert pages>=20, ('PDF unexpectedly short',pages)
    extracted=subprocess.check_output(['pdftotext',str(pdf),'-'],text=True)
    assert extracted.count('解答')>=n, ('missing displayed solutions',extracted.count('解答'),n)
    assert f'第 {n} 题' in extracted, 'last exercise not visible'
print(f'PASS: {n} entries, {n_answer} solutions, {len(chapters)} topic chapters'+(' (source only)' if args.source_only else ' (PDF checked)'))
