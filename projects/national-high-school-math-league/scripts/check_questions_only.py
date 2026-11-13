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
tex_dir=ROOT/'league-tex/questions'
paths=sorted(tex_dir.glob('*.tex'))
main=(ROOT/'main-questions.tex').read_text(encoding='utf-8')
found=[]
for path in paths:
    s=path.read_text(encoding='utf-8')
    ids=re.findall(r'\\begin\{rsproblem\}\{(\d{4}-(?:(?:A1|A2|B1|A|B)-?)?\d{2})\}',s)
    if re.search(r'\\begin\{rssolution\}|\\rsanswer|\\begin\{solution\}',s):
        errors.append(f'{path}: contains forbidden solution/answer macro')
    if re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',s):
        errors.append(f'{path}: control character in TeX source')
    if s.count(r'\begin{rsproblem}')!=s.count(r'\end{rsproblem}'):
        errors.append(f'{path}: unbalanced question environments')
    # Count every opening environment, including malformed IDs that the strict regex misses.
    all_openings=re.findall(r'\\begin\{rsproblem\}(?:\{([^{}]*)\})?',s)
    if len(all_openings)!=len(ids):
        errors.append(f'{path}: malformed or unrecognized rsproblem ID (openings={len(all_openings)}, recognized={len(ids)})')
    if len(ids)!=len(set(ids)):
        errors.append(f'{path}: duplicate rsproblem IDs')
    for match in re.finditer(r'\\begin\{rsproblem\}\{[^{}]*\}(.*?)\\end\{rsproblem\}',s,re.S):
        if not match.group(1).strip():
            errors.append(f'{path}: empty rsproblem environment')
    if not all(id.startswith(path.stem) for id in ids):
        errors.append(f'{path}: question ID does not match filename year')
    if (r'\input{league-tex/questions/'+path.stem+'}') not in main:
        errors.append(f'{path}: not included in main-questions.tex')
    found+=ids
if len(found)!=len(set(found)):
    errors.append('Duplicate rsproblem IDs across TeX files')
# Every referenced question file must exist, even when absent from the glob above.
for stem in re.findall(r'\\input\{league-tex/questions/([^{}]+)\}',main):
    if not (tex_dir/(stem+'.tex')).is_file():
        errors.append(f'main-questions.tex: missing input league-tex/questions/{stem}.tex')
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
# Keep the 2022--2026 source-slot ledger synchronized with the actual TeX index.
slots=read('data/external-question-slots-2022-2026.csv')
slot_ids=[r.get('id','') for r in slots]
slot_set=set(slot_ids)
if len(slot_ids)!=len(slot_set):
    errors.append('Duplicate IDs in external source slots')
if len(slots)!=180:
    errors.append(f'Expected 180 registered source slots; found {len(slots)} (B1 count is still unknown)')
recent={id for id in expected if 2022<=int(id[:4])<=2026}
if not recent.issubset(slot_set):
    errors.append(f'Recent TeX/index IDs missing from slots: {sorted(recent-slot_set)}')
for slot in slots:
    id=slot.get('id','')
    recorded=slot.get('transcription_status','')=='math_restatement_added'
    actual=id in recent
    if recorded!=actual:
        errors.append(f'{id}: slot transcription status disagrees with TeX/index')
    if slot.get('year')!=id[:4]:
        errors.append(f'{id}: slot year mismatch')
    if not slot.get('source_url','').startswith('https://'):
        errors.append(f'{id}: missing HTTPS source URL')
    if actual:
        index_qa=next(r['qa_status'] for r in rows if r['id']==id)
        if slot.get('qa_status')!=index_qa:
            errors.append(f'{id}: slot QA status disagrees with index')
if errors:
    print('\n'.join(errors),file=sys.stderr)
    sys.exit(1)
print(f'PASS: {len(found)} questions-only items in {len(paths)} year files, zero solutions.')
print('By year:',dict(sorted(Counter(id[:4] for id in found).items())))
print('By origin:',dict(Counter(r['origin'] for r in rows)))
print('By batch:',dict(sorted(Counter(r['batch'] for r in rows).items())))
