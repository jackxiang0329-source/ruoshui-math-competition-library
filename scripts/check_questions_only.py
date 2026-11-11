#!/usr/bin/env python3
"""Source-only book validator: check IDs, batch coverage, PDF references, and no solutions."""
from collections import Counter
from pathlib import Path
import csv, re, sys

ROOT=Path(__file__).resolve().parents[1]
errors=[]
def read(path):
    with (ROOT/path).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
sources={s['source_id']:int(s['pdf_pages']) for s in read('data/sources.csv')}
rows=read('data/question-only-index.csv')
batches=read('data/question-only-batches.csv')
expected=sorted(r['id'] for r in rows)
tex_dir=ROOT/'tex/questions'
paths=sorted(tex_dir.glob('*.tex'))
main=(ROOT/'main-questions.tex').read_text(encoding='utf-8')
found=[]
for path in paths:
    s=path.read_text(encoding='utf-8')
    ids=re.findall(r'\\begin\{rsproblem\}\{(\d{4}-(?:\d{2}|[AB]\d{2}|A1-\d{2}))\}',s)
    if re.search(r'\\begin\{rssolution\}|\\rsanswer|\\begin\{solution\}',s):
        errors.append(f'{path}: contains forbidden solution/answer macro')
    if re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',s):
        errors.append(f'{path}: control character in TeX source')
    if s.count(r'\begin{rsproblem}')!=s.count(r'\end{rsproblem}'):
        errors.append(f'{path}: unbalanced question environments')
    if not all(id.startswith(path.stem) for id in ids):
        errors.append(f'{path}: question ID does not match filename year')
    if (r'\input{tex/questions/'+path.stem+'}') not in main:
        errors.append(f'{path}: not included in main-questions.tex')
    found+=ids
if sorted(found)!=expected:
    errors.append(f'TeX and manifest question IDs differ: TeX={len(found)}, CSV={len(expected)}')
if len(expected)!=len(set(expected)):
    errors.append('Duplicate IDs in CSV')
for r in rows:
    id=r.get('id','')
    if r.get('year')!=id[:4]:errors.append(f'{id}: year mismatch')
    if r.get('source_id') not in sources:errors.append(f'{id}: source not in sources.csv')
    else:
        src_pages=sources[r['source_id']]
        if src_pages == 0:
            if r['pdf_page'] not in ('web', ''):
                errors.append(f'{id}: web-only source must use pdf_page=web')
        else:
            try:
                p=int(r['pdf_page'].split('-')[0])
                if not 1<=p<=src_pages:errors.append(f'{id}: page outside PDF')
            except ValueError:
                errors.append(f'{id}: invalid PDF page')
    if not r.get('batch','').isdigit() or int(r['batch']) < 1:
        errors.append(f'{id}: invalid batch number')
    if not r.get('qa_status'):errors.append(f'{id}: empty QA status')
    if None in r or any(r.get(k) is None for k in ('id','year','source_id','pdf_page','qa_status','batch')):
        errors.append(f'{id}: malformed CSV row')
if [b['batch'] for b in batches] != [str(i) for i in range(1,12)]:
    errors.append('Ten historical batches plus extension batch 11 are incomplete or unsorted')
if errors:
    print('\n'.join(errors),file=sys.stderr)
    sys.exit(1)
print(f'PASS: {len(found)} questions-only items in {len(paths)} year files, zero solutions.')
print('By year:',dict(sorted(Counter(id[:4] for id in found).items())))
print('By origin:',dict(Counter(r['origin'] for r in rows)))
print('By batch:',dict(sorted(Counter(r['batch'] for r in rows).items())))
