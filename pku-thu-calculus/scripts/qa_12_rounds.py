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
    offset = 0
    reports = []
    for i in range(2, 13):
        row = d['rounds'][i - 1]
        ta, tb = (int(v[1:]) for v in row['topic_slots'].split('-'))
        ea, eb = (int(v[1:]) for v in row['exam_slots'].split('-'))
        all_t = [f'T{k:04d}' for k in range(ta, tb + 1)]
        all_e = [f'E{k:04d}' for k in range(ea, eb + 1)]
        allowed = set(all_t + all_e)
        block = []
        while offset < len(extra) and extra[offset]['slot'] in allowed:
            block.append(extra[offset])
            offset += 1
        key = f'round{i:02d}'
        if key not in d:
            assert not block, f'{key} rows without summary'
            continue
        m = d[key]
        slots = [x['slot'] for x in block]
        t_slots = [s for s in slots if s.startswith('T')]
        e_slots = [s for s in slots if s.startswith('E')]
        assert t_slots == all_t[:len(t_slots)], f'{key}: topic prefix/order'
        assert e_slots == all_e[:len(e_slots)], f'{key}: exam prefix/order'
        assert slots == t_slots + e_slots, f'{key}: topic before exams'
        assert len(block) == m['covered_qa_rows'] <= row['count']
        assert m['independently_math_pass'] == sum(
            x['qa'].startswith('math-pass') for x in block)
        assert m['original_question_fail'] == sum(
            x['qa'] == 'original-question-fail' for x in block)
        assert m['strict_pending'] == row['count'] - len(block)
        assert all(x.get('source_semantic') for x in block)
        assert all(x.get('independent_math_check') for x in block
                   if x['qa'].startswith('math-pass'))
        reports.append(f'{key}: {len(block)}/{row["count"]}')
    assert offset == len(extra), 'QA entries outside current round or out of order'
    assert len({r['slot'] for r in records}) == len(records)
    print(f'PASS: 12 disjoint batches, 3031 slots; round 1: '
          f'{passes} math pass, {errors} source failures, {pending} pending; '
          + '; '.join(reports) + '. This is NOT final math or source acceptance.')


if __name__ == '__main__':
    main()
