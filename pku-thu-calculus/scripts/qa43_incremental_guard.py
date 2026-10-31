#!/usr/bin/env python3
"""QA43 structural/ID regression guard, NOT mathematical proof or provenance authentication."""
from pathlib import Path
import re, json, hashlib
root=Path(__file__).resolve().parents[1]
meta=root/"meta"
ledger=json.loads((meta/"qa43_48_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
snap=json.loads((meta/"qa43_48_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
history=[]
for n in range(10,43):
    if n==10: p="qa10_12_rounds_slotwise_recheck_2026-10-30.json"
    elif n==11: p="qa11_third_pass_13_more_checks_2026-10-30.json"
    elif n<=15: p=f"qa{n}_third_pass_{44 if n==12 else 48}_checks_2026-10-30.json"
    elif n<=35: p=f"qa{n}_{100 if n in (16,17,18,19,21) else 48 if n in (20,23) else 24}_strict_math_checks_2026-10-30.json"
    else: p=f"qa{n}_{24 if n<=38 else 100}_strict_math_checks_2026-10-31.json"
    history.extend(item["slot"] for item in json.loads((meta/p).read_text(encoding="utf-8"))["checks"])
assert len(history)==1606 and len(set(history))==1595,(len(history),len(set(history)))
new=[x["slot"] for x in ledger["checks"]]
assert len(new)==len(set(new))==len(snap["pairs"])==48
assert set(new).isdisjoint(history)
assert len(set(history)|set(new))==1643
assert ledger["pending_math_recheck"]==1388
for r in range(1,13):
    for prefix in ("T","E"):
        assert sum(x["round"]==r and x["slot"].startswith(prefix) for x in ledger["checks"])==2
names=("01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex")
for i,name in enumerate(names):
    raw=(root/"book"/name).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    assert sha==ledger["source_git_blob_sha"][name],(name,sha)
    txt=raw.decode("utf-8")
    if i<2:
        nq=txt.count(r"\problem{")+txt.count(r"\begin{taskbox}{")
        na=len(re.findall(r"\\(?:solution|ans)\b",txt))
    else:
        nq=txt.count(r"\begin{paperbox}{")
        na=len(re.findall(r"\\ans\b",txt))
    assert nq==na==(808,692,1273,258)[i],(name,nq,na)
    for x in snap["pairs"]:
        if x["source_file"]==name:
            assert x["source_git_blob_sha"]==sha
            assert x["question_tex"] in txt
            assert x["archived_answer_tex"] in txt
assert [(x["slot"],x["source_index"]) for x in ledger["checks"]]==[(x["slot"],x["source_index"]) for x in snap["pairs"]]
assert all(x["question_examined"] and x["archived_answer_examined"] and x["domain_conditions_checked"] for x in ledger["checks"])
print("QA43 structural guard PASS: 48 unique new IDs; total 1643/3031.")
print("This is not a math proof, original-university-PDF verification, or PDF compilation result.")
