#!/usr/bin/env python3
"""QA39 source/slot consistency verification; not a math proof or XeLaTeX/PDF build."""
from pathlib import Path
import json,re,hashlib
root=Path(__file__).resolve().parents[1]
meta=root/"meta"
ledger=json.loads((meta/"qa39_100_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
snap=json.loads((meta/"qa39_100_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
paths={10:"qa10_12_rounds_slotwise_recheck_2026-10-30.json",11:"qa11_third_pass_13_more_checks_2026-10-30.json",12:"qa12_third_pass_44_checks_2026-10-30.json",13:"qa13_third_pass_48_checks_2026-10-30.json",14:"qa14_third_pass_48_checks_2026-10-30.json",15:"qa15_third_pass_48_checks_2026-10-30.json"}
for n in range(16,36):
    sz=100 if n in [16,17,18,19,21] else 48 if n in [20,23] else 24
    paths[n]=f"qa{n}_{sz}_strict_math_checks_2026-10-30.json"
for n in [36,37,38]:
    paths[n]=f"qa{n}_24_strict_math_checks_2026-10-31.json"
historic=[]
for n,p in paths.items():
    data=json.loads((meta/p).read_text(encoding="utf-8"))
    historic += [x["slot"] for x in data["checks"]]
assert len(historic)==1206 and len(set(historic))==1195,(len(historic),len(set(historic)))
assert len(historic)-len(set(historic))==11
new=[c["slot"] for c in ledger["checks"]]
assert len(new)==len(set(new))==len(snap["pairs"])==100
assert set(new).isdisjoint(set(historic))
assert len(set(historic)|set(new))==1295
assert ledger["pending_math_recheck"]==3031-1295
assert sum(x.startswith("T") for x in new)==50
assert sum(x.startswith("E") for x in new)==50
for r in range(1,13):
    group=[x for x in ledger["checks"] if x["round"]==r]
    expected=5 if r<=2 else 4
    assert sum(x["slot"][0]=="T" for x in group)==expected
    assert sum(x["slot"][0]=="E" for x in group)==expected
    for x in group:
        n=int(x["slot"][1:])
        derived=(n-1)//125+1 if x["slot"][0]=="T" else ((n-1)//128+1 if n<=896 else 7+(n-897)//127+1)
        assert derived==r,(x["slot"],r,derived)
names=["01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex"]
for i,name in enumerate(names):
    raw=(root/"book"/name).read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    assert ledger["source_git_blob_sha"][name]==blob,(name,blob)
    data=raw.decode("utf-8")
    if i<2:
        nq=data.count(r"\problem{")+data.count(r"\begin{taskbox}{")
        na=len(re.findall(r"\\(?:solution|ans)\b",data))
    else:
        nq=data.count(r"\begin{paperbox}{")
        na=len(re.findall(r"\\ans\b",data))
    assert nq==na==[808,692,1273,258][i]
    for p in snap["pairs"]:
        if p["source_file"]==name:
            assert p["source_git_blob_sha"]==blob
            assert p["question_tex"] in data
            assert p["archived_answer_tex"] in data
assert [(c["slot"],c["source_index"]) for c in ledger["checks"]]==[(p["slot"],p["source_index"]) for p in snap["pairs"]]
print("QA39 structural / ID / blob / source-snapshot guard PASS for 100 slots; cumulative 1295/3031.")
print("No mathematical-proof or XeLaTeX/PDF success is implied.")
