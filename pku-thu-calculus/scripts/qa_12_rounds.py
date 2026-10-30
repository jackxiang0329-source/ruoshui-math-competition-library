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


def check_unified_topic_numbering():
    """Count both topic macros in actual source order; never taskbox-only."""
    files = (('01-topics-foundations.tex', 808, 73),
             ('02-topics-advanced.tex', 692, 7))
    ordinal, problem_slots = 0, []
    for name, expected_total, expected_problem in files:
        source = (PROJECT / 'book' / name).read_text(encoding='utf8')
        matches = list(re.finditer(r'\\problem\{|\\begin\{taskbox\}\{', source))
        assert len(matches) == expected_total, f'{name}: topic count changed'
        count_problem = 0
        for match in matches:
            ordinal += 1
            if match.group() == r'\problem{':
                count_problem += 1
                problem_slots.append(ordinal)
        assert count_problem == expected_problem, f'{name}: mixed macro count changed'
    # The first-file homework macros are 73; only the seven interleaved
    # second-file macro positions are fixed anchors for the QA index.
    assert problem_slots[-7:] == [862, 990, 1386, 1387, 1485, 1486, 1487], (
        'advanced topics mixed-macro position drift; remap QA slots before acceptance'
    )
    assert ordinal == 1500
    return problem_slots


def main():
    check_unified_topic_numbering()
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
    actual_defects = ('T1110', 'T1200', 'T1218', 'T1436')
    by_slot = {r['slot']: r for r in records}
    assert all(by_slot[k]['qa'] == 'original-question-fail' for k in actual_defects), (
        'historical taskbox-only indexing has returned: original question defects shifted'
    )
    assert by_slot['E1435']['qa'] == 'archive-question-incomplete-geometric-side'
    print(f'PASS: 12 disjoint batches, 3031 slots; round 1: '
          f'{passes} math pass, {errors} source failures, {pending} pending; '
          + '; '.join(reports) + '. This is NOT final math or source acceptance.')


if __name__ == '__main__':
    main()
