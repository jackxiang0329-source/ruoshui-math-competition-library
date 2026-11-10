#!/usr/bin/env python3
"""Validate the 2022–2026 online-source extension against actually added math prompts.

A slot is NOT a completed question until its exact ID is present in the original
question-only TeX index, and has a distinct source/QA status. 2022-2026 prompts
in the extension are independent mathematical restatements, NOT verbatim editions.
"""
from pathlib import Path
from collections import Counter
from urllib.parse import urlparse
import csv
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
def read(rel):
    with (ROOT / rel).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

papers = read("data/external-sources-2022-2026.csv")
slots = read("data/external-question-slots-2022-2026.csv")
index = read("data/question-only-index.csv")
actual = {r["id"]:r for r in index if r["year"] in {str(y) for y in range(2022,2027)}}
source_map = {(r["year"],r["paper"]):r for r in papers}
errors = []

expected_editions = {(str(y),p) for y in range(2023,2027) for p in ("A","B")}
expected_editions.update({("2022",p) for p in ("A","B","A1","A2","B1")})
if len(papers)!=13 or set(source_map)!=expected_editions:
    errors.append("Wrong number or identity of the 13 researched paper editions")

ids = [r["id"] for r in slots]
if len(slots)!=180 or len(set(ids))!=180:
    errors.append("Source slots must contain exactly 180 unique paper positions")
counts = Counter((r["year"],r["paper"]) for r in slots)
for key in expected_editions:
    n=counts[key]
    if key==("2022","B1"):
        if n!=0: errors.append("2022 B1 unverified paper count cannot be invented")
    elif n!=15:
        errors.append(f"{key}: expected 15 paper positions, found {n}")

restated_ids = set()
for r in slots:
    sid=r["id"]
    match=re.fullmatch(r"(202[2-6])-(?:(A1|A2|B1)-(\d{2})|([AB])(\d{2}))",sid)
    if not match:
        errors.append(f"Malformed ID: {sid}")
        continue
    y,long_p,long_n,short_p,short_n=match.groups()
    paper=long_p or short_p
    n=int(long_n or short_n)
    if (r["year"],r["paper"],r["original_ordinal"])!=(y,paper,str(n)):
        errors.append(f"Paper fields disagree: {sid}")
    expected_round="first" if n<=11 else "second"
    if r["round"]!=expected_round:
        errors.append(f"Wrong round: {sid}")
    edition=source_map.get((y,paper))
    expected_url=edition.get("round1_source_url" if n<=11 else "round2_source_url") if edition else ""
    if r["source_url"]!=expected_url or urlparse(expected_url).scheme!="https":
        errors.append(f"Bad or wrong source: {sid}")
    state=r["transcription_status"]
    if state=="not_transcribed":
        if r["qa_status"]!="awaiting_source_pdf_validation" or sid in actual:
            errors.append(f"Pending slot improperly indexed or QA completed: {sid}")
    elif state=="math_restatement_added":
        restated_ids.add(sid)
        entry=actual.get(sid)
        if entry is None:
            errors.append(f"Restated source slot lacks corresponding TeX index: {sid}")
        elif (entry["origin"],entry["batch"]) not in {("math_equivalent_rewording","11"),("original_image_math_restatement","23")}:
            errors.append(f"Source-index origin/batch incorrect: {sid}")
        elif entry["qa_status"]!=r["qa_status"]:
            errors.append(f"Source-index QA differs from slot QA: {sid}")
    else:
        errors.append(f"Unexpected transcription status: {sid}")

if set(actual)!=restated_ids:
    errors.append(f"Completed extension index {len(actual)} disagrees with restated source slots {len(restated_ids)}")
if errors:
    print("\n".join(errors),file=sys.stderr)
    sys.exit(1)
print(f"PASS: {len(papers)} online editions; {len(slots)} total slots; "
      f"{len(restated_ids)} mathematically restated and indexed; "
      f"{len(slots)-len(restated_ids)} pending; {len(index)} book entries total.")
