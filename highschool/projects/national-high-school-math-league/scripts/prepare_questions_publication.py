#!/usr/bin/env python3
"""Prepare reader-facing TeX from source while retaining QA records separately."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'league-tex' / 'questions'
ANNOTATION = re.compile(
    r'(?m)^[ \t]*(?:\\par\s*)?(?:\\noindent\s*)?'
    r'(?:\{\\(?:small|footnotesize)\\color\{rsgray\}'
    r'|\\textcolor\{rsgray\}\{\\(?:small|footnotesize))'
)
CHAPTER = re.compile(r'\\chapter\{[^{}]*\}')
SECTION = re.compile(r'\\section\{([^{}]*)\}')
BAD_CHARS = re.compile(r'[\ufffd\x00-\x08\x0b\x0c\x0e-\x1f\u200b\u200c\u200d\ufeff]')
VISIBLE_DRAFT = re.compile(
    r'待(?:终审|校|核|复|补)|未(?:终审|复核|核验)|草稿|初始整理版|'
    r'质检状态|本轮|暂未录入|非原图复刻|整册(?:排版|PDF)?终校|'
    r'独立数学辅助图|OCR待办'
)

def close_brace(source: str, opening: int) -> int:
    """Return the position following the closing brace; respect escaped braces."""
    depth, i = 0, opening
    while i < len(source):
        ch = source[i]
        if ch == '\\' and i + 1 < len(source) and source[i+1] in '{}':
            i += 2
            continue
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0:
                return i+1
            if depth < 0:
                break
        i += 1
    raise ValueError(f'Unbalanced note brace near character {opening}')

def strip_reader_notes(s: str) -> tuple[str, list[str]]:
    hidden = []
    while (match := ANNOTATION.search(s)) is not None:
        candidate = match.group(0)
        if r'\textcolor{rsgray}' in candidate:
            brace_start = candidate.rfind('{') + match.start()
        else:
            brace_start = candidate.find('{') + match.start()
        end = close_brace(s, brace_start)
        hidden.append(s[match.start():end].strip())
        s = s[:match.start()] + '\n' + s[end:]
    return s, hidden

def standard_chapter(stem: str) -> str:
    if not re.fullmatch(r'\d{4}(?:-(?:A1|A2|A|B))?', stem):
        raise ValueError(f'Unexpected source chapter {stem!r}')
    year, paper = stem[:4], stem[5:] if len(stem) > 4 else None
    return f'{year} 年全国高中数学联赛' + (f'（{paper} 卷）' if paper else '')

def standard_section(value: str) -> str:
    s = value.strip()
    m = re.match(r'^(一试|二试|第一试|第二试|加试)(?:[:：·\s]*)(.*)$', s)
    if not m:
        return s
    stage = {'一试': '第一试', '二试': '第二试'}.get(m.group(1), m.group(1))
    detail = m.group(2).strip()
    detail = re.sub(r'^已(?:核对|录入|校对)的?', '', detail)
    detail = re.sub(r'^(?:[一二三四五六七八九十]|\d+)道', '', detail)
    detail = re.sub(r'[、，](?:[一二三四五六七八九十]|\d+)道', '、', detail)
    detail = re.sub(r'（\s*\d+\s*(?:道|题)\s*）', '', detail)
    detail = {'选择': '选择题', '填空': '填空题', '解答': '解答题',
              '证明': '证明题', '综合': '综合题', '几何': '几何题',
              '组合': '组合题', '图论': '图论题', '数论': '数论题',
              '填空、解答': '填空与解答题', '综合证明': '综合证明题'}.get(detail, detail)
    return stage + (('·' + detail) if detail else '')

def remove_tex_comments(s: str) -> str:
    return re.sub(r'(?m)(?<!\\)%[^\n]*', '', s)

def process(path: Path) -> tuple[str, dict]:
    original = path.read_text(encoding='utf-8-sig')
    s, hidden = strip_reader_notes(original)
    title = standard_chapter(path.stem)
    s, n = CHAPTER.subn(lambda _: r'\chapter{' + title + '}', s, count=1)
    if n != 1:
        raise ValueError(f'Missing chapter command in {path}')
    s = SECTION.sub(lambda m: r'\section{' + standard_section(m.group(1)) + '}', s)
    visible = remove_tex_comments(s)
    suspect = BAD_CHARS.search(s)
    if suspect:
        raise ValueError(f'Invalid Unicode/control character in {path}: {suspect.group(0)!r}')
    match = VISIBLE_DRAFT.search(visible)
    if match:
        raise ValueError(f'Visible draft editorial phrase in {path}: {match.group(0)}')
    if s.count(r'\begin{rsproblem}') != s.count(r'\end{rsproblem}'):
        raise ValueError(f'Unbalanced question environments in {path}')
    if not s.endswith('\n'):
        s += '\n'
    return s, {'source': str(path.relative_to(ROOT)), 'heading': title,
               'hidden_editorial_notes': len(hidden), 'notes': hidden,
               'sections': SECTION.findall(s), 'changed': s != original}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--in-place', action='store_true',
                        help='Rewrite compilation working tree, after source QA')
    parser.add_argument('--report', default='build/publication_notes.json')
    args = parser.parse_args()
    files = sorted(SOURCE.glob('*.tex'))
    if len(files) != 58:
        raise ValueError(f'Expected 58 question files, found {len(files)}')
    outputs, reports = [], []
    for path in files:
        text, record = process(path)
        outputs.append((path, text))
        reports.append(record)
    if args.in_place:
        for path, text in outputs:
            path.write_text(text, encoding='utf-8')
    summary = {'edition': '全国高中数学联赛历年试题汇编',
               'chapters': len(files),
               'hidden_editorial_notes': sum(r['hidden_editorial_notes'] for r in reports),
               'files_changed': sum(r['changed'] for r in reports),
               'files': reports}
    output = ROOT / args.report
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f"PUBLICATION PASS: {len(files)} chapters; "
          f"{summary['hidden_editorial_notes']} reader-facing notes removed; "
          f"{summary['files_changed']} chapters standardized.")

if __name__ == '__main__':
    main()
