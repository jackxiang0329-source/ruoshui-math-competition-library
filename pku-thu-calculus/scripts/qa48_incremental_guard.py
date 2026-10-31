#!/usr/bin/env python3
"""QA48 third-pass structural, anti-duplicate, and source-blob guard.

It does NOT validate official university exam provenance, independently prove
mathematical results, semantically deduplicate questions, or compile XeLaTeX.
"""
from pathlib import Path
import hashlib
import json
import re

root=Path(__file__).resolve().parents[1]
meta=root/"meta"
ledger=json.loads((meta/"qa48_100_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
snapshot=json.loads((meta/"qa48_100_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
selection=json.loads((meta/"qa48_100_preselection_source_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
parts=[json.loads((meta/f"qa48_independent_derivations_part0{i}_20_2026-10-31.json").read_text(encoding="utf-8")) for i in range(1,6)]
notes=[r for p in parts for r in p["records"]]

def hist_file(n):
    if n==10: return "qa10_12_rounds_slotwise_recheck_2026-10-30.json"
    if n==11: return "qa11_third_pass_13_more_checks_2026-10-30.json"
    if n<=15: return f"qa{n}_third_pass_{44 if n==12 else 48}_checks_2026-10-30.json"
    if n<=35:
        count=100 if n in (16,17,18,19,21) else 48 if n in (20,23) else 24
        return f"qa{n}_{count}_strict_math_checks_2026-10-30.json"
    count=48 if n==43 else 52 if n==44 else 24 if n<=38 else 100
    return f"qa{n}_{count}_strict_math_checks_2026-10-31.json"

history=[c["slot"] for n in range(10,48) for c in
         json.loads((meta/hist_file(n)).read_text(encoding="utf-8"))["checks"]]
assert len(history)==2006 and len(set(history))==1995
assert selection["baseline_unique"]==len(set(history))==1995
assert selection["history_total_records"]==len(history)

def index(slot):
    assert re.fullmatch(r"[TE]\d{4}",slot),slot
    v=int(slot[1:])
    assert (1<=v<=1500) if slot[0]=="T" else (1<=v<=1531)
    return (0 if slot[0]=="T" else 1500)+v-1

hexmask=selection["historical_mask_hex"]
assert len(hexmask)==758
def in_mask(slot):
    v=index(slot)
    return bool(int(hexmask[v//4],16)&(1<<(v%4)))
assert all(in_mask(s) for s in history)
assert sum((int(h,16)>>bit)&1 for h in hexmask for bit in range(4))==1995

ids=[c["slot"] for c in ledger["checks"]]
assert len(ids)==len(set(ids))==len(notes)==len(snapshot["pairs"])==len(selection["selected"])==100
assert not set(ids)&set(history)
assert not any(in_mask(slot) for slot in ids)
assert ids==[p["slot"] for p in snapshot["pairs"]]
assert ids==[p["slot"] for p in selection["selected"]]
assert ids==[p["slot"] for p in notes]
assert ledger["third_pass_cumulative"]==len(set(history)|set(ids))==2095
assert ledger["pending_math_recheck"]==3031-2095==936
assert sum(s.startswith("T") for s in ids)==50
assert sum(s.startswith("E") for s in ids)==50

for number in range(1,13):
    for prefix in ("T","E"):
        actual=sum(c["round"]==number and c["slot"].startswith(prefix) for c in ledger["checks"])
        assert actual==(5 if number<=2 else 4),(number,prefix,actual)
for c,n in zip(ledger["checks"],notes):
    assert c["independent_math_basis"]==n["independent_math_basis"]
    assert c["question_examined"] and c["archived_answer_examined"] and c["domain_conditions_checked"]
    assert c["source_index"]==int(c["slot"][1:])

names=("01-topics-foundations.tex","02-topics-advanced.tex",
       "03-exams-historical.tex","04-exams-current.tex")
for i,name in enumerate(names):
    raw=(root/"book"/name).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    assert sha==ledger["source_git_blob_sha"][name]
    txt=raw.decode("utf-8")
    if i<2:
        count=txt.count(r"\problem{")+txt.count(r"\begin{taskbox}{")
        solved=len(re.findall(r"\\(?:solution|ans)\b",txt))
    else:
        count=txt.count(r"\begin{paperbox}{")
        solved=len(re.findall(r"\\ans\b",txt))
    assert count==solved==(808,692,1273,258)[i],(name,count,solved)
    for p in snapshot["pairs"]:
        if p["source_file"]!=name: continue
        assert p["source_git_blob_sha"]==sha
        assert p["question_tex"] in txt
        assert p["archived_answer_tex"] in txt
print("QA48 STRUCTURAL PASS: +100 unique, cumulative 2095/3031, 936 pending.")
print("Not original-PDF authentication, independent proof checker, or XeLaTeX CI.")
