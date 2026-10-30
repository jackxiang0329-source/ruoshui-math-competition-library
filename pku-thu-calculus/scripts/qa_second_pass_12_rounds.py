#!/usr/bin/env python3
"""Structural guard for second-pass calculus QA. NOT a mathematical proof verifier.

Run from repository root:
  python3 pku-thu-calculus/scripts/qa_second_pass_12_rounds.py
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / 'book'
DATA = ROOT / 'meta' / 'qa_second_pass_12_rounds_2026-10-30.json'


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def main() -> None:
    d = json.loads(DATA.read_text(encoding='utf-8'))
    assert d['scope'] == {'topic_slots': 1500, 'exam_slots': 1531, 'total': 3031}
    assert len(d['rounds']) == 12
    topic_ids, exam_ids = [], []
    for i, r in enumerate(d['rounds'], 1):
        assert r['round'] == i
        a, b = r['topics']
        c, e = r['exams']
        assert b - a + 1 == 125
        assert e - c + 1 == (128 if i <= 7 else 127)
        assert r['planned_count'] == (b-a+1)+(e-c+1)
        topic_ids.extend(range(a, b+1))
        exam_ids.extend(range(c, e+1))
    assert topic_ids == list(range(1,1501))
    assert exam_ids == list(range(1,1532))
    assert sum(r['planned_count'] for r in d['rounds']) == 3031

    topic_src = ''.join((BOOK / f).read_text(encoding='utf8')
                        for f in ('01-topics-foundations.tex','02-topics-advanced.tex'))
    exam_src = ''.join((BOOK / f).read_text(encoding='utf8')
                       for f in ('03-exams-historical.tex','04-exams-current.tex'))
    assert len(re.findall(r'\\problem\{|\\begin\{taskbox\}\{', topic_src)) == 1500
    assert exam_src.count(r'\begin{paperbox}') == exam_src.count(r'\ans') == 1531

    entries = d['entries']
    assert len({r['slot'] for r in entries}) == len(entries)
    seen_topics, seen_exams = [], []
    offset = 0
    total_reviewed = 0
    for rnd in d['rounds']:
        count = rnd.get('reviewed_math_slots', 0)
        assert 0 <= count <= rnd['planned_count']
        block = entries[offset:offset + count]
        start_t, end_t = rnd['topics']
        start_e, end_e = rnd['exams']
        ts = [v['slot'] for v in block if v['slot'].startswith('T')]
        es = [v['slot'] for v in block if v['slot'].startswith('E')]
        assert [v['slot'] for v in block] == ts + es
        assert ts == [f'T{i:04d}' for i in range(start_t, start_t + len(ts))]
        assert es == [f'E{i:04d}' for i in range(start_e, start_e + len(es))]
        assert len(ts) <= end_t-start_t+1 and len(es) <= end_e-start_e+1
        assert count == len(ts) + len(es)
        # Round N+1 may begin only after all planned slots in round N are registered.
        if rnd['round'] > 1 and count:
            assert all(x.get('reviewed_math_slots',0)==x['planned_count']
                       for x in d['rounds'][:rnd['round']-1])
        seen_topics.extend(ts)
        seen_exams.extend(es)
        offset += count
        total_reviewed += count
    assert offset == total_reviewed == len(entries)
    assert len(set(seen_topics)) == len(seen_topics)
    assert len(set(seen_exams)) == len(seen_exams)
    assert d['progress']['reviewed_slots'] == len(entries)
    assert all(r['source_pdf_status'] != 'verified-official'
               for r in entries) if not d['progress']['official_pdf_pages_reopened'] else True
    assert all(r.get('independent_check') and len(r['independent_check']) >= 8
               for r in entries)
    for r in entries:
        prefix, k = r['slot'][0], int(r['slot'][1:])
        assert (prefix == 'T' and 1 <= k <= 1500) or (
            prefix == 'E' and 1 <= k <= 1531)
        assert r['math_status'] in {
            'pass', 'pass-editorial-correction', 'corrected-nonunique-option',
            'pending', 'source-defect', 'math-fail'
        }
    statuses = [r['math_status'] for r in entries]
    assert d['progress']['math_pass'] == statuses.count('pass')
    assert d['progress']['conditional_editorial'] == statuses.count('pass-editorial-correction')
    assert d['progress']['corrected_multiple_valid_choices'] == statuses.count('corrected-nonunique-option')
    assert d['progress'].get('source_defects',0) == statuses.count('source-defect')
    assert d['snapshots']['topics_01_blob_sha'] == git_blob_sha(
        (BOOK / '01-topics-foundations.tex').read_bytes())
    assert d['snapshots']['exam_03_after_E0003_patch_blob_sha'] == git_blob_sha(
        (BOOK / '03-exams-historical.tex').read_bytes())
    # E0003 multiple-correct-choice regression guard: the revised solution MUST mention D.
    block = (BOOK / '03-exams-historical.tex').read_text(encoding='utf-8')
    start = block.index(r'\hyperlink{QT1_3}{\textbf{选择 3}}')
    end = block.index(r'\hyperlink{QT1_4}{\textbf{选择 4}}', start)
    e3 = block[start:end]
    assert r'\boxed{\mathrm A,\mathrm C,\mathrm D}' in e3
    assert '倍增分段法' in e3 and '强迫常数列' in e3
    print('PASS: second-pass QA ledger covers '
          f'{len(entries)}/3031 mathematics rechecks, with 12 disjoint plans; '
          'source/PDF acceptance remains independent.')


if __name__ == '__main__':
    main()
