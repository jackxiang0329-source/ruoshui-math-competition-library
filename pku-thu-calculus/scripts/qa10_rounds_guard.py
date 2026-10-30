#!/usr/bin/env python3
"""Check QA10's 12-round itemwise structural and explicitly limited math progress.
Not a mathematical proof verifier, not source or PDF certification.
Run from repository root: python3 pku-thu-calculus/scripts/qa10_rounds_guard.py
"""
import json
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "meta/qa10_12_rounds_slotwise_recheck_2026-10-30.json").read_text())
Q = json.loads((ROOT / "meta/qa_second_pass_12_rounds_2026-10-30.json").read_text())
assert len(D["rounds"]) == 12 and len(D["slots"]) == 3031
assert len({s["slot"] for s in D["slots"]}) == 3031
assert all(s["answer_present"] for s in D["slots"])
assert len(D["checks"]) == D["stats"]["math_rechecked_new_round"] == 25
assert sum(r["total_slots"] for r in D["rounds"]) == 3031
assert sum(r["math_independently_rechecked"] for r in D["rounds"]) == 25
assert D["full_third_pass_math_complete"] is False
for i, r in enumerate(D["rounds"],1):
    assert r["round"] == i
    a,b = r["topic_slots"]; c,e = r["exam_slots"]
    assert (b-a+1)==125 and (e-c+1)==(128 if i<=7 else 127)
    slots=[x for x in D["slots"] if x["round"]==i]
    assert len(slots)==r["total_slots"]
    assert sum(x["new_math_recheck"]!="pending" for x in slots)==r["math_independently_rechecked"]
assert Q["progress"]["reviewed_slots"]==3031
assert Q["progress"]["math_pass"]==sum(x["math_status"]=="pass" for x in Q["entries"])
assert Q["progress"]["conditional_editorial"]==sum(x["math_status"]=="pass-editorial-correction" for x in Q["entries"])
assert next(e for e in Q["entries"] if e["slot"]=="T1492")["math_status"]=="pass-editorial-correction"
for n,expected in [(0,1500),(1,1531)]:
    files=["01-topics-foundations.tex","02-topics-advanced.tex"] if n==0 else ["03-exams-historical.tex","04-exams-current.tex"]
    body="".join((ROOT/"book"/f).read_text() for f in files)
    if n==0:
        assert len(re.findall(r"\\problem\{|\\begin\{taskbox\}\{",body))==1500
        assert len(re.findall(r"\\solution\b|\\ans\b",body))==1500
    else:
        assert body.count(r"\begin{paperbox}")==1531
        assert len(re.findall(r"\\ans\b",body))==1531
assert "若 $I$ 只是任意子集" in (ROOT/"book/02-topics-advanced.tex").read_text()
print("PASS: 12 rounds / 3031 answer pairs structured, exactly 25 new math rechecks; 3006 still pending")
