#!/usr/bin/env python3
"""Source-only structural QA for the unified calculus edition.

Run: python3 pku-thu-calculus/scripts/qa_edition_layout.py
Does not claim mathematical correctness or official examination authenticity.
"""
import re
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1] / 'book'
# In a standalone local checkout, fall back to the adjacent book directory.
if not BOOK.exists():
    BOOK = Path(__file__).resolve().parent / 'book'
FILES = ['03-exams-historical.tex', '04-exams-current.tex']


def check_file(filename):
    source = (BOOK / filename).read_text(encoding='utf-8')
    if r'\part{' in source:
        raise AssertionError(f'{filename}: isolated part title found')
    chapters = list(re.finditer(r'(?m)^\\chapter\[([^\n]*)\]\{([^\n]*)\}', source))
    assert chapters, f'{filename}: no exam chapters'
    exam_titles = []
    title_lengths = []
    problems = answers = 0
    for i, m in enumerate(chapters):
        short, title = m.groups()
        # Edition rule: one consistent main-title shape; keep long grade/source metadata below it.
        assert short == title.split(' · ', 1)[1], f'Mismatched TOC title: {title}'
        assert re.match(r'^(清华大学|北京大学|院校待核) · (?:20\d{2}年|年份待核) · .+ · '
                        r'(?:期中考试|期末考试|期中样卷|期末样卷|小测验|样卷|讲座练习|竞赛试题|练习卷|试卷)'
                        r'(?:（(?:资料\d+|[AB]文件)）)?$', title), f'Bad chapter title: {title}'
        assert not re.search(r'（[^）]*(?:学年|\d{4}级|第三方整理|回忆版|参考答案整理)', title), title
        title_lengths.append(len(title))
        end = chapters[i + 1].start() if i + 1 < len(chapters) else len(source)
        chunk = source[m.end():end]
        if r'\chapter*{资料说明与来源索引}' in chunk:
            chunk = chunk.split(r'\chapter*{资料说明与来源索引}')[0]
        assert r'\section*{试题}' in chunk, title
        assert r'\section*{参考解答与提示}' in chunk, title
        q, a = chunk.split(r'\section*{参考解答与提示}', 1)
        nq = q.count(r'\begin{paperbox}')
        na = a.count(r'\ans')
        assert nq > 0 and nq == na, (title, nq, na)
        assert r'\ans' not in q, f'{title}: answer leaked into question section'
        assert r'\begin{paperbox}' not in a, f'{title}: problem box leaked into solutions'
        q_targets = re.findall(r'\\hypertarget\{([^}]+)\}', q)
        answer_links = re.findall(r'\\hyperlink\{([^}]+)\}', a)
        assert len(q_targets) == nq and len(answer_links) == na, title
        assert len(set(q_targets)) == nq, f'{title}: duplicate question anchor'
        assert set(q_targets) == set(answer_links), f'{title}: broken answer backlink'
        assert '原卷正确项' not in q, f'{title}: answer leaks into question'
        problems += nq
        answers += na
        yearmatch = re.search(r'(20\d\d)年', title)
        year = int(yearmatch.group(1)) if yearmatch else 9999
        school = ('THU' if '清华大学' in title else
                  'PKU' if '北京大学' in title else
                  'UNKNOWN' if '院校待核' in title else None)
        assert school is not None, f'Unclassified university: {title}'
        exam_titles.append((school, year, title))
    assert len(set(t for _,_,t in exam_titles)) == len(exam_titles), f'Duplicate titles in {filename}'
    return exam_titles, problems, answers, title_lengths


def main():
    all_titles = []
    count_p = count_a = 0
    lengths = []
    for f in FILES:
        titles, p, a, L = check_file(f)
        lengths.extend(L)
        all_titles.extend(titles)
        count_p += p
        count_a += a
    order = {'THU': 0, 'PKU': 1, 'UNKNOWN': 2}
    previous = (-1, -1)
    for school, year, title in all_titles:
        key = (order[school], year)
        assert key >= previous, f'University/year misordered: {title}'
        previous = key
    assert len(all_titles) == 75, len(all_titles)
    assert len(set(t for _,_,t in all_titles)) == len(all_titles), 'Cross-file duplicate titles'
    assert 23 <= min(lengths) and max(lengths) <= 36 and max(lengths)-min(lengths) <= 12, (min(lengths),max(lengths))
    assert count_p == count_a == 1531, (count_p, count_a)
    mainfile = (BOOK / 'main.tex').read_text(encoding='utf-8')
    assert mainfile.count(r'\tableofcontents') == 1
    assert r'\chapter*{编写说明}' in mainfile
    assert r'\input{03-exams-historical.tex}' in mainfile
    assert r'\input{04-exams-current.tex}' in mainfile
    print(f'PASS: {len(all_titles)} source papers, {count_p} question boxes, '
          f'{count_a} answer blocks; THU -> PKU -> unknown; calendar years ordered; '
          f'heading lengths {min(lengths)}-{max(lengths)} chars.')


if __name__ == '__main__':
    main()
