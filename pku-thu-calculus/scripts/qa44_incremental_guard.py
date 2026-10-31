#!/usr/bin/env python3
"""QA44: structural and ID guard only. No mathematical or school-source authentication."""
from pathlib import Path
import re, json, hashlib
root=Path(__file__).resolve().parents[1]
meta=root/"meta"
L=json.loads((meta/"qa44_52_strict_math_checks_2026-10-31.json").read_text(encoding="utf8"))
S=json.loads((meta/"qa44_52_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf8"))
hist=[]
for n in range(10,44):
    if n==10: p="qa10_12_rounds_slotwise_recheck_2026-10-30.json"
    elif n==11: p="qa11_third_pass_13_more_checks_2026-10-30.json"
    elif n<=15: p=f"qa{n}_third_pass_{44 if n==12 else 48}_checks_2026-10-30.json"
    elif n<=35: p=f"qa{n}_{100 if n in (16,17,18,19,21) else 48 if n in (20,23) else 24}_strict_math_checks_2026-10-30.json"
    else: p=f"qa{n}_{48 if n==43 else 24 if n<=38 else 100}_strict_math_checks_2026-10-31.json"
    hist.extend(x["slot"] for x in json.loads((meta/p).read_text(encoding="utf8"))["checks"])
new=[x["slot"] for x in L["checks"]]
assert len(hist)==1654 and len(set(hist))==1643
assert len(new)==len(set(new))==len(S["pairs"])==52 and set(hist).isdisjoint(new)
assert len(set(hist)|set(new))==1695 and L["pending_math_recheck"]==1336
for r in range(1,13):
    for prefix in ("T","E"):
        assert sum(x["round"]==r and x["slot"].startswith(prefix) for x in L["checks"])==(3 if r<=2 else 2)
names=("01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex")
for i,name in enumerate(names):
    raw=(root/"book"/name).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    assert sha==L["source_git_blob_sha"][name],(name,sha)
    txt=raw.decode("utf8")
    nq=txt.count(r"\problem{")+txt.count(r"\begin{taskbox}{") if i<2 else txt.count(r"\begin{paperbox}{")
    na=len(re.findall(r"\\(?:solution|ans)\b" if i<2 else r"\\ans\b",txt))
    assert nq==na==(808,692,1273,258)[i],(name,nq,na)
    for x in S["pairs"]:
        if x["source_file"]==name:
            assert x["source_git_blob_sha"]==sha
            assert x["question_tex"] in txt
            assert x["archived_answer_tex"] in txt
assert [(x["slot"],x["source_index"]) for x in L["checks"]]==[(x["slot"],x["source_index"]) for x in S["pairs"]]
print("QA44 structural PASS: 52 new IDs; cumulative 1695/3031.")
print("Not actual mathematics proof, school-original PDF check, or XeLaTeX build.")
