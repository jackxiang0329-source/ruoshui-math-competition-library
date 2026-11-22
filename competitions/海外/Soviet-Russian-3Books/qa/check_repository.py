#!/usr/bin/env python3
"""Audits static TeX linkage, structural syntax, problem IDs and progress totals.
Does NOT compile XeLaTeX or prove mathematical results.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOKS = ("USSR-I-上编", "USSR-II-下编", "Russia-546-早期俄罗斯")
QUESTION = re.compile(r"\\(?:appsrcproblem|srcproblem)\{([^}]+)\}")
SOLUTION = re.compile(r"\\(?:appsolproblem|solproblem)\{([^}]+)\}")
INPUT = re.compile(r"\\input\{([^}]+)\}")
ENV = re.compile(r"\\(begin|end)\{([^}]+)\}")


def decomment(text):
    lines = []
    for line in text.splitlines():
        escaped = 0
        out = []
        for char in line:
            if char == "%" and escaped % 2 == 0:
                break
            out.append(char)
            escaped = escaped + 1 if char == "\\" else 0
        lines.append("".join(out))
    return "\n".join(lines)


def source(path):
    return decomment(path.read_text(encoding="utf-8"))


def check_tex(path, errors):
    body = source(path)
    depth = 0
    negative = False
    slashes = 0
    for char in body:
        if char == "{" and slashes % 2 == 0:
            depth += 1
        if char == "}" and slashes % 2 == 0:
            depth -= 1
            negative |= depth < 0
        slashes = slashes + 1 if char == "\\" else 0
    if depth or negative:
        errors.append(f"braces: {path}: depth={depth}, early-close={negative}")
    stack = []
    for kind, name in ENV.findall(body):
        if kind == "begin":
            stack.append(name)
        elif not stack or stack.pop() != name:
            errors.append(f"environment mismatch: {path}: {name}")
    if stack:
        errors.append(f"unclosed environment: {path}: {stack}")
    return body


def main():
    errors, included_counts = [], {}
    for book in BOOKS:
        folder = ROOT / book
        entry = check_tex(folder / "main.tex", errors)
        inputs = INPUT.findall(entry)
        included_counts[book] = len(inputs)
        if len(set(inputs)) != len(inputs):
            errors.append(f"duplicate inputs in {book}")
        for rel in inputs:
            if rel.startswith("drafts/") or "/drafts/" in rel:
                errors.append(f"compiled quarantined draft: {book}/{rel}")
                continue
            file = folder / rel
            if not file.is_file():
                errors.append(f"missing input: {book}/{rel}")
            else:
                check_tex(file, errors)
        if book != BOOKS[2]:
            hist = folder / "solutions/accelerated06-backfill.tex"
            if not hist.is_file():
                errors.append(f"missing historical proof file: {hist}")
            else:
                all_q = set()
                for file in (folder / "chapters").glob("*.tex"):
                    all_q.update(QUESTION.findall(source(file)))
                for q in SOLUTION.findall(source(hist)):
                    if q not in all_q:
                        errors.append(f"orphan historical proof: {book}/{q}")
    appendix = ROOT / BOOKS[2] / "appendices"
    q_ids, s_ids = {}, {}
    for file in appendix.glob("*-questions.tex"):
        for q in QUESTION.findall(check_tex(file, errors)):
            if q in q_ids:
                errors.append(f"repeated appendix source ID: {q}")
            q_ids[q] = str(file)
    for file in appendix.glob("*-solutions.tex"):
        for q in SOLUTION.findall(check_tex(file, errors)):
            if q in s_ids:
                errors.append(f"repeated appendix solution ID: {q}")
            s_ids[q] = str(file)
            if q not in q_ids:
                errors.append(f"orphan appendix solution: {q}")
    progress = json.loads((ROOT / "progress.json").read_text(encoding="utf-8"))
    if sum(b["problems_transcribed"] for b in progress["books"]) != progress["total_record_count"]:
        errors.append("core question count mismatch")
    if sum(b["independent_solutions"] for b in progress["books"]) != progress["total_solution_or_refutation_count"]:
        errors.append("core solution count mismatch")
    appendix_progress = progress.get("independent_appendix", {})
    if appendix_progress.get("source_records") != len(q_ids):
        errors.append("appendix question count mismatch")
    if appendix_progress.get("independent_solutions") != len(s_ids):
        errors.append("appendix solution count mismatch")
    print(json.dumps({
        "core_sources": progress["total_record_count"],
        "core_independent_proofs": progress["total_solution_or_refutation_count"],
        "appendix_sources": len(q_ids),
        "appendix_independent_proofs": len(s_ids),
        "main_file_input_counts": included_counts,
        "errors": errors,
        "real_xelatex_compiled": False
    }, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
