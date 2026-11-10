#!/usr/bin/env python3
"""Verify TeX problem IDs match the declared CSV manifest."""
from pathlib import Path
import csv
import re
import sys

root = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((root / 'data/problems.csv').open(encoding='utf-8-sig', newline='')))
sources = {r['source_id'] for r in csv.DictReader((root / 'data/sources.csv').open(encoding='utf-8-sig', newline=''))}
listed = [r['id'] for r in rows]
tex_files = sorted((root / 'tex/years').glob('*.tex'))
tex_ids = []
for f in tex_files:
    content = f.read_text(encoding='utf-8')
    found = re.findall(r'\\begin\{rsproblem\}\{(\d{4}-\d{2})\}', content)
    answered = re.findall(r'\\begin\{rssolution\}\{(\d{4}-\d{2})\}', content)
    assert found == answered, f'{f}: solutions do not match problems: {found} != {answered}'
    for pid in found:
        assert pid.startswith(f.stem), f'{f}: year mismatch: {pid}'
    tex_ids.extend(found)

errors = []
if len(listed) != len(set(listed)):
    errors.append('Duplicate CSV ID')
if sorted(listed) != sorted(tex_ids):
    errors.append(f'CSV / TeX IDs differ:\nCSV={listed}\nTeX={tex_ids}')
for r in rows:
    if r['source_id'] not in sources:
        errors.append('Unknown source: ' + r['id'])
    if int(r['pdf_problem_page']) < 1 or int(r['pdf_solution_page']) < 1:
        errors.append('Invalid PDF page: ' + r['id'])
    if r['qa_status'] not in {'verified', 'source_ambiguity', 'needs_review'}:
        errors.append('Invalid QA status: ' + r['id'])
    if r['qa_status'] == 'verified' and not r['answer']:
        errors.append('Verified row missing answer: ' + r['id'])
if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print(f'OK: {len(rows)} source-referenced questions; {len(tex_files)} year files; IDs and solution pairs verified.')
