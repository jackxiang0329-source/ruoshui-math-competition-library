#!/usr/bin/env python3
"""QA27 structural/ID/SHA guard. NOT an independent mathematical proof or PDF certification."""
from pathlib import Path
import json, hashlib, re
R=Path(__file__).resolve().parents[1]
H=["qa10_12_rounds_slotwise_recheck_2026-10-30.json","qa11_third_pass_13_more_checks_2026-10-30.json","qa12_third_pass_44_checks_2026-10-30.json","qa13_third_pass_48_checks_2026-10-30.json","qa14_third_pass_48_checks_2026-10-30.json","qa15_third_pass_48_checks_2026-10-30.json","qa16_100_strict_math_checks_2026-10-30.json","qa17_100_strict_math_checks_2026-10-30.json","qa18_100_strict_math_checks_2026-10-30.json","qa19_100_strict_math_checks_2026-10-30.json","qa20_48_strict_math_checks_2026-10-30.json","qa21_100_strict_math_checks_2026-10-30.json","qa22_24_strict_math_checks_2026-10-30.json","qa23_48_strict_math_checks_2026-10-30.json","qa24_24_strict_math_checks_2026-10-30.json","qa25_24_strict_math_checks_2026-10-30.json","qa26_24_strict_math_checks_2026-10-30.json"]
records=[(n,c["slot"]) for n in H for c in json.loads((R/"meta"/n).read_text(encoding="utf-8"))["checks"]]
seen={}; duplicates=[]
for n,s in records:
    if s in seen: duplicates.append((s,seen[s],n))
    else: seen[s]=n
assert len(records)==918 and len(seen)==917, (len(records),len(seen))
assert duplicates==[("T1188","qa16_100_strict_math_checks_2026-10-30.json","qa24_24_strict_math_checks_2026-10-30.json")], duplicates
q=json.loads((R/"meta/qa27_24_strict_math_checks_2026-10-30.json").read_text(encoding="utf-8"))
snapshot=json.loads((R/"meta/qa27_24_full_question_answer_snapshot_2026-10-30.json").read_text(encoding="utf-8"))
ids=[c["slot"] for c in q["checks"]]
assert len(ids)==len(set(ids))==24 and not set(ids)&set(seen)
assert q["third_pass_cumulative"]==941 and q["pending_math_recheck"]==2090
assert len(snapshot["pairs"])==24 and {p["slot"] for p in snapshot["pairs"]}==set(ids)
for n in range(1,13):
    g=[c for c in q["checks"] if c["round"]==n]
    assert len(g)==2 and sum(c["slot"].startswith("T") for c in g)==1
expected={"01-topics-foundations.tex":(808,808),"02-topics-advanced.tex":(692,692),"03-exams-historical.tex":(1273,1273),"04-exams-current.tex":(258,258)}
for f,(nq,na) in expected.items():
    b=(R/"book"/f).read_bytes(); sha=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
    assert sha==q["source_git_blob_sha"][f],(f,sha)
    t=b.decode("utf-8"); topic=f.startswith(("01-","02-"))
    nq_actual=len(re.findall(r"\\problem\{|\\begin\{taskbox\}\{",t)) if topic else len(re.findall(r"\\begin\{paperbox\}\{",t))
    na_actual=len(re.findall(r"\\solution\b|\\ans\b",t)) if topic else len(re.findall(r"\\ans\b",t))
    assert (nq_actual,na_actual)==(nq,na),(f,nq_actual,na_actual)
    for p in snapshot["pairs"]:
        if p["source_file"]==f:
            assert p["question_tex"] in t and p["archived_answer_tex"] in t,p["slot"]
print("QA27 structural/SHA PASS: 918 history records, 917 unique, 24 new unique, 941/3031")
print("NOT a mathematical proof, original school PDF certification, or XeLaTeX build check")
