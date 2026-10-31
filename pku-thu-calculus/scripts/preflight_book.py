#!/usr/bin/env python3
"""Static preflight for the five-file calculus book.

This checks book structure and source-audit metadata, NOT mathematical correctness
or successful LaTeX typesetting. Run from any directory:
  python3 pku-thu-calculus/scripts/preflight_book.py
"""
from collections import Counter
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
SOURCES = [
    "main.tex",
    "01-topics-foundations.tex",
    "02-topics-advanced.tex",
    "03-exams-historical.tex",
    "04-exams-current.tex",
]


def clean_tex_comments(source: str) -> str:
    """Discard real TeX comments, keeping escaped percent signs."""
    lines = []
    for line in source.splitlines():
        for i, char in enumerate(line):
            if char != "%":
                continue
            j = i - 1
            while j >= 0 and line[j] == "\\":
                j -= 1
            if (i - j - 1) % 2 == 0:
                line = line[:i]
                break
        lines.append(line)
    return "\n".join(lines)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_environments(source: str, filename: str) -> None:
    tokens = re.finditer(r"\\(begin|end)\{([A-Za-z*]+)\}", source)
    stack = []
    for token in tokens:
        operation, env = token.group(1, 2)
        if operation == "begin":
            stack.append(env)
        else:
            require(bool(stack), f"{filename}: unexpected end of {env}")
            opened = stack.pop()
            require(opened == env, f"{filename}: {opened} closed as {env}")
    require(not stack, f"{filename}: unclosed environments: {stack[-5:]}")


def count(regex: str, source: str) -> int:
    return len(re.findall(regex, source))


def check_exam_chapters(source: str, filename: str) -> tuple[int, int]:
    chapters = list(re.finditer(r"\\chapter(?:\[[^\]]*\])?\{", source))
    require(bool(chapters), f"{filename}: no exam chapters")
    q_total = a_total = 0
    for index, match in enumerate(chapters):
        chunk = source[match.start():chapters[index + 1].start()
                       if index + 1 < len(chapters) else len(source)]
        questions = count(r"\\begin\{paperbox\}", chunk)
        answers = count(r"\\ans\b", chunk)
        require(questions == answers,
                f"{filename}: chapter {index+1}: {questions} questions, "
                f"{answers} answers")
        q_total += questions
        a_total += answers
    return q_total, a_total


def main() -> None:
    raw = {name: (BOOK / name).read_text(encoding="utf-8")
           for name in SOURCES}
    clean = {name: clean_tex_comments(text) for name, text in raw.items()}
    main_tex = clean["main.tex"]
    require(count(r"\\begin\{document\}", main_tex) == 1, "missing document")
    require(count(r"\\end\{document\}", main_tex) == 1, "missing document end")
    require(r"\newcommand{\problem}[3]{\begin{exbox}{专题 #1" in main_tex,
            "topic labels must not imply unverifiable PKU authorship")
    require(all(r"\hypertarget{" + anchor + "}{}" in clean[name]
                for name, anchor in (("01-topics-foundations.tex", "bk-topics"),
                                      ("03-exams-historical.tex", "bk-thu"),
                                      ("04-exams-current.tex", "bk-pku"),
                                      ("04-exams-current.tex", "bk-appendix"))),
            "missing division navigation destination")
    require(all(r"\hyperlink{" + anchor + "}" in main_tex for anchor in
                ("bk-topics", "bk-thu", "bk-pku", "bk-appendix")),
            "missing quick-navigation link")

    inputs = re.findall(r"\\input\{([^}]+)\}", main_tex)
    require(inputs == SOURCES[1:],
            f"main.tex must include exactly four books in order: {inputs}")

    for name, content in clean.items():
        check_environments(content, name)

    topic_names = SOURCES[1:3]
    exam_names = SOURCES[3:5]
    topic_questions = sum(
        count(r"\\begin\{taskbox\}|\\problem\{", clean[name])
        for name in topic_names)
    topic_answers = sum(
        count(r"\\ans\b|\\solution\b", clean[name])
        for name in topic_names)
    require(topic_questions == topic_answers == 1500,
            f"topic Q/A mismatch: {topic_questions} / {topic_answers}")

    exam_counts = [check_exam_chapters(clean[n], n) for n in exam_names]
    exam_questions = sum(row[0] for row in exam_counts)
    exam_answers = sum(row[1] for row in exam_counts)
    require(exam_questions == exam_answers == 1531,
            f"exam Q/A mismatch: {exam_questions} / {exam_answers}")

    all_tex = "\n".join(clean.values())
    labels = re.findall(r"\\label\{([^}]+)\}", all_tex)
    anchors = re.findall(r"\\hypertarget\{([^}]+)\}", all_tex)
    require(all(n == 1 for n in Counter(labels).values()),
            "duplicate LaTeX labels")
    require(all(n == 1 for n in Counter(anchors).values()),
            "duplicate exam hypertargets")
    require(len(anchors) == exam_questions,
            f"exam anchors {len(anchors)} != {exam_questions}")

    source_qa3 = ROOT / "meta" / "qa3_pku_course_staff_source_pdf_audit_2026-10-30.json"
    if source_qa3.exists():
        metadata = json.loads(source_qa3.read_text(encoding="utf-8"))
        verified = metadata["slots"]
        names = [row["slot"] for row in verified]
        require(len(names) == len(set(names)) == 89,
                "duplicate or missing source slots in QA3")
        require(all(re.fullmatch(r"E\d{4}", n) and 1 <= int(n[1:]) <= 1531
                    for n in names), "out-of-range QA3 exam slot")
        require(len(metadata["source"]) == 5, "QA3 source documents changed")
        require(sum(row["pages"] for row in metadata["source"]) == 22,
                "QA3 page count mismatch")

    print(
        "PASS: five-file LaTeX structural preflight; "
        f"{topic_questions} topic Q+A, {exam_questions} exam Q+A, "
        f"{len(labels)} unique labels, {len(anchors)} unique anchors. "
        "This does NOT certify PDF compilation, original exam authenticity, "
        "or mathematical correctness."
    )


if __name__ == "__main__":
    main()
