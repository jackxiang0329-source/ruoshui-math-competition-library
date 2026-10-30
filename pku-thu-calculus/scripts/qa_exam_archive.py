#!/usr/bin/env python3
"""Source-only QA for PKU/THU exam navigation and original practice imports.

Does not validate mathematics or certify any third-party paper as an official scan.
Run: python pku-thu-calculus/scripts/qa_exam_archive.py
"""
from pathlib import Path
from collections import Counter
import csv
import json
import re

ROOT = Path(__file__).resolve().parents[1]
EXAMS = ROOT / "exams" / "2007-2026"

def rows(name):
    with (EXAMS / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

catalog = rows("catalog.csv")
coverage = rows("coverage_2007_2026.csv")
practice = rows("original_practice_index.csv")
items = json.loads((ROOT / "meta" / "items.json").read_text(encoding="utf-8"))
from book_sources import load_book_source
tex = load_book_source(ROOT)

assert len(catalog) >= 38, "historical sources were lost"
assert len({(r["school"], r["year"], r["course"], r["exam_type"], r["variant"], r["url"]) for r in catalog}) == len(catalog)
assert all(r["year"] == "undated" or (r["year"].isdigit() and 2005 <= int(r["year"]) <= 2026) for r in catalog), "historical and undated sources must be explicit"
assert all(r["url"].startswith("https://") for r in catalog)
assert all(r["source_host"] != "official_university_original_certified" for r in catalog)
assert {(r["year"], r["variant"]) for r in catalog if r["school"] == "PKU" and r["course"] == "高等数学D" and r["exam_type"] == "final" and r["year"] == "2022"} == {("2022", "A"), ("2022", "B")}

# Exactly 300 core cells (2007--2026, five tracks, three exam types);
# a single separately labeled T(3) row is NOT A1/A2 coverage.
tracked_courses = {("PKU", "数学分析I"), ("PKU", "数学分析II"),
                   ("PKU", "高等数学D"), ("THU", "微积分A1"), ("THU", "微积分A2")}
core_coverage = [r for r in coverage if (r["school"], r["course"]) in tracked_courses]
extra_coverage = [r for r in coverage if (r["school"], r["course"]) not in tracked_courses]
assert len(core_coverage) == 300, "20 years x 5 tracks x 3 types required"
assert len(extra_coverage) == 1 and extra_coverage[0]["course"] == "微积分T3"
assert extra_coverage[0]["year"] == "2023" and extra_coverage[0]["school"] == "THU"
cells = {(r["year"], r["school"], r["course"], r["exam_type"]) for r in coverage}
assert len(cells) == len(coverage) == 301, "duplicate coverage cells"
assert {r["year"] for r in core_coverage} == {str(i) for i in range(2007, 2027)}
assert {r["exam_type"] for r in core_coverage} == {"midterm", "final", "quiz"}
assert len([r for r in core_coverage if r["exam_type"] == "quiz"]) == 100
for _year in range(2007, 2027):
    for _school, _course in tracked_courses:
        for _exam_type in ("midterm", "final", "quiz"):
            assert (str(_year), _school, _course, _exam_type) in cells
# A1 2021 photographed B paper is catalogued as 'final_B', but the
# 2021 final coverage cell counts it once. Exclude samples/aliases/undated.
tracked_catalog = [r for r in catalog if (r["school"], r["course"]) in tracked_courses]
canonical_catalog = [r for r in tracked_catalog
                     if r["year"].isdigit() and 2007 <= int(r["year"]) <= 2026
                     and r["exam_type"] in {"midterm", "final", "quiz", "final_B"}]
catalog_counts = Counter((r["year"], r["school"], r["course"],
                          "final" if r["exam_type"] == "final_B" else r["exam_type"])
                         for r in canonical_catalog)
assert len(canonical_catalog) == sum(int(r["located_source_count"]) for r in core_coverage)
for _r in core_coverage:
    _key = (_r["year"], _r["school"], _r["course"], _r["exam_type"])
    assert catalog_counts[_key] == int(_r["located_source_count"]), _key
extra_catalog = [r for r in catalog if (r["school"], r["course"]) not in tracked_courses]
assert len(extra_catalog) == 9, "extra named courses tracked separately from core grid"
assert sum(r["school"] == "PKU" and r["course"] == "高等数学A" for r in catalog) == 2
assert sum(r["school"] == "PKU" and r["course"] == "高等数学A下" for r in catalog) == 1
assert sum(r["school"] == "PKU" and r["course"] == "高等数学A上" for r in catalog) == 1
assert sum(r["school"] == "THU" and r["course"] == "微积分(课程型别未核)" for r in catalog) == 1
_hcb2008 = [r for r in catalog if r["school"] == "THU" and
            r["year"] == "2008" and r["course"] == "高等微积分B" and
            r["exam_type"] == "final"]
assert len(_hcb2008) == 1 and _hcb2008[0]["variant"] == "A_scanned_18_subparts_complete_reference_copy"
assert "official_original_unverified" in _hcb2008[0]["status"]
assert r"\label{paper:thu2008-hcbfinal-A-scanned}" in tex
assert r"\label{paper:thu2013-a1final-sample}" in tex
assert sum(r["school"] == "THU" and r["course"] == "微积分A1" and r["variant"] == "not_official_exam" for r in catalog) == 1
assert all(r["coverage_status"] and r["coverage_status"] != "official_university_original_certified" for r in coverage)
assert all("university_original_certified" not in r["coverage_status"] for r in coverage)

assert len(practice) >= 114, "original practice items dropped"
assert len({r["record_id"] for r in practice}) == len(practice)
counts = Counter(r["practice_exam_type"] for r in practice)
assert counts["midterm"] >= 46 and counts["final"] >= 49 and counts["quiz"] >= 19
by_id = {r["record_id"]: r for r in items}
assert len(by_id) == len(items)
for p in practice:
    rec = by_id[p["record_id"]]
    assert rec["source_id"] == p["source_id"]
    assert rec["source_status"] == "original_training_not_university_exam"
    assert rec["practice_exam_type"] == p["practice_exam_type"]
    assert rec["official_exam"] is False
    assert rec["chapter"] == p["chapter"]

body = tex.split(r"\begin{document}", 1)[1].split(r"\end{document}", 1)[0]
topic = body.split(r"\part{专题习题与证明}", 1)[1].split(r"\part{历年试卷", 1)[0]
papers = body.split(r"\part{历年试卷", 1)[1].split(r"\part{查卷说明", 1)[0]
assert len(re.findall(r"\chapter\{", topic)) == 13, "topic chapter count"
qn = len(re.findall(r"\begin\{taskbox\}|\problem\{HW", topic))
an = len(re.findall(r"\ans\b|\solution\b", topic))
assert qn == an == len(items) == 1500, (qn, an, len(items))
paper_chapters = len(re.findall(r"\chapter\{", papers))
paper_boxes = len(re.findall(r"\begin\{paperbox\}", papers))
# Nine supplementary exam chapters appear after the reference-part marker.
# Count them separately instead of silently omitting their 116 worked parts.
assert (paper_chapters, paper_boxes) == (68, 1415), (paper_chapters, paper_boxes)
all_exam_body = body.split(r"\part{历年试卷", 1)[1]
all_paper_chapters = len(re.findall(r"\chapter\{", all_exam_body))
all_paper_boxes = len(re.findall(r"\begin\{paperbox\}", all_exam_body))
assert (all_paper_chapters, all_paper_boxes) == (77, 1531), (all_paper_chapters, all_paper_boxes)
# 36 previously imported answers use explicit bold '解/证明' instead of the \ans macro.
assert len(re.findall(r"\\ans\b", all_exam_body)) == 1495
assert len(re.findall(r"\\noindent\\textbf\{解\}", all_exam_body)) == 34
assert len(re.findall(r"\\noindent\\textbf\{证明\}", all_exam_body)) == 2
# Every one of the 1531 paper boxes must have a following answer before the next box.
_paper_positions = [m.start() for m in re.finditer(r"\\begin\{paperbox\}", all_exam_body)]
for _idx, _start in enumerate(_paper_positions):
    _end = all_exam_body.find(r"\end{paperbox}", _start)
    assert _end >= 0
    _next = _paper_positions[_idx+1] if _idx+1 < len(_paper_positions) else len(all_exam_body)
    _between = all_exam_body[_end+len(r"\end{paperbox}"):_next]
    assert re.search(r"\\ans\b|\\noindent\\textbf\{(?:解|证明)\}", _between), _idx
assert len(re.findall(r"\chapter\{", body)) == 90
undated_path = EXAMS / "undated_source_exams.csv"
assert undated_path.exists(), "Undated source evidence table is missing"
with undated_path.open(encoding="utf-8-sig", newline="") as fh:
    undated_sources = list(csv.DictReader(fh))
assert len(undated_sources) == 1 and undated_sources[0]["exam_year"] == "unknown"
assert undated_sources[0]["source_url"].endswith("paperid=2216")
assert undated_sources[0]["original_exam_verified"] == "false"
assert r"\label{paper:thu-a1final-kmath2216-undated}" in tex

sample_sources = rows("sample_exam_sources.csv")
assert len(sample_sources) == 1
assert sample_sources[0]["source_kind"] == "exam_sample_not_actual_exam"
assert sample_sources[0]["counts_in_exam_coverage"] == "false"
assert sample_sources[0]["source_url"].endswith(".pdf")
assert r"\label{paper:thu-va1-midterm-sample-2019mirror}" in tex

_va2_2020 = [r for r in catalog if r["school"] == "THU" and r["year"] == "2020"
            and r["course"] == "微积分A2" and r["exam_type"] == "final"]
assert len(_va2_2020) == 1
assert _va2_2020[0]["variant"] == "unlabeled_exam_variant"
assert _va2_2020[0]["source_host"] == "third_party_mirror_of_school_header_paper"
assert r"\label{paper:thu2020-va2final-unlabeled}" in tex

_pkuD2023 = [r for r in catalog if r["school"] == "PKU" and r["year"] == "2023"
             and r["course"] == "高等数学D" and r["exam_type"] == "midterm"]
assert len(_pkuD2023) == 1
assert _pkuD2023[0]["url"] == "https://fengxuanrui.github.io/assets/MidtermExam-Calculus2023.pdf"
assert _pkuD2023[0]["status"] == "course_staff_pdf_6_major_17_worked_parts_in_book"
assert r"\label{paper:pku2023-amd-midterm-staffpdf}" in tex

_pkuD2024 = [r for r in catalog if r["school"] == "PKU" and r["year"] == "2024"
             and r["course"] == "高等数学D" and r["exam_type"] == "midterm"]
assert len(_pkuD2024) == 1
assert _pkuD2024[0]["url"] == "https://fengxuanrui.github.io/assets/MidtermExam-Calculus2024.pdf"
assert _pkuD2024[0]["status"] == "course_staff_pdf_6_major_28_worked_parts_in_book"
assert r"\label{paper:pku2024-amd-midterm-staffpdf}" in tex

print(json.dumps({
    "metadata_problems": len(items),
    "paper_chapters_all_exam_parts": all_paper_chapters,
    "paper_chapters_before_reference_part": paper_chapters,
    "sample_chapters": 2,
    "complete_or_previously_collated_exam_chapters": 51,
    "additional_scanned_reference_copy_chapters": 1,
    "collated_exam_chapters_not_counting_sample": 51,
    "worked_paper_parts": all_paper_boxes,
    "worked_paper_parts_before_reference_part": paper_boxes,
    "tex_problems": qn,
    "tex_solutions": an,
    "historical_source_records": len(catalog),
    "coverage_grid_core": len(core_coverage),
    "coverage_additional_named_course_rows": len(extra_coverage),
    "original_practice": len(practice),
    "practice_by_type": dict(counts),
    "mathematics_review": "not performed by this script",
    "pdf_compilation": "not performed by this script"
}, ensure_ascii=False, indent=2))


# Explicit provenance guard: two checked folk-anthology papers are not university originals.
for _year in ("2013", "2016"):
    _catalog = [r for r in catalog if r["school"] == "THU" and r["year"] == _year and r["course"] == "微积分A1" and r["exam_type"] == "final" and not r["variant"]]
    _cover = [r for r in coverage if r["school"] == "THU" and r["year"] == _year and r["course"] == "微积分A1" and r["exam_type"] == "final"]
    assert len(_catalog) == len(_cover) == 1
    assert _catalog[0]["source_host"] == "third_party_folk_compilation"
    assert _catalog[0]["status"].startswith("third_party_folk_anthology_21_parts")
    assert _cover[0]["coverage_status"] == "indexed_third_party_folk_anthology_original_unverified"
