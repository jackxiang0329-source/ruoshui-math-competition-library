#!/usr/bin/env python3
"""QA24 source and structural checks. Not a mathematical proof."""
from pathlib import Path
import json, hashlib, re
R=Path(__file__).resolve().parents[1]
names=["qa10_12_rounds_slotwise_recheck_2026-10-30.json","qa11_third_pass_13_more_checks_2026-10-30.json","qa12_third_pass_44_checks_2026-10-30.json","qa13_third_pass_48_checks_2026-10-30.json","qa14_third_pass_48_checks_2026-10-30.json","qa15_third_pass_48_checks_2026-10-30.json","qa16_100_strict_math_checks_2026-10-30.json","qa17_100_strict_math_checks_2026-10-30.json","qa18_100_strict_math_checks_2026-10-30.json","qa19_100_strict_math_checks_2026-10-30.json","qa20_48_strict_math_checks_2026-10-30.json","qa21_100_strict_math_checks_2026-10-30.json","qa22_24_strict_math_checks_2026-10-30.json","qa23_48_strict_math_checks_2026-10-30.json"]
def load(n): return json.loads((R/"meta"/n).read_text(encoding="utf-8"))
old=[c["slot"] for n in names for c in load(n)["checks"]]
q=load("qa24_24_strict_math_checks_2026-10-30.json")
s=load("qa24_24_full_question_answer_snapshot_2026-10-30.json")
new=[c["slot"] for c in q["checks"]]
assert len(old)==len(set(old))==846
assert len(new)==len(set(new))==24 and not set(old)&set(new)
assert q["third_pass_cumulative"]==870 and q["pending_math_recheck"]==2161
assert {p["slot"] for p in s["pairs"]}==set(new)
for n in range(1,13):
    group=[c for c in q["checks"] if c["round"]==n]
    assert len(group)==2 and sum(x["slot"].startswith("T") for x in group)==1
expected={"01-topics-foundations.tex":[808,808],"02-topics-advanced.tex":[692,692],"03-exams-historical.tex":[1273,1273],"04-exams-current.tex":[258,258]}
for f,(nq,na) in expected.items():
    data=(R/"book"/f).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert sha==q["source_git_blob_sha_after"][f],(f,sha)
    t=data.decode("utf-8")
    topic=f.startswith(("01-","02-"))
    qs=len(re.findall(r"\\problem\{|\\begin\{taskbox\}\{",t)) if topic else len(re.findall(r"\\begin\{paperbox\}\{",t))
    ans=len(re.findall(r"\\solution(?:\s|\\)|\\ans(?:\s|\\)",t)) if topic else len(re.findall(r"\\ans(?:\s|\\)",t))
    assert (qs,ans)==(nq,na),(f,qs,ans)
    for p in s["pairs"]:
        if p["source_file"]!=f: continue
        assert p["question_tex"] in t,p["slot"]
        assert p["archived_answer_tex_after_review"] in t,p["slot"]
        if p["archived_answer_tex_before_review"]!=p["archived_answer_tex_after_review"]:
            assert p["archived_answer_tex_before_review"] not in t,p["slot"]
assert sum(v[0] for v in expected.values())==3031
print("QA24 structural/SHA PASS; 24 new unique slots; cumulative 870/3031.")
print("Not a proof, school-source authentication, or PDF-build certificate.")
