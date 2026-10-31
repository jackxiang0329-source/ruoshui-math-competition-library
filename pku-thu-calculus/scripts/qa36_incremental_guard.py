#!/usr/bin/env python3
"""QA36 source-blob and structural/ID consistency guard. Not a math proof or PDF build."""
import json, re, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
META=ROOT/"meta"
d=json.loads((META/"qa36_24_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
s=json.loads((META/"qa36_24_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
paths={10:"qa10_12_rounds_slotwise_recheck_2026-10-30.json",11:"qa11_third_pass_13_more_checks_2026-10-30.json",12:"qa12_third_pass_44_checks_2026-10-30.json",13:"qa13_third_pass_48_checks_2026-10-30.json",14:"qa14_third_pass_48_checks_2026-10-30.json",15:"qa15_third_pass_48_checks_2026-10-30.json"}
for i in range(16,36):
    size=100 if i in [16,17,18,19,21] else 48 if i in [20,23] else 24
    paths[i]=f"qa{i}_{size}_strict_math_checks_2026-10-30.json"
history=[]
for i,p in paths.items():
    j=json.loads((META/p).read_text(encoding="utf-8"))
    history.extend(x["slot"] for x in j["checks"])
assert len(history)==1134 and len(set(history))==1123
assert set(x["slot"] for x in d["checks"]).isdisjoint(set(history))
assert len(d["checks"])==len(s["pairs"])==24
assert len({x["slot"] for x in d["checks"]})==24
assert len(set(history)|{x["slot"] for x in d["checks"]})==1147
for i in range(1,13):
    z=[x["slot"] for x in d["checks"] if x["round"]==i]
    assert len(z)==2 and {k[0] for k in z}=={"T","E"}
names=["01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex"]
for i,n in enumerate(names):
    raw=(ROOT/"book"/n).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\\0"+raw).hexdigest()
    assert sha==d["source_git_blob_sha"][n],(n,sha)
    t=raw.decode("utf-8")
    if i<2:
        nq=t.count(r"\problem{")+t.count(r"\begin{taskbox}{")
        na=len(re.findall(r"\\(?:solution|ans)\b",t))
    else:
        nq=t.count(r"\begin{paperbox}{")
        na=len(re.findall(r"\\ans\b",t))
    assert nq==na==[808,692,1273,258][i],(n,nq,na)
    for p in s["pairs"]:
        if p["source_file"]==n:
            assert p["question_tex"] in t and p["archived_answer_tex"] in t
            assert p["source_git_blob_sha"]==sha
assert [(x["slot"],x["source_index"]) for x in d["checks"]]==[(x["slot"],x["source_index"]) for x in s["pairs"]]
print("QA36 STRUCTURAL PASS: 24 unique new slots, 1147/3031 correct aggregate. Does not prove math or PDF compile.")
