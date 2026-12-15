#!/usr/bin/env python3
"""Check 2022–2026 source editions, provenance aliases, slots and actual index.

The catalogue's round1/round2 URL is the PRIMARY link, not the only valid
original source. Exact secondary source URLs must be reviewed and registered
in data/external-source-aliases-2022-2026.csv. An alias is provenance, not proof
that all original symbols or figures have passed final visual QA.
"""
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse
import csv
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

def read(rel):
    with (ROOT / rel).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def https_url(value):
    parsed = urlparse(value or "")
    return parsed.scheme == "https" and bool(parsed.hostname) and not parsed.username and not parsed.password

papers = read("data/external-sources-2022-2026.csv")
slots = read("data/external-question-slots-2022-2026.csv")
aliases = read("data/external-source-aliases-2022-2026.csv")
index = read("data/question-only-index.csv")
source_map = {(r["year"], r["paper"]): r for r in papers}
actual = {r["id"]: r for r in index if r["year"] in {str(y) for y in range(2022, 2027)}}
errors = []

expected_editions = {(str(y), p) for y in range(2023, 2027) for p in ("A", "B")}
expected_editions.update({("2022", p) for p in ("A", "B", "A1", "A2", "B1")})
if len(papers) != 13 or set(source_map) != expected_editions:
    errors.append("Wrong or repeated paper editions (expected 13)")

slot_ids = [r["id"] for r in slots]
if len(slots) != 180 or len(set(slot_ids)) != 180:
    errors.append("Expected exactly 180 unique predefined source positions")
counts = Counter((r["year"], r["paper"]) for r in slots)
for edition in expected_editions:
    n = counts[edition]
    if edition == ("2022", "B1"):
        if n:
            errors.append("B1 source length is unverified; cannot preallocate any positions")
    elif n != 15:
        errors.append(f"{edition}: expected 15 predefined positions, found {n}")

# Maintain an explicit, strictly keyed list of secondary links used by earlier
# question transcriptions. Never silently accept an arbitrary, unregistered URL.
allowed_aliases = set()
for row in aliases:
    key = (row["year"], row["paper"], row["round"], row["source_url"])
    edition = (row["year"], row["paper"])
    paper = source_map.get(edition)
    if key in allowed_aliases:
        errors.append(f"Duplicate source alias: {key}")
    allowed_aliases.add(key)
    if paper is None or row["round"] not in ("first", "second"):
        errors.append(f"Alias refers to unknown edition or round: {key}")
        continue
    canonical = paper["round1_source_url" if row["round"] == "first" else "round2_source_url"]
    if row["source_url"] == canonical:
        errors.append(f"Redundant alias duplicates primary edition URL: {key}")
    if not https_url(row["source_url"]):
        errors.append(f"Alias is not an HTTPS source: {key}")
    if not row.get("qa_note"):
        errors.append(f"Source alias lacks review note: {key}")

