#!/usr/bin/env python3
"""QA40 structural source SHA, snapshot, ID and round guard; NOT a math proof or PDF build."""
from pathlib import Path
import json,re,hashlib
root=Path(__file__).resolve().parents[1]
meta=root/"meta"
data=json.loads((meta/"qa40_100_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
snap=json.loads((meta/"qa40_100_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
paths={10:"qa10_12_rounds_slotwise_recheck_2026-10-30.json",11:"qa11_third_pass_13_more_checks_2026-10-30.json",12:"qa12_third_pass_44_checks_2026-10-30.json",13:"qa13_third_pass_48_checks_2026-10-30.json",14:"qa14_third_pass_48_checks_2026-10-30.json",15:"qa15_third_pass_48_checks_2026-10-30.json"}
for n in range(16,36):
    size=100 if n in (16,17,18,19,21) else 48 if n in (20,23) else 24
    paths[n]=f"qa{n}_{size}_strict_math_checks_2026-10-30.json"
for n in (36,37,38):
    paths[n]=f"qa{n}_24_strict_math_checks_2026-10-31.json"
paths[39]="qa39_100_strict_math_checks_2026-10-31.json"
historic=[]
for n,p in paths.items():
    ledger=json.loads((meta/p).read_text(encoding="utf-8"))
    historic.extend(x["slot"] for x in ledger["checks"])
assert len(historic)==1306 and len(set(historic))==1295
assert len(historic)-len(set(historic))==11
new=[x["slot"] for x in data["checks"]]
assert len(new)==len(set(new))==len(snap["pairs"])==100
assert not (set(new)&set(historic))
assert len(set(new)|set(historic))==1395
assert data["pending_math_recheck"]==3031-1395
assert sum(x.startswith("T") for x in new)==50
assert sum(x.startswith("E") for x in new)==50
for r in range(1,13):
    rows=[x for x in data["checks"] if x["round"]==r]
    count=5 if r<=2 else 4
    assert sum(x["slot"].startswith("T") for x in rows)==count
    assert sum(x["slot"].startswith("E") for x in rows)==count
    for x in rows:
        n=int(x["slot"][1:])
        proper=(n-1)//125+1 if x["slot"][0]=="T" else ((n-1)//128+1 if n<=896 else 7+(n-897)//127+1)
        assert proper==r,(x["slot"],r,proper)
names=["01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex"]
for i,name in enumerate(names):
    raw=(root/"book"/name).read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    assert blob==data["source_git_blob_sha"][name]
    tex=raw.decode("utf-8")
    if i<2:
        nq=tex.count(r"\problem{")+tex.count(r"\begin{taskbox}{")
        na=len(re.findall(r"\\(?:ans|solution)\b",tex))
    else:
        nq=tex.count(r"\begin{paperbox}{")
        na=len(re.findall(r"\\ans\b",tex))
    assert nq==na==[808,692,1273,258][i],(name,nq,na)
    for pair in snap["pairs"]:
        if pair["source_file"]==name:
            assert pair["source_git_blob_sha"]==blob
            assert pair["question_tex"] in tex
            assert pair["archived_answer_tex"] in tex
assert [(x["slot"],x["source_index"]) for x in data["checks"]]==[(x["slot"],x["source_index"]) for x in snap["pairs"]]
assert all(x["question_examined"] and x["archived_answer_examined"] and x["domain_and_hypotheses_checked"] for x in data["checks"])
print("QA40 structural checks passed: 100 unique new reviewed slots, cumulative 1395/3031.")
print("This does NOT establish mathematical proofs or successful XeLaTeX/PDF compilation.")
