#!/usr/bin/env python3
"""QA12 guard: arithmetic, slot uniqueness, and editorial provenance.
This is a *structural* ledger guard; proofs and source PDFs require human review.
"""
from pathlib import Path
import json
import re
ROOT=Path(__file__).resolve().parents[1]
def load(p):
    return json.loads((ROOT/"meta"/p).read_text(encoding="utf-8"))
a=load("qa10_12_rounds_slotwise_recheck_2026-10-30.json")
b=load("qa11_third_pass_13_more_checks_2026-10-30.json")
c=load("qa12_third_pass_44_checks_2026-10-30.json")
assert len(a["checks"])==25 and len(b["checks"])==13 and len(c["checks"])==44
ids=[x["slot"] for x in a["checks"]+b["checks"]+c["checks"]]
assert len(ids)==len(set(ids))==c["math_rechecked_cumulative"]==82
assert c["math_pending"]==3031-len(ids)==2949
slots={x["slot"]:x["round"] for x in a["slots"]}
assert len(slots)==3031
assert all(slots.get(x["slot"])==x["round"] for x in c["checks"])
assert sum(x["mathematics_status"]=="corrected_conditional" for x in c["checks"])==1
assert c["conditional_editorial_slots"]==["E1511"]
cohort={f"E{i:04d}" for i in range(1511,1532)}
assert cohort-{ "E1523" } == {x["slot"] for x in c["checks"] if x["slot"] in cohort}
assert c["third_party_2025_summer_exam_cohort"]["official_authentication"] is False
exam=(ROOT/"book/04-exams-current.tex").read_text(encoding="utf-8")
assert "编者澄清（非原归档题面）" in exam
assert "F(x,y,z)=x^2+xy" in exam
assert "E1511" in (ROOT/"docs/qa12_third_pass_44_checks_2026-10-30.md").read_text(encoding="utf-8")
assert c["source_pdf_reopened"] is False and c["tex_compile_verified"] is False
print("PASS QA12: 82 independent-maths ledger entries across 12 rounds, 2949 pending; 44 new checks, E1511 provenance retained")
