#!/usr/bin/env python3
"""First-pass static checks for two scanned-source ElegantBook projects.

This is NOT a substitute for XeLaTeX or mathematical proof verification.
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
    "chen-zhong-contest-2024": 35,
    "cai-suilin-training-2ed": 40,
}

errors: list[str] = []
for name, expected in BOOKS.items():
    folder = ROOT / "books" / name
    main = folder / "main.tex"
    progress_file = folder / "PROGRESS.json"
    if not main.is_file() or not progress_file.is_file():
        errors.append(f"{name}: missing main.tex or PROGRESS.json")
        continue

    progress = json.loads(progress_file.read_text(encoding="utf-8"))
    chapters = sorted((folder / "chapters").glob("*.tex"))
    found = sum(
        len(re.findall(r"\\origexample\{", f.read_text(encoding="utf-8")))
        for f in chapters
    )

    if found != expected:
        errors.append(f"{name}: found {found} original examples, expected {expected}")
    if progress["cumulative_example_count"] != found:
        errors.append(f"{name}: progress count differs from TeX ({found})")
    if progress.get("full_book_completed") is not False:
        errors.append(f"{name}: unexpectedly marked full book complete")

    source = main.read_text(encoding="utf-8")
    for child in re.findall(r"\\input\{([^}]+)\}", source):
        target = folder / (child + ".tex")
        if not target.is_file():
            errors.append(f"{name}: missing LaTeX input {child}")

    if not (folder / "elegantbook.cls").is_file():
        errors.append(f"{name}: no ElegantBook class")
    if progress.get("source_pdf_total_pages") not in (367, 389):
        errors.append(f"{name}: incorrect PDF total pages")
    if progress.get("fully_transcribed_source_pages"):
        errors.append(
            f"{name}: complete-page claims require separate page-by-page sign-off"
        )
    print(
        f"{name}: {found} numbered examples in {len(chapters)} chapter files, "
        f"source PDF {progress['source_pdf_total_pages']} pp"
    )

if errors:
    print("FAILED:")
    for item in errors:
        print("  -", item)
    sys.exit(1)

print("Static project/index checks passed. Actual XeLaTeX build and final QC pending.")
