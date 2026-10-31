#!/usr/bin/env python3
"""Validate curated exam source registers; never infer university certification."""
from pathlib import Path
from collections import Counter
import csv

ROOT = Path(__file__).resolve().parents[1]
EXAMS = ROOT / "exams"

def rows(filename):
    with (EXAMS / filename).open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))

def main():
    catalog = rows("catalog.csv")
    coverage = rows("coverage_2007_2026.csv")
    original = rows("original_practice_index.csv")
    required_catalog = {"school", "year", "course", "exam_type", "variant", "url", "source_host", "status"}
    required_coverage = {"year", "school", "course", "exam_type", "coverage_status"}
    assert catalog and required_catalog.issubset(catalog[0]), "invalid catalog header"
    assert coverage and required_coverage.issubset(coverage[0]), "invalid coverage header"
    assert len(catalog) >= 38, "historical exam catalog shrank unexpectedly"
    keys = [(x["school"], x["year"], x["course"], x["exam_type"], x["variant"], x["url"]) for x in catalog]
    assert len(set(keys)) == len(keys), "duplicate source catalog records"
    assert all(x["url"].startswith("https://") for x in catalog), "non-HTTPS source URL"
    assert all(x["year"] == "undated" or x["year"].isdigit() and 2005 <= int(x["year"]) <= 2026 for x in catalog), "invalid years"
    assert all(x["source_host"] != "official_university_original_certified" for x in catalog), "inaccurate official-certification claim"
    ckeys = [(x["year"], x["school"], x["course"], x["exam_type"]) for x in coverage]
    assert len(ckeys) == len(set(ckeys)), "duplicate year/course coverage cells"
    tracked = {("PKU", "数学分析I"), ("PKU", "数学分析II"), ("PKU", "高等数学D"),
               ("THU", "微积分A1"), ("THU", "微积分A2")}
    core = [x for x in coverage if (x["school"], x["course"]) in tracked]
    assert len(core) == 300, "expected 20 years x 5 courses x 3 exam types"
    assert {x["year"] for x in core} == {str(y) for y in range(2007, 2027)}
    assert {x["exam_type"] for x in core} == {"midterm", "final", "quiz"}
    assert all(x["coverage_status"] for x in core), "coverage status must not be empty"
    assert len(original) >= 100, "original-practice index unexpectedly truncated"
    assert len({x["record_id"] for x in original}) == len(original), "duplicate original-practice ID"
    for p in ("thu_github_manifest.csv", "thu_legacy_anthology_manifest.csv",
              "sample_exam_sources.csv", "undated_source_exams.csv", "leads.csv"):
        assert (EXAMS / p).is_file(), f"missing source register: {p}"
    print(f"PASS: {len(catalog)} source entries, {len(coverage)} coverage cells, "
          f"{len(original)} separately identified original exercises.")
    print("This check does NOT verify university ownership or authenticity of any document.")

if __name__ == "__main__":
    main()
