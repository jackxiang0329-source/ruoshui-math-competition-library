#!/usr/bin/env python3
"""QA41 independent replayable structural/source SHA/ID guard.
This validates files and counts, NOT mathematics, university source PDFs, or PDF compilation.
"""
from pathlib import Path
import json, hashlib, re
root=Path(__file__).resolve().parents[1]
meta=root/"meta"
ledger=json.loads((meta/"qa41_100_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
snap=json.loads((meta/"qa41_100_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
paths={10:"qa10_12_rounds_slotwise_recheck_2026-10-30.json",11:"qa11_third_pass_13_more_checks_2026-10-30.json",12:"qa12_third_pass_44_checks_2026-10-30.json",13:"qa13_third_pass_48_checks_2026-10-30.json",14:"qa14_third_pass_48_checks_2026-10-30.json",15:"qa15_third_pass_48_checks_2026-10-30.json"}
for n in range(16,36):
    number=100 if n in (16,17,18,19,21) else 48 if n in (20,23) else 24
    paths[n]=f"qa{n}_{number}_strict_math_checks_2026-10-30.json"
for n in (36,37,38):
    paths[n]=f"qa{n}_24_strict_math_checks_2026-10-31.json"
for n in (39,40):
    paths[n]=f"qa{n}_100_strict_math_checks_2026-10-31.json"
historical=[]
for qa,path in paths.items():
    data=json.loads((meta/path).read_text(encoding="utf-8"))
    historical += [check["slot"] for check in data["checks"]]
assert len(historical)==1406 and len(set(historical))==1395
assert len(historical)-len(set(historical))==11
new=[c["slot"] for c in ledger["checks"]]
assert len(new)==len(set(new))==len(snap["pairs"])==100
assert set(new).isdisjoint(set(historical))
assert len(set(new)|set(historical))==1495
assert ledger["pending_math_recheck"]==3031-1495
assert sum(x.startswith("T") for x in new)==50
assert sum(x.startswith("E") for x in new)==50
for r in range(1,13):
    group=[x for x in ledger["checks"] if x["round"]==r]
    need=5 if r<=2 else 4
    assert sum(x["slot"].startswith("T") for x in group)==need
    assert sum(x["slot"].startswith("E") for x in group)==need
    for check in group:
        n=int(check["slot"][1:])
        expected=(n-1)//125+1 if check["slot"][0]=="T" else ((n-1)//128+1 if n<=896 else 7+(n-897)//127+1)
        assert expected==r,(check["slot"],r,expected)
names=["01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex"]
for i,name in enumerate(names):
    src=(root/"book"/name).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(src)).encode()+b"\0"+src).hexdigest()
    assert sha==ledger["source_git_blob_sha"][name],(name,sha)
    text=src.decode("utf-8")
    if i<2:
        q=text.count(r"\problem{")+text.count(r"\begin{taskbox}{")
        a=len(re.findall(r"\\(?:ans|solution)\b",text))
    else:
        q=text.count(r"\begin{paperbox}{")
        a=len(re.findall(r"\\ans\b",text))
    assert q==a==[808,692,1273,258][i],(name,q,a)
    for p in snap["pairs"]:
        if p["source_file"]==name:
            assert p["source_git_blob_sha"]==sha
            assert p["question_tex"] in text
            assert p["archived_answer_tex"] in text
assert [(x["slot"],x["source_index"]) for x in ledger["checks"]]==[(x["slot"],x["source_index"]) for x in snap["pairs"]]
assert all(x["question_examined"] and x["archived_answer_examined"] and x["domain_and_hypotheses_checked"] for x in ledger["checks"])
print("QA41 structural source + ID replay PASS: 100 newly unique, cumulative 1495/3031")
print("Not mathematical proof, not university PDF verification, not full-book PDF compilation.")
