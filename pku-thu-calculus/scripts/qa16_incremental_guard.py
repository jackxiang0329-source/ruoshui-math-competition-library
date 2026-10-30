#!/usr/bin/env python3
"""QA16 100-slot provenance & math-review ledger assertions, not theorem proving."""
from pathlib import Path
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
META=ROOT/"meta"
DOCS=ROOT/"docs"

def load(name):
    return json.loads((META/name).read_text(encoding="utf-8"))

previous=[
    load("qa10_12_rounds_slotwise_recheck_2026-10-30.json"),
    load("qa11_third_pass_13_more_checks_2026-10-30.json"),
    load("qa12_third_pass_44_checks_2026-10-30.json"),
    load("qa13_third_pass_48_checks_2026-10-30.json"),
    load("qa14_third_pass_48_checks_2026-10-30.json"),
    load("qa15_third_pass_48_checks_2026-10-30.json"),
]
q2=load("qa_second_pass_12_rounds_2026-10-30.json")
qa16=load("qa16_100_strict_math_checks_2026-10-30.json")
snapshot=load("qa16_100_source_question_answer_snapshots_2026-10-30.json")
old=[e["slot"] for round_ in previous for e in round_["checks"]]
fresh=[e["slot"] for e in qa16["checks"]]
assert [len(x["checks"]) for x in previous]==[25,13,44,48,48,48]
assert len(old)==len(set(old))==qa16["prior_verified_slots"]==226
assert len(fresh)==len(set(fresh))==qa16["this_batch_checked_question_and_solution"]==100
assert not set(old).intersection(fresh)
assert len(set(old+fresh))==qa16["third_pass_cumulative_checked_slots"]==326
assert qa16["total_archived_answer_slots"]==3031
assert qa16["still_pending_slots"]==3031-326==2705
assert sum(e["slot"].startswith("T") for e in qa16["checks"])==50
assert sum(e["slot"].startswith("E") for e in qa16["checks"])==50
assert snapshot["scope"]==100 and len(snapshot["pairs"])==100
assert len({x["slot"] for x in snapshot["pairs"]})==100
assert {x["slot"] for x in snapshot["pairs"]}==set(fresh)
assert qa16["source_git_blob_sha"]==snapshot["archive_source_book_git_blob_shas"]
assert qa16["ordinary_passed_slots"]==96
assert qa16["editorially_corrected_source_answer_passed_slots"]==1
assert qa16["context_dependent_passed_slots"]==3
assert qa16["new_source_defects_discovered"]==0
assert qa16["source_answer_errata_retained"]==["E0055"]
assert set(qa16["required_inherited_context_slots"])=={"E0319","E0901","T0939"}
assert qa16["new_problem_boxes"]==0
assert qa16["original_source_pdf_pages_reopened"]==0
assert qa16["source_file_content_changed"] is False
assert qa16["pdf_compilation_verified"] is False

q10={x["slot"]:x for x in previous[0]["slots"]}
q2_status={x["slot"]:x for x in q2["entries"]}
pair={x["slot"]:x for x in snapshot["pairs"]}
types={"verified_against_archived_answer":0,
       "verified_archive_editorial_fix":0,
       "verified_with_dependency_context":0}
for group in range(1,13):
    rows=[e for e in qa16["checks"] if e["round"]==group]
    expected=10 if group in (1,12) else 8
    assert len(rows)==expected
    assert sum(e["slot"].startswith("T") for e in rows)==expected//2
    assert sum(e["slot"].startswith("E") for e in rows)==expected//2
for e in qa16["checks"]:
    key=e["slot"]
    assert q10[key]["round"]==e["round"]
    assert q10[key]["source_file"]==e["source_file"]==pair[key]["source_file"]
    assert q2_status[key]["math_status"]=="pass"
    assert e["qa2_previous_math_status"]=="pass"
    assert q2_status[key]["origin_class"]==e["origin_class"]
    assert e["problem_and_archived_solution_checked"] is True
    assert e["original_source_pdf_reopened"] is False
    assert e["source_anchor"]==pair[key].get("source_anchor")
    assert len(e["independent_proof_basis"])>40
    assert len(pair[key]["question_tex"])>20
    assert len(pair[key]["answer_excerpt_tex"])>20
    assert e["math_status"] in types
    types[e["math_status"]]+=1
assert types=={"verified_against_archived_answer":96,
               "verified_archive_editorial_fix":1,
               "verified_with_dependency_context":3}
for name,expected in qa16["source_git_blob_sha"].items():
    data=(ROOT/"book"/name).read_bytes()
    blobsha=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert blobsha==expected,(name,blobsha,expected)

proof_ids=[]
for file in qa16["independent_proof_files"]:
    contents=(ROOT/file).read_text(encoding="utf-8")
    proof_ids.extend(re.findall(r"^### ([TE]\d{4})\s*$",contents,re.M))
assert len(proof_ids)==len(set(proof_ids))==100
assert set(proof_ids)==set(fresh)
index=(DOCS/"qa16_100_strict_math_review_index_2026-10-30.md").read_text(encoding="utf-8")
assert "326 / 3031" in index and "2705" in index
print("PASS QA16: 100 math-reviewed, paired, disjoint slots; 326/3031 cumulative; 2705 pending.")
