#!/usr/bin/env python3
"""QA15 ledger integrity checks, NOT automatic mathematics verification."""
from pathlib import Path
import hashlib
import json
ROOT=Path(__file__).resolve().parents[1]
def load(filename):
    return json.loads((ROOT/"meta"/filename).read_text(encoding="utf-8"))
qa10=load("qa10_12_rounds_slotwise_recheck_2026-10-30.json")
qa11=load("qa11_third_pass_13_more_checks_2026-10-30.json")
qa12=load("qa12_third_pass_44_checks_2026-10-30.json")
qa13=load("qa13_third_pass_48_checks_2026-10-30.json")
qa14=load("qa14_third_pass_48_checks_2026-10-30.json")
qa15=load("qa15_third_pass_48_checks_2026-10-30.json")
qa2=load("qa_second_pass_12_rounds_2026-10-30.json")
old=[v["slot"] for j in (qa10,qa11,qa12,qa13,qa14) for v in j["checks"]]
new=[v["slot"] for v in qa15["checks"]]
assert len(old)==len(set(old))==qa15["third_pass_before"]==178
assert len(new)==len(set(new))==qa15["new_math_slot_checks"]==48
assert not set(old).intersection(new)
assert len(set(old+new))==qa15["third_pass_cumulative"]==226
assert qa15["total_archive_slots"]==3031
assert qa15["third_pass_pending"]==3031-226==2805
assert [len(j["checks"]) for j in (qa10,qa11,qa12,qa13,qa14)]==[25,13,44,48,48]
slot_meta={v["slot"]:v for v in qa10["slots"]}
status_meta={v["slot"]:v for v in qa2["entries"]}
for i in range(1,13):
    sample=[v for v in qa15["checks"] if v["round"]==i]
    assert len(sample)==4
    assert sum(v["slot"].startswith("T") for v in sample)==2
    assert sum(v["slot"].startswith("E") for v in sample)==2
for v in qa15["checks"]:
    key=v["slot"]
    assert v["round"]==slot_meta[key]["round"]
    assert v["source_file"]==slot_meta[key]["source_file"]
    assert v["origin_class"]==status_meta[key]["origin_class"]
    assert status_meta[key]["math_status"]=="pass"
    assert v["math_status"]=="verified_against_archived_answer"
    assert len(v["proof_basis"])>24
    assert v["source_pdf_reopened"] is False
for name, expected in qa15["canonical_source_git_blob_sha"].items():
    raw=(ROOT/"book"/name).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    assert sha==expected,(name,expected,sha)
assert qa15["new_question_boxes"]==0
assert qa15["source_pdf_pages_reopened"]==0
assert qa15["tex_compilation_verified"] is False
text=(ROOT/"docs"/"qa15_third_pass_48_checks_2026-10-30.md").read_text(encoding="utf-8")
for key in new:
    assert chr(96)+key+chr(96) in text
assert qa15["source_answer_errata_preserved"]==["E0013"]
print("PASS QA15 48 new, disjoint, 12 rounds; third-pass cumulative 226/3031; 2805 pending")
