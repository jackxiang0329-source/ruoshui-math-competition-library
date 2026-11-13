#!/usr/bin/env python3
"""Validate the CSV manifest and year TeX files without TeX dependencies."""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_FIELDS = [
    'id','year','paper','original_no','source_id',
    'pdf_problem_page','printed_problem_page','pdf_solution_page',
    'printed_solution_page','answer','qa_status','notes'
]
ALLOWED_STATUS = {'verified','source_ambiguity','needs_review'}
errors = []

def load_csv(filename):
    with (ROOT/filename).open(encoding='utf-8-sig',newline='') as f:
        dr=csv.DictReader(f)
        if dr.fieldnames != (EXPECTED_FIELDS if 'problems' in filename else [
            'source_id','source_title','file_name','pdf_pages','coverage_note','remarks'
        ]):
            errors.append(f'{filename}: invalid CSV header')
        return list(dr)

sources = load_csv('data/sources.csv')
source_pages = {}
for src in sources:
    try:
        source_pages[src['source_id']] = int(src['pdf_pages'])
    except (TypeError,ValueError):
        errors.append('Invalid source page count: '+repr(src))

rows = load_csv('data/problems.csv')
ids = []
for r in rows:
    pid = r.get('id') or '<missing>'
    ids.append(pid)
    if None in r or not all(r.get(k) is not None for k in EXPECTED_FIELDS):
        errors.append(f'{pid}: malformed row / unquoted comma')
        continue
    if not re.fullmatch(r'\d{4}-\d{2}', pid):
        errors.append(f'{pid}: invalid ID format')
    if r['year'] != pid[:4]:
        errors.append(f'{pid}: inconsistent year')
    if r['source_id'] not in source_pages:
        errors.append(f'{pid}: unknown source {r["source_id"]}')
        continue
    limit = source_pages[r['source_id']]
    for key in ('pdf_problem_page','pdf_solution_page'):
        try:
            v = int(r[key])
            if not 1 <= v <= limit:
                errors.append(f'{pid}: {key}={v} outside PDF 1..{limit}')
        except ValueError:
            errors.append(f'{pid}: invalid {key}')
    if r['qa_status'] not in ALLOWED_STATUS:
        errors.append(f'{pid}: invalid QA status')
    if not r['answer']:
        errors.append(f'{pid}: missing answer')

for pid, n in Counter(ids).items():
    if n != 1:
        errors.append(f'{pid}: duplicated {n} times in CSV')

tex_files = sorted((ROOT/'league-tex/years').glob('*.tex'))
if not tex_files:
    errors.append('No year TeX files found')
found = []
main = (ROOT/'main.tex').read_text(encoding='utf-8')
for path in tex_files:
    s=path.read_text(encoding='utf-8')
    if re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',s):
        errors.append(f'{path}: control characters in LaTeX')
    questions=re.findall(r'\\begin\{rsproblem\}\{(\d{4}-\d{2})\}',s)
    solutions=re.findall(r'\\begin\{rssolution\}\{(\d{4}-\d{2})\}',s)
    if questions != solutions:
        errors.append(f'{path}: problem/solution pairs or order mismatch')
    for env in ('rsproblem','rssolution'):
        if s.count(r'\begin{'+env+'}') != s.count(r'\end{'+env+'}'):
            errors.append(f'{path}: unbalanced {env} environments')
    if not all(pid.startswith(path.stem+'-') for pid in questions):
        errors.append(f'{path}: wrong-year ID')
    if (r'\input{league-tex/years/'+path.stem+'}') not in main:
        errors.append(f'{path}: omitted from main.tex')
    found.extend(questions)

if sorted(ids)!=sorted(found):
    errors.append(f'CSV/TeX mismatch; CSV={sorted(ids)}; TeX={sorted(found)}')
for pid,n in Counter(found).items():
    if n!=1:
        errors.append(f'Duplicate problem ID in TeX: {pid}')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
counts=Counter(r['qa_status'] for r in rows)
print(f'OK: {len(rows)} problems, {len(tex_files)} year files, {len(sources)} source PDFs')
print('QA statuses: '+', '.join(f'{k}={counts[k]}' for k in sorted(ALLOWED_STATUS)))
