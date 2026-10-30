#!/usr/bin/env python3
"""QA18 source and ledger integrity checks. These do not prove mathematics."""
from pathlib import Path
import json,hashlib,re
R=Path(__file__).resolve().parents[1]
def load(s): return json.loads((R/"meta"/s).read_text(encoding="utf8"))
names=[
"qa10_12_rounds_slotwise_recheck_2026-10-30.json",
"qa11_third_pass_13_more_checks_2026-10-30.json",
"qa12_third_pass_44_checks_2026-10-30.json",
"qa13_third_pass_48_checks_2026-10-30.json",
"qa14_third_pass_48_checks_2026-10-30.json",
"qa15_third_pass_48_checks_2026-10-30.json",
"qa16_100_strict_math_checks_2026-10-30.json",
"qa17_100_strict_math_checks_2026-10-30.json"]
old=[x["slot"] for n in names for x in load(n)["checks"]]
q=load("qa18_100_strict_math_checks_2026-10-30.json")
s=load("qa18_100_problem_solution_source_snapshot_2026-10-30.json")
new=[x["slot"] for x in q["checks"]]
assert len(old)==len(set(old))==426
assert len(new)==len(set(new))==100
assert not set(old)&set(new)
assert q["archive_slot_count"]==3031
assert q["third_pass_before"]==426 and q["third_pass_cumulative"]==526
assert q["pending_math_recheck"]==2505 and q["math_rechecks_this_batch"]==100
a={x["slot"]:x for x in s["pairs"]}
assert s["count"]==len(a)==100 and set(a)==set(new)
for i in range(1,13):
    rows=[x for x in q["checks"] if x["round"]==i]
    n=10 if i in (1,12) else 8
    assert len(rows)==n and sum(x["slot"].startswith("T") for x in rows)==n//2
    assert sum(x["slot"].startswith("E") for x in rows)==n//2
for x in q["checks"]:
    y=a[x["slot"]]
    assert x["source_file"]==y["source_file"] and x["round"]==y["round"]
    assert x["question_examined"] and x["archived_solution_examined"]
    assert x["original_exam_pdf_reopened"] is False
    assert len(x["independent_math_basis"])>=20
    assert len(y["question_tex"])>30 and len(y["archived_answer_excerpt_tex"])>20
assert s["original_tex_blob_sha"]==q["source_git_blob_sha"]
for name,sha in q["source_git_blob_sha"].items():
    data=(R/"book"/name).read_bytes()
    got=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert got==sha, (name,got,sha)
proof=(R/q["proof_report"]).read_text(encoding="utf8")
ids=re.findall(r"^### ([TE]\d{4})$",proof,re.M)
assert len(ids)==len(set(ids))==100 and set(ids)==set(new)
index=(R/"docs/qa18_100_strict_math_review_index_2026-10-30.md").read_text(encoding="utf8")
assert "526 / 3031" in index and "2505" in index
assert q["question_boxes_added"]==0 and q["tex_source_changed"] is False
assert q["tex_compilation_confirmed"] is False
print("PASS QA18 ledger/hash/100-QA pairing, 526/3031; mathematics not machine-proven.")
