#!/usr/bin/env python3
"""QA30 guard: structural/ID checks only, NOT mathematics, school-PDF certification or PDF compilation."""
import hashlib,json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
names=["01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex"]
expected=[808,692,1273,258]
ledger=json.loads((root/"meta/qa30_24_strict_math_checks_2026-10-30.json").read_text(encoding="utf-8"))
snap=json.loads((root/"meta/qa30_24_full_question_answer_snapshot_2026-10-30.json").read_text(encoding="utf-8"))
ids=[x["slot"] for x in ledger["checks"]]
assert len(ids)==len(set(ids))==len(snap["pairs"])==24
assert sum(x.startswith("T") for x in ids)==12
assert sum(x.startswith("E") for x in ids)==12
assert ledger["third_pass_cumulative"]==1013 and ledger["pending_math_recheck"]==2018
assert len(ledger["per_round_distribution"])==12
assert all(len(v)==2 for v in ledger["per_round_distribution"].values())
for i,n in enumerate(names):
    data=(root/"book"/n).read_bytes()
    txt=data.decode("utf-8")
    blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert blob==ledger["source_git_blob_sha_after"][n]
    q=len(re.findall(r"\\problem\{|\\begin\{taskbox\}",txt)) if i<2 else txt.count(r"\begin{paperbox}")
    a=len(re.findall(r"\\ans\b|\\solution\b",txt))
    assert (q,a)==(expected[i],expected[i]),(n,q,a)
history=[]
for n in range(10,30):
    ps=[p for p in sorted((root/"meta").glob(f"qa{n}_*.json")) if "snapshot" not in p.name]
    assert len(ps)==1,(n,ps)
    o=json.loads(ps[0].read_text(encoding="utf-8"))
    rows=o.get("checks",o.get("entries",o.get("items",o.get("reviewed_slots",o.get("reviews",[])))))
    history.extend(x if isinstance(x,str) else x.get("slot",x.get("id",x.get("problem_id"))) for x in rows)
assert len(history)==990 and len(set(history))==989
assert sorted(x for x in set(history) if history.count(x)>1)==["T1188"]
assert set(history).isdisjoint(ids)
assert [x["slot"] for x in snap["pairs"]]==ids
print("QA30 structural counts, blob SHA, 12 rounds, history dedup: PASS")
print("Not a mathematical proof, school original PDF verification or XeLaTeX compilation.")
