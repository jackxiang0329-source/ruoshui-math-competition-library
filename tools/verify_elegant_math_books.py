#!/usr/bin/env python3
"""Source-linked structural QC for two ElegantBook books.

Static checks ONLY. They do not substitute for XeLaTeX compilation,
manual comparison with scan pages, or rigorous mathematical proof audit.
Run from repository root:
    python tools/verify_elegant_math_books.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOKS = {
    "chen-zhong-contest-2024": {"examples": 228, "exercises": 73, "pages": 367},
    "cai-suilin-training-2ed": {"examples": 183, "exercises": 147, "pages": 389},
}
errors = []

def tex_no_comments(source: str) -> str:
    return "\n".join(re.split(r"(?<!\\)%", line, maxsplit=1)[0]
                     for line in source.splitlines())

for name, spec in BOOKS.items():
    folder = ROOT / "books" / name
    main_file = folder / "main.tex"
    progress_file = folder / "PROGRESS.json"
    if not (main_file.is_file() and progress_file.is_file()):
        errors.append(f"{name}: main.tex/PROGRESS.json missing")
        continue
    progress = json.loads(progress_file.read_text(encoding="utf-8"))
    tex_files = sorted((folder / "chapters").glob("*.tex"))
    contents = [tex_no_comments(p.read_text(encoding="utf-8")) for p in tex_files]
    found = sum(len(re.findall(r"\\origexample\{", content)) for content in contents)
    if found != spec["examples"]:
        errors.append(f"{name}: {found} example markers, expected {spec['examples']}")
    if progress.get("cumulative_example_count") != found:
        errors.append(f"{name}: progress/example disagreement")
    if progress.get("exercise_statement_count") != spec["exercises"]:
        errors.append(f"{name}: incorrect exercise statement count")
    if progress.get("cumulative_distinct_problem_count") != found + spec["exercises"]:
        errors.append(f"{name}: distinct problem count mismatch")
    if progress.get("source_pdf_total_pages") != spec["pages"]:
        errors.append(f"{name}: unexpected total physical PDF pages")
    if progress.get("full_book_completed") is not False:
        errors.append(f"{name}: falsely marked full book complete")
    if progress.get("latex_build_passed") is not False:
        errors.append(f"{name}: unverified successful build claim")

    main = tex_no_comments(main_file.read_text(encoding="utf-8"))
    inputs = re.findall(r"\\input\{([^}]+)\}", main)
    if len(inputs) != len(set(inputs)):
        errors.append(f"{name}: duplicate \\input directives")
    for target in inputs:
        if not (folder / (target + ".tex")).is_file():
            errors.append(f"{name}: missing input {target}.tex")
    if not (folder / "elegantbook.cls").is_file():
        errors.append(f"{name}: missing elegantbook.cls")
    for p in tex_files:
        text = tex_no_comments(p.read_text(encoding="utf-8"))
        level = 0
        for i, char in enumerate(text):
            if char == "{" and (i == 0 or text[i-1] != "\\"):
                level += 1
            if char == "}" and (i == 0 or text[i-1] != "\\"):
                level -= 1
                if level < 0:
                    errors.append(f"{p}: too many closing braces")
                    break
        if level != 0:
            errors.append(f"{p}: brace balance {level}")
    print(f"{name}: {found} examples + {spec['exercises']} exercises, "
          f"{len(tex_files)} chapter files; structural QC checked")
    if name == "chen-zhong-contest-2024":
        selected = sum(len(re.findall(r"\\chenTwoExercise\{", content))
                       for content in contents)
        if selected != 35:
            errors.append(f"{name}: {selected} chapter-two Chen worked exercises; expected 35")
        selected_ids = progress.get("topic2_exercises_with_editable_tex", [])
        if len(selected_ids) != 35 or len(set(selected_ids)) != 35:
            errors.append(f"{name}: topic-two exercise ID list inconsistent")
        topic3 = sum(len(re.findall(r"\\chenThreeExercise\{", content)) for content in contents)
        if topic3 != 15:
            errors.append(f"{name}: {topic3} chapter-three Chen worked exercises; expected 15")
        topic3_ids = progress.get("topic3_exercises_with_editable_tex", [])
        if len(topic3_ids) != 15 or len(set(topic3_ids)) != 15:
            errors.append(f"{name}: chapter-three Chen exercise ID list inconsistent")
    if name == "cai-suilin-training-2ed":
        selected = sum(len(re.findall(r"\\chTwoExercise\{", content))
                       for content in contents)
        if selected != 42:
            errors.append(f"{name}: {selected} chapter-two worked exercises; expected 42")
        selected_ids = progress.get("chapter2_exercises_with_editable_tex", [])
        if len(selected_ids) != 42 or len(set(selected_ids)) != 42:
            errors.append(f"{name}: chapter-two exercise ID list inconsistent")
        third = sum(len(re.findall(r"\\caiThreeExercise\{", content)) for content in contents)
        if third != 43:
            errors.append(f"{name}: {third} chapter-three Cai worked exercises; expected 43")
        third_ids = progress.get("chapter3_exercises_with_editable_tex", [])
        if len(third_ids) != 43 or len(set(third_ids)) != 43:
            errors.append(f"{name}: chapter-three exercise ID list inconsistent")
        fourth = sum(len(re.findall(r"\\caiFourExercise\{", content)) for content in contents)
        if fourth != 19:
            errors.append(f"{name}: {fourth} chapter-four Cai worked exercises; expected 19")
        fourth_ids = progress.get("chapter4_exercises_with_editable_tex", [])
        if len(fourth_ids) != 19 or len(set(fourth_ids)) != 19:
            errors.append(f"{name}: chapter-four exercise ID list inconsistent")
if errors:
    print("FAIL:", *errors, sep="\n- ")
    sys.exit(1)
print("PASS: structural bookkeeping only; XeLaTeX and full-book proofreading pending")
