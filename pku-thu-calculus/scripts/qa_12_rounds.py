#!/usr/bin/env python3
"""Validate 12 disjoint QA batches; this checks provenance ledger structure, not math correctness."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[0]
if (ROOT / 'meta').exists():
    PROJECT = ROOT
else:
    PROJECT = ROOT.parent


def count_topics():
    names = ('01-topics-foundations.tex', '02-topics-advanced.tex')
    return sum(len(re.findall(r'\\problem\{|\\begin\{taskbox\}\{',
                              (PROJECT / 'book' / n).read_text(encoding='utf8')))
               for n in names)


def count_exams():
    names = ('03-exams-historical.tex', '04-exams-current.tex')
    return sum(s.count(r'\begin{paperbox}') for n in names
               for s in [(PROJECT / 'book' / n).read_text(encoding='utf8')])


def main():
    d = json.loads((PROJECT / 'meta' / 'qa_12_rounds_2026-10-30.json').read_text(encoding='utf8'))
    assert count_topics() == d['scope']['topical_slots'] == 1500
    assert count_exams() == d['scope']['exam_slots'] == 1531
    assert d['scope']['total'] == 3031
    assert len(d['rounds']) == 12 and sum(x['count'] for x in d['rounds']) == 3031
    tt, ee = [], []
    for i, row in enumerate(d['rounds'], 1):
        assert row['round'] == i
        t = [int(x[1:]) for x in row['topic_slots'].split('-')]
        e = [int(x[1:]) for x in row['exam_slots'].split('-')]
        assert t[1] - t[0] + 1 == 125
        assert e[1] - e[0] + 1 == (128 if i <= 7 else 127)
        assert row['count'] == 125 + e[1] - e[0] + 1
        tt.extend(range(t[0], t[1]+1))
        ee.extend(range(e[0], e[1]+1))
    assert tt == list(range(1, 1501)), 'topic slots overlap or missing'
    assert ee == list(range(1, 1532)), 'exam slots overlap or missing'
    records = d['entries']
    first = records[:253]
    expected_first = [f'T{i:04d}' for i in range(1, 126)] + [f'E{i:04d}' for i in range(1, 129)]
    assert [r['slot'] for r in first] == expected_first
    passes = sum(r['qa'].startswith('math-pass') for r in first)
    errors = sum(r['qa'] == 'original-question-fail' for r in first)
    pending = len(first) - passes - errors
    assert (passes, errors, pending) == (d['round01']['independently_math_pass'],
                                        d['round01']['original_question_fail'],
                                        d['round01']['strict_pending'])
    extra = records[253:]
    round2_allowed = ([f'T{i:04d}' for i in range(126, 251)]
                      + [f'E{i:04d}' for i in range(129, 257)])
    extra_slots = [r['slot'] for r in extra]
    assert len(set(extra_slots)) == len(extra_slots), 'duplicate round 2 QA slot'
    assert set(extra_slots) <= set(round2_allowed), 'QA entry outside round 2'
    assert extra_slots == sorted(extra_slots, key=lambda s: (s[0] != 'T', int(s[1:])))
    if 'round02' in d:
        r2 = d['round02']
        assert r2['covered_qa_rows'] == len(extra)
        assert r2['independently_math_pass'] == sum(r['qa'].startswith('math-pass') for r in extra)
        assert r2['original_question_fail'] == sum(r['qa'] == 'original-question-fail' for r in extra)
        assert r2['strict_pending'] == d['rounds'][1]['count'] - len(extra)
        assert all(r.get('source_semantic') for r in extra)
        assert all(r.get('independent_math_check') for r in extra if r['qa'].startswith('math-pass'))
    else:
        assert not extra, 'round 2 entries without round02 summary'
    assert len({r['slot'] for r in records}) == len(records)
    print(f'PASS: 12 disjoint batches, 3031 slots; round 1: {passes} math pass, '
          f'{errors} source failures, {pending} pending; round 2: '
          f'{len(extra)} indexed, {sum(r["qa"].startswith("math-pass") for r in extra)} math pass, '
          f'{253-len(extra)} unreviewed. This is NOT final math or source acceptance.')


if __name__ == '__main__':
    main()
