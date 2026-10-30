#!/usr/bin/env python3
"""QA14 ledger assertions only; not a mathematical proof or TeX compile test."""
from pathlib import Path
import json
import hashlib
R=Path(__file__).resolve().parents[1]
def load(file):
    return json.loads((R/"meta"/file).read_text(encoding="utf-8"))
a=load("qa10_12_rounds_slotwise_recheck_2026-10-30.json")
b=load("qa11_third_pass_13_more_checks_2026-10-30.json")
c=load("qa12_third_pass_44_checks_2026-10-30.json")
d=load("qa13_third_pass_48_checks_2026-10-30.json")
e=load("qa14_third_pass_48_checks_2026-10-30.json")
prior=[x["slot"] for z in (a,b,c,d) for x in z["checks"]]
new=[x["slot"] for x in e["checks"]]
assert [len(z["checks"]) for z in (a,b,c,d,e)]==[25,13,44,48,48]
assert len(prior)==len(set(prior))==130
assert len(new)==len(set(new))==48
assert not set(prior)&set(new)
assert len(set(prior+new))==e["reviewed_total"]==178
assert e["still_pending"]==3031-178==2853
qa2=load("qa_second_pass_12_rounds_2026-10-30.json")
qa2_status={x["slot"]:x["math_status"] for x in qa2["entries"]}
for row in e["checks"]:
    expected="pass-editorial-correction" if row["slot"]=="E0732" else "pass"
    assert qa2_status[row["slot"]]==expected, (row["slot"],qa2_status[row["slot"]])
assert e["historical_qa2_status_alignment"]["E0732"]=="pass-editorial-correction"
slots={x["slot"]:x for x in a["slots"]}
for x in e["checks"]:
    assert slots[x["slot"]]["round"]==x["round"]
    assert slots[x["slot"]]["source_file"]==x["source_file"]
assert all(sum(x["round"]==i for x in e["checks"])==4 for i in range(1,13))
assert [x["slot"] for x in e["checks"] if x["mathematics_status"]=="verified_with_regular_point_condition"]==["E0732"]
assert sum(x["mathematics_status"]=="verified_against_archived_answer" for x in e["checks"])==47
for file,sha in e["book_source_git_blob_sha"].items():
    raw=(R/"book"/file).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==sha
assert e["new_questions_created"]==0 and e["original_source_pdf_reopened"]==0 and e["tex_compiled"] is False
print("PASS QA14: 48 new third-pass mathematical check slots, 178 of 3031, 2853 pending")
