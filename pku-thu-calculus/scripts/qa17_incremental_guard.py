#!/usr/bin/env python3
"""QA17 machine-verifiable ledger and provenance only; NOT a mathematics prover."""
from pathlib import Path
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
def load(name):
    return json.loads((ROOT/"meta"/name).read_text(encoding="utf-8"))

historical=[
    load("qa10_12_rounds_slotwise_recheck_2026-10-30.json"),
    load("qa11_third_pass_13_more_checks_2026-10-30.json"),
    load("qa12_third_pass_44_checks_2026-10-30.json"),
    load("qa13_third_pass_48_checks_2026-10-30.json"),
    load("qa14_third_pass_48_checks_2026-10-30.json"),
    load("qa15_third_pass_48_checks_2026-10-30.json"),
    load("qa16_100_strict_math_checks_2026-10-30.json"),
]
q2=load("qa_second_pass_12_rounds_2026-10-30.json")
qa17=load("qa17_100_strict_math_checks_2026-10-30.json")
snapshot=load("qa17_100_problem_solution_source_snapshot_2026-10-30.json")
assert [len(batch["checks"]) for batch in historical]==[25,13,44,48,48,48,100]
previous=[item["slot"] for batch in historical for item in batch["checks"]]
fresh=[item["slot"] for item in qa17["checks"]]
assert len(previous)==len(set(previous))==qa17["third_pass_before"]==326
assert len(fresh)==len(set(fresh))==qa17["math_rechecks_this_batch"]==100
assert not set(previous).intersection(fresh)
assert len(set(previous+fresh))==qa17["third_pass_cumulative"]==426
assert qa17["archive_slot_count"]==3031
assert qa17["pending_math_recheck"]==3031-426==2605
assert qa17["topic_slots_checked"]==50
assert qa17["exam_slots_checked"]==50
assert snapshot["count"]==100 and len(snapshot["pairs"])==100
assert {p["slot"] for p in snapshot["pairs"]}==set(fresh)
assert qa17["source_git_blob_sha"]==snapshot["original_tex_blob_sha"]
old_meta={item["slot"]:item for item in historical[0]["slots"]}
second_pass={item["slot"]:item for item in q2["entries"]}
snapshot_meta={item["slot"]:item for item in snapshot["pairs"]}
types={"verified_against_archive_solution":0,
       "verified_with_inherited_context":0,
       "verified_with_domain_qualification":0}
for round_id in range(1,13):
    rows=[r for r in qa17["checks"] if r["round"]==round_id]
    count=10 if round_id in (1,12) else 8
    assert len(rows)==count
    assert sum(r["slot"].startswith("T") for r in rows)==count//2
    assert sum(r["slot"].startswith("E") for r in rows)==count//2
for r in qa17["checks"]:
    slot=r["slot"]
    assert r["round"]==old_meta[slot]["round"]
    assert r["source_file"]==old_meta[slot]["source_file"]==snapshot_meta[slot]["source_file"]
    assert r["source_origin_class"]==second_pass[slot]["origin_class"]
    assert second_pass[slot]["math_status"]==r["prior_second_pass_status"]=="pass"
    assert r["source_anchor"]==snapshot_meta[slot].get("source_anchor")
    assert r["question_examined"] is True
    assert r["archived_solution_examined"] is True
    assert r["original_exam_pdf_reopened"] is False
    assert len(r["independent_math_basis"])>40
    assert len(snapshot_meta[slot]["question_tex"])>20
    assert len(snapshot_meta[slot]["archived_answer_excerpt_tex"])>20
    assert r["math_status"] in types
    types[r["math_status"]]+=1
assert types=={"verified_against_archive_solution":94,
               "verified_with_inherited_context":4,
               "verified_with_domain_qualification":2}
assert set(qa17["context_slots"])=={"E0400","T0608","E0881","T1202"}
assert set(qa17["domain_slots"])=={"E0112","E1434"}
for fname,sha in qa17["source_git_blob_sha"].items():
    data=(ROOT/"book"/fname).read_bytes()
    actual=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert actual==sha,(fname,sha,actual)
seen=[]
for path in qa17["proof_reports"]:
    content=(ROOT/path).read_text(encoding="utf-8")
    seen.extend(re.findall(r"^### ([TE]\d{4})\s*$",content,re.M))
assert len(seen)==len(set(seen))==100
assert set(seen)==set(fresh)
index=(ROOT/"docs"/"qa17_100_strict_math_review_index_2026-10-30.md").read_text(encoding="utf-8")
assert "426/3031" in index and "2605" in index
assert qa17["question_boxes_added"]==0
assert qa17["original_source_pdf_pages_reopened"]==0
assert qa17["tex_source_changed"] is False
assert qa17["tex_compilation_confirmed"] is False
print("PASS QA17: 100 reviewed Q&A slots, no recheck overlap; 426/3031 cumulatively, 2605 pending.")
