#!/usr/bin/env python3
"""QA19 structural and provenance check. Does NOT prove mathematical correctness."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]
def load(f): return json.loads((ROOT/"meta"/f).read_text(encoding="utf-8"))
names=[
 "qa10_12_rounds_slotwise_recheck_2026-10-30.json",
 "qa11_third_pass_13_more_checks_2026-10-30.json",
 "qa12_third_pass_44_checks_2026-10-30.json",
 "qa13_third_pass_48_checks_2026-10-30.json",
 "qa14_third_pass_48_checks_2026-10-30.json",
 "qa15_third_pass_48_checks_2026-10-30.json",
 "qa16_100_strict_math_checks_2026-10-30.json",
 "qa17_100_strict_math_checks_2026-10-30.json",
 "qa18_100_strict_math_checks_2026-10-30.json"]
old=[x["slot"] for n in names for x in load(n)["checks"]]
q=load("qa19_100_strict_math_checks_2026-10-30.json")
s=load("qa19_100_problem_solution_source_snapshot_2026-10-30.json")
new=[x["slot"] for x in q["checks"]]
assert len(old)==len(set(old))==526
assert len(new)==len(set(new))==100
assert not set(old)&set(new)
assert q["third_pass_before"]==526 and q["third_pass_cumulative"]==626
assert q["archive_slot_count"]==3031 and q["pending_math_recheck"]==2405
assert q["topic_slots_checked"]==q["exam_slots_checked"]==50
snap={x["slot"]:x for x in s["pairs"]}
assert s["count"]==len(snap)==100 and set(snap)==set(new)
for i in range(1,13):
    a=[x for x in q["checks"] if x["round"]==i]
    n=10 if i in(1,12) else 8
    assert len(a)==n and sum(x["slot"].startswith("T") for x in a)==n//2
    assert sum(x["slot"].startswith("E") for x in a)==n//2
assert [x["slot"] for x in q["checks"] if x["math_status"]=="verified_with_inherited_context"]==["E0876"]
for x in q["checks"]:
    y=snap[x["slot"]]
    assert x["source_file"]==y["source_file"] and x["round"]==y["round"]
    assert x["question_examined"] is True and x["archived_solution_examined"] is True
    assert x["original_exam_pdf_reopened"] is False
    assert len(x["independent_math_basis"])>=20
    assert len(y["question_tex"])>30 and len(y["archived_answer_excerpt_tex"])>20
assert s["original_tex_blob_sha"]==q["source_git_blob_sha"]
for f,sha in q["source_git_blob_sha"].items():
    b=(ROOT/"book"/f).read_bytes()
    actual=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
    assert sha==actual,(f,actual,sha)
proof=(ROOT/q["proof_report"]).read_text(encoding="utf-8")
ids=re.findall(r"^### ([TE]\d{4})$",proof,re.M)
assert len(ids)==len(set(ids))==100 and set(ids)==set(new)
index=(ROOT/"docs/qa19_100_strict_math_review_index_2026-10-30.md").read_text(encoding="utf-8")
assert "626 / 3031" in index and "2405" in index
assert q["question_boxes_added"]==0 and q["tex_source_changed"] is False
assert q["tex_compilation_confirmed"] is False
print("PASS QA19: 100 source anchored checks; 626/3031 cumulative. Mathematics not machine proved.")
