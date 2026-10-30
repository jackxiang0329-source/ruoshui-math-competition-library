#!/usr/bin/env python3
"""QA11 third-pass cumulative guard: structural/book snapshots only.
This is NOT an automated mathematics proof, original-paper authentication, or PDF acceptance.
"""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT / "meta" / name).read_text(encoding="utf-8"))
def git_blob_sha(p):
    data = p.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

qa2=read("qa_second_pass_12_rounds_2026-10-30.json")
qa10=read("qa10_12_rounds_slotwise_recheck_2026-10-30.json")
qa11=read("qa11_third_pass_13_more_checks_2026-10-30.json")

assert len(qa2["entries"]) == 3031
assert len(qa10["slots"]) == 3031
assert len(qa10["checks"]) == 25
assert len(qa11["checks"]) == 13
assert qa11["math_rechecked_cumulative"] == 38
assert qa11["math_pending"] == 2993
assert all(s["answer_present"] for s in qa10["slots"])

a={p["slot"] for p in qa10["checks"]}
b={p["slot"] for p in qa11["checks"]}
slots={p["slot"] for p in qa10["slots"]}
assert not a.intersection(b), "overlapping fresh mathematics rechecks"
assert len(a|b) == 38 and (a|b) <= slots

assert qa2["progress"]["math_pass"] == sum(s["math_status"]=="pass" for s in qa2["entries"])
assert qa2["progress"]["conditional_editorial"] == sum(
    s["math_status"]=="pass-editorial-correction" for s in qa2["entries"])
assert qa2["progress"]["source_defects"] == sum(
    s["math_status"]=="source-defect" for s in qa2["entries"])
for slot in ("T1492", "T1465", "E0266"):
    assert next(x for x in qa2["entries"] if x["slot"]==slot)["math_status"]=="pass-editorial-correction"

snaps=qa2["snapshots"]
assert git_blob_sha(ROOT / "book/01-topics-foundations.tex") == snaps["topics_01_blob_sha"]
assert git_blob_sha(ROOT / "book/02-topics-advanced.tex") == snaps["topics_02_after_QA11_blob_sha"]
assert git_blob_sha(ROOT / "book/03-exams-historical.tex") == snaps["exam_03_after_E0003_patch_blob_sha"]

topic=(ROOT/"book/02-topics-advanced.tex").read_text(encoding="utf-8")
exam=(ROOT/"book/03-exams-historical.tex").read_text(encoding="utf-8")
assert "W(e^{-x},x)" in topic and "W(e^{-x},x)" in exam
assert "若 $I$ 只是任意子集" in topic
assert qa10["full_third_pass_math_complete"] is False
print("PASS: QA10+QA11 12-round worklist; 3031 structural pairs; 38 new math checks, 2993 pending; 3 corrected slots; book SHA guards")
