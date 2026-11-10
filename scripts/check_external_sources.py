#!/usr/bin/env python3
"""Validate the separate 2022-2026 PUBLIC-SOURCE RESEARCH STAGING indexes.

IMPORTANT: Rows in external-question-slots-2022-2026.csv are NOT question texts.
They must NOT be counted as transcribed questions or included in the LaTeX book
until the faithful source-question text and figure are verified.
"""
from pathlib import Path
from collections import Counter
import csv
import re
import sys
from urllib.parse import urlparse

root = Path(__file__).resolve().parents[1]
def read(path):
    with (root/path).open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))

papers = read("data/external-sources-2022-2026.csv")
slots = read("data/external-question-slots-2022-2026.csv")
already = read("data/question-only-index.csv")

errors = []
keys = [(r["year"],r["paper"]) for r in papers]
if len(papers) != 13 or len(set(keys)) != 13:
    errors.append("Expected exactly 13 distinct external paper editions")
if set(keys) != {(str(y),paper) for y in range(2023,2027) for paper in ("A","B")} | {
    ("2022",p) for p in ("A","B","A1","A2","B1")}:
    errors.append("External editions incomplete or have unexpected years/papers")

ids = [r["id"] for r in slots]
if len(slots) != 180 or len(set(ids)) != 180:
    errors.append("Expected 180 distinct NOT-TRANSCRIBED source slots")
count = Counter((r["year"],r["paper"]) for r in slots)
for year,paper in keys:
    n = count.get((year,paper),0)
    if (year,paper)==("2022","B1"):
        if n != 0:
            errors.append("2022 B1 count not established: do not allocate placeholder items")
    elif n != 15:
        errors.append(f"{year}-{paper}: expected 15 staging slots; got {n}")

paper_map = {(r["year"], r["paper"]): r for r in papers}
for r in slots:
    id=r["id"]
    match=re.fullmatch(r"(202[2-6])-(?:(A1|A2|B1)-(\d{2})|([AB])(\d{2}))",id)
    if not match:
        errors.append(f"Bad slot ID: {id}")
        continue
    y,extended,num_extended,ordinary,num_ordinary=match.groups()
    p=extended or ordinary
    n=int(num_extended or num_ordinary)
    if r["year"]!=y or r["paper"]!=p or int(r["original_ordinal"])!=n or not 1<=n<=15:
        errors.append(f"Field mismatch {id}")
    if r["round"]!=("first" if n<=11 else "second"):
        errors.append(f"Wrong round {id}")
    if r["transcription_status"]!="not_transcribed":
        errors.append(f"Must NOT claim actual transcription from source staging: {id}")
    if r["qa_status"]!="awaiting_source_pdf_validation":
        errors.append(f"Unverified original source text cannot be marked QA complete: {id}")
    if not urlparse(r["source_url"]).scheme=="https":
        errors.append(f"No usable HTTPS link {id}")
    source_record = paper_map.get((r["year"], r["paper"]))
    source_col = "round1_source_url" if n <= 11 else "round2_source_url"
    if source_record is None or r["source_url"] != source_record.get(source_col):
        errors.append(f"Wrong round source URL for {id}")

if any(r["id"] in set(ids) for r in already):
    errors.append("Untranscribed research slots must not be included in the completed question index")
if any(r["year"] in ("2022","2023","2024","2025","2026") for r in already):
    errors.append("Completed index contains 2022-2026 entries; update staged status only after actual transcription")

if errors:
    print("\n".join(errors),file=sys.stderr)
    sys.exit(1)
print(f"PASS: {len(papers)} researched versions, {len(slots)} pending source slots, "
      f"{len(already)} existing transcribed question entries unaffected.")