restated = set()
used_aliases = set()
for row in slots:
    sid = row.get("id", "")
    match = re.fullmatch(r"(202[2-6])-(?:(A1|A2|B1)-(\d{2})|([AB])(\d{2}))", sid)
    if not match:
        errors.append(f"Malformed question identifier: {sid}")
        continue
    year, long_paper, long_number, short_paper, short_number = match.groups()
    paper = long_paper or short_paper
    number = int(long_number or short_number)
    edition = (year, paper)
    if (row["year"], row["paper"], row["original_ordinal"]) != (year, paper, str(number)):
        errors.append(f"{sid}: year/paper/original ordinal mismatch")
    expected_round = "first" if number <= 11 else "second"
    if row["round"] != expected_round:
        errors.append(f"{sid}: wrong exam round")
    paper_record = source_map.get(edition)
    if paper_record is None:
        errors.append(f"{sid}: paper missing from external-sources CSV")
        continue
    primary = paper_record["round1_source_url" if expected_round == "first" else "round2_source_url"]
    source_url = row.get("source_url", "")
    key = (year, paper, expected_round, source_url)
    if not https_url(source_url):
        errors.append(f"{sid}: no valid HTTPS source link")
    if source_url != primary:
        if key not in allowed_aliases:
            errors.append(f"{sid}: unregistered source URL (not primary or listed alias)")
        else:
            used_aliases.add(key)
    state = row["transcription_status"]
    if state == "not_transcribed":
        if row["qa_status"] != "awaiting_source_pdf_validation" or sid in actual:
            errors.append(f"{sid}: pending slot indexed or falsely marked verified")
    elif state == "math_restatement_added":
        restated.add(sid)
        index_row = actual.get(sid)
        if index_row is None:
            errors.append(f"{sid}: indexed TeX question missing")
            continue
        if index_row.get("origin") not in ("math_equivalent_rewording", "original_image_math_restatement"):
            errors.append(f"{sid}: invalid original-math restatement origin")
        batch = index_row.get("batch", "")
        if not batch.isdigit() or int(batch) < 11:
            errors.append(f"{sid}: extension batch must be >= 11, found {batch!r}")
        if index_row["qa_status"] != row["qa_status"]:
            errors.append(f"{sid}: QA status disagrees with indexed question")
        if not row.get("source_status"):
            errors.append(f"{sid}: recorded question has no source status")
    else:
        errors.append(f"{sid}: unknown transcription state {state!r}")


# Pin the official A1 second-round ordinal-to-topic mapping after a source
# audit found a 3-cycle of incorrectly assigned 2022-A1-13/14/15 IDs.
# This checks both TeX ordering and content, not merely that 15 IDs exist.
a1_tex = (ROOT / "league-tex/questions/2022-A1.tex").read_text(encoding="utf-8")
a1_blocks = re.findall(
    r"\\begin\{rsproblem\}\{(2022-A1-\d{2})\}([\s\S]*?)\\end\{rsproblem\}",
    a1_tex,
)
a1_ids = [sid for sid, _ in a1_blocks]
if a1_ids != [f"2022-A1-{i:02d}" for i in range(1, 16)]:
    errors.append("2022 A1 TeX source ordinal ordering is not 01..15")
a1_topics = {
    "2022-A1-12": ("P=(a-b)(b-c)(c-d)",),
    "2022-A1-13": ("锐角三角形", "直线 $QM$"),
    "2022-A1-14": ("无限的正整数集合", r"\gcd(xy+2022"),
    "2022-A1-15": ("六回合填数游戏", r"T\ge r"),
}
a1_by_id = dict(a1_blocks)
for aid, phrases in a1_topics.items():
    if aid not in a1_by_id or any(phrase not in a1_by_id[aid] for phrase in phrases):
        errors.append(f"{aid}: source problem content mismatches official A1 ordinal")
a1_meta = {
    "2022-A1-13": "tikz_independent_math_exact_original_picture_pending",
    "2022-A1-14": "math_restatement_grading_crosschecked_needs_original_visual",
    "2022-A1-15": "math_restatement_grading_crosschecked_needs_original_visual",
}
for sid, qa in a1_meta.items():
    indexed = actual.get(sid)
    if indexed is None or indexed.get("qa_status") != qa:
        errors.append(f"{sid}: audit provenance not attached to official source ordinal")


for key in sorted(allowed_aliases - used_aliases):
    errors.append(f"Registered source alias is unused; remove obsolete alias: {key}")
if set(actual) != restated:
    errors.append(f"Indexed 2022–2026 IDs ({len(actual)}) differ from completed slots ({len(restated)})")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"PASS: {len(papers)} editions; {len(slots)} predefined slots; "
      f"{len(restated)} recorded; {len(slots)-len(restated)} pending; "
      f"{len(allowed_aliases)} registered alternate sources; {len(index)} total indexed questions.")
