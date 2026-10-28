#!/usr/bin/env python3
"""Validate the canonical PKU–THU book source; optionally inspect compiled PDF."""
from pathlib import Path
import re
import json
import argparse
import subprocess

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--source-only", action="store_true")
args = parser.parse_args()

tex = (root / "book" / "main.tex").read_text(encoding="utf-8")
assert r"\input{cover.tex}" not in tex, "cover should be embedded"
assert tex.count(r"\begin{document}") == 1
assert tex.count(r"\end{document}") == 1
body = tex.split(r"\begin{document}", 1)[1].split(r"\end{document}", 1)[0]

num_problems = len(re.findall(r"\\problem\{HW\d+-\d+\}", body))
num_boxes = len(re.findall(r"\\begin\{taskbox\}\{", body))
num_answers = len(re.findall(r"\\solution\b|\\ans\b", body))
chapters = re.findall(r"\\chapter\{([^}]+)\}", body)
items = json.loads((root / "meta" / "items.json").read_text(encoding="utf-8"))
n = len(items)

assert n >= 207, ("unexpected item count regression", n)
assert num_problems + num_boxes == num_answers == n, (
    num_problems, num_boxes, num_answers, n
)
assert len(set(x["record_id"] for x in items)) == n, "duplicate record IDs"
assert len(chapters) == 13 and len(set(chapters)) == 13, chapters
assert all(x.get("chapter") and x.get("source_status") and x.get("source_id") for x in items)
assert sum(x["source_id"].startswith("PKU-2017-HW02-") for x in items) >= 13
assert sum(x["source_id"].startswith("PKU-2017-HW11-") for x in items) >= 8

if not args.source_only:
    pdf = root / "output" / "main.pdf"
    assert pdf.is_file() and pdf.stat().st_size > 100_000, "PDF missing"
    info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
    pages_match = re.search(r"Pages:\s*(\d+)", info)
    assert pages_match and int(pages_match.group(1)) >= 20, "PDF incomplete"
    extracted = subprocess.check_output(["pdftotext", str(pdf), "-"], text=True)
    assert extracted.count("解答") >= n, "PDF missing solutions"
    assert f"第 {n} 题" in extracted, "last exercise not visible in PDF"

print(f"PASS: {n} exercises, {num_answers} solutions, {len(chapters)} chapters "
      + ("[source]" if args.source_only else "[PDF]"))
