#!/usr/bin/env python3
"""QA28 structural and SHA guard only; not proof or original-PDF certification."""
from pathlib import Path
import json, hashlib, re
R=Path(__file__).resolve().parents[1]
H=["qa10_12_rounds_slotwise_recheck_2026-10-30.json","qa11_third_pass_13_more_checks_2026-10-30.json","qa12_third_pass_44_checks_2026-10-30.json","qa13_third_pass_48_checks_2026-10-30.json","qa14_third_pass_48_checks_2026-10-30.json","qa15_third_pass_48_checks_2026-10-30.json","qa16_100_strict_math_checks_2026-10-30.json","qa17_100_strict_math_checks_2026-10-30.json","qa18_100_strict_math_checks_2026-10-30.json","qa19_100_strict_math_checks_2026-10-30.json","qa20_48_strict_math_checks_2026-10-30.json","qa21_100_strict_math_checks_2026-10-30.json","qa22_24_strict_math_checks_2026-10-30.json","qa23_48_strict_math_checks_2026-10-30.json","qa24_24_strict_math_checks_2026-10-30.json","qa25_24_strict_math_checks_2026-10-30.json","qa26_24_strict_math_checks_2026-10-30.json","qa27_24_strict_math_checks_2026-10-30.json"]
records=[(n,c["slot"]) for n in H for c in json.loads((R/"meta"/n).read_text(encoding="utf-8"))["checks"]]
seen={}; duplicates=[]
for n,s in records:
    if s in seen: duplicates.append((s,seen[s],n))
    else: seen[s]=n
assert len(records)==942 and len(seen)==941,(len(records),len(seen))
assert len(duplicates)==1 and duplicates[0][0]=="T1188",duplicates
q=json.loads((R/"meta/qa28_24_strict_math_checks_2026-10-30.json").read_text(encoding="utf-8"))
snap=json.loads((R/"meta/qa28_24_full_question_answer_snapshot_2026-10-30.json").read_text(encoding="utf-8"))
ids=[c["slot"] for c in q["checks"]]
assert len(ids)==len(set(ids))==24 and not set(ids)&set(seen)
assert q["third_pass_cumulative"]==965 and q["pending_math_recheck"]==2066
assert len(snap["pairs"])==24 and {p["slot"] for p in snap["pairs"]}==set(ids)
for n in range(1,13):
    g=[c for c in q["checks"] if c["round"]==n]
    assert len(g)==2 and sum(c["slot"].startswith("T") for c in g)==1
expected={"01-topics-foundations.tex":808,"02-topics-advanced.tex":692,"03-exams-historical.tex":1273,"04-exams-current.tex":258}
for f,n in expected.items():
    b=(R/"book"/f).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(b)).encode()+bytes([0])+b).hexdigest()
    assert sha==q["source_git_blob_sha"][f],(f,sha)
    t=b.decode("utf-8")
    nq=len(re.findall(r"\\problem\\{|\\begin\\{taskbox\\}\\{",t)) if f.startswith(("01-","02-")) else len(re.findall(r"\\begin\\{paperbox\\}\\{",t))
    na=len(re.findall(r"\\solution\\b|\\ans\\b",t)) if f.startswith(("01-","02-")) else len(re.findall(r"\\ans\\b",t))
    assert (nq,na)==(n,n),(f,nq,na)
    for p in snap["pairs"]:
        if p["source_file"]==f:
            assert p["question_tex"] in t and p["archived_answer_tex"] in t,p["slot"]
print("QA28 structural/SHA PASS: 942 history records, 941 unique, 24 new, 965/3031")
print("NOT independent mathematical proof, original school PDF certification, or XeLaTeX build success")
