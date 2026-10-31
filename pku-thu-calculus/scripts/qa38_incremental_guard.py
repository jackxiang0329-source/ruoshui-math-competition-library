#!/usr/bin/env python3
"""QA38 historical-ID, blob and snapshot guard; NOT mathematical proof or XeLaTeX build."""
from pathlib import Path
import json, re, hashlib
root=Path(__file__).resolve().parents[1]
meta=root/"meta"
ledger=json.loads((meta/"qa38_24_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
snap=json.loads((meta/"qa38_24_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
paths={10:"qa10_12_rounds_slotwise_recheck_2026-10-30.json",11:"qa11_third_pass_13_more_checks_2026-10-30.json",12:"qa12_third_pass_44_checks_2026-10-30.json",13:"qa13_third_pass_48_checks_2026-10-30.json",14:"qa14_third_pass_48_checks_2026-10-30.json",15:"qa15_third_pass_48_checks_2026-10-30.json"}
for n in range(16,38):
    k=100 if n in (16,17,18,19,21) else 48 if n in (20,23) else 24
    day="2026-10-31" if n>=36 else "2026-10-30"
    paths[n]=f"qa{n}_{k}_strict_math_checks_{day}.json"
history=[]
for n,p in paths.items():
    history.extend(c["slot"] for c in json.loads((meta/p).read_text(encoding="utf-8"))["checks"])
assert len(history)==1182 and len(set(history))==1171
new=[c["slot"] for c in ledger["checks"]]
assert len(new)==len(set(new))==len(snap["pairs"])==24
assert not(set(new)&set(history))
assert len(set(new)|set(history))==1195
for r in range(1,13):
    xs=[x for x in ledger["checks"] if x["round"]==r]
    assert len(xs)==2 and {x["slot"][0] for x in xs}=={"T","E"}
names=["01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex"]
for i,name in enumerate(names):
    raw=(root/"book"/name).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\\0"+raw).hexdigest()
    assert sha==ledger["source_git_blob_sha"][name]
    data=raw.decode("utf-8")
    if i<2:
        nq=data.count(r"\\problem{")+data.count(r"\\begin{taskbox}{")
        na=len(re.findall(r"\\\\(?:ans|solution)\\b",data))
    else:
        nq=data.count(r"\\begin{paperbox}{")
        na=len(re.findall(r"\\\\ans\\b",data))
    assert nq==na==[808,692,1273,258][i]
    for pair in snap["pairs"]+snap["context_pairs"]:
        if pair["source_file"]==name:
            assert pair["question_tex"] in data and pair["archived_answer_tex"] in data
            assert pair["source_git_blob_sha"]==sha
assert [(c["slot"],c["source_index"]) for c in ledger["checks"]]==[(p["slot"],p["source_index"]) for p in snap["pairs"]]
assert snap["context_pairs"][0]["slot"]=="T1196"
print("QA38 structural ID/blob/source snapshot PASS; no mathematical or PDF build certification.")
