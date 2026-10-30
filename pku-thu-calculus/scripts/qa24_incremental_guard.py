#!/usr/bin/env python3
"""QA24 corrected ID and structure guard: 24 reviews, only 23 new unique."""
from pathlib import Path
import json,hashlib,re
R=Path(__file__).resolve().parents[1]
names=["qa10_12_rounds_slotwise_recheck_2026-10-30.json","qa11_third_pass_13_more_checks_2026-10-30.json","qa12_third_pass_44_checks_2026-10-30.json","qa13_third_pass_48_checks_2026-10-30.json","qa14_third_pass_48_checks_2026-10-30.json","qa15_third_pass_48_checks_2026-10-30.json","qa16_100_strict_math_checks_2026-10-30.json","qa17_100_strict_math_checks_2026-10-30.json","qa18_100_strict_math_checks_2026-10-30.json","qa19_100_strict_math_checks_2026-10-30.json","qa20_48_strict_math_checks_2026-10-30.json","qa21_100_strict_math_checks_2026-10-30.json","qa22_24_strict_math_checks_2026-10-30.json","qa23_48_strict_math_checks_2026-10-30.json"]
old=[c["slot"] for n in names for c in json.loads((R/"meta"/n).read_text(encoding="utf-8"))["checks"]]
q=json.loads((R/"meta/qa24_24_strict_math_checks_2026-10-30.json").read_text(encoding="utf-8"))
s=json.loads((R/"meta/qa24_24_full_question_answer_snapshot_2026-10-30.json").read_text(encoding="utf-8"))
new=[c["slot"] for c in q["checks"]]
assert len(old)==len(set(old))==846 and len(new)==len(set(new))==24
assert set(old)&set(new)=={"T1188"}
assert q["third_pass_cumulative"]==869 and q["pending_math_recheck"]==2162
assert q["unique_new_slots_this_batch"]==23 and {p["slot"] for p in s["pairs"]}==set(new)
for n in range(1,13):
    g=[c for c in q["checks"] if c["round"]==n]
    assert len(g)==2 and sum(c["slot"].startswith("T") for c in g)==1
expected={"01-topics-foundations.tex":(808,808),"02-topics-advanced.tex":(692,692),"03-exams-historical.tex":(1273,1273),"04-exams-current.tex":(258,258)}
for f,(nq,na) in expected.items():
    b=(R/"book"/f).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
    assert sha==q["source_git_blob_sha_after"][f]
    t=b.decode("utf-8")
    topic=f.startswith(("01-","02-"))
    nq2=len(re.findall(r"\\problem\{|\\begin\{taskbox\}\{",t)) if topic else len(re.findall(r"\\begin\{paperbox\}\{",t))
    na2=len(re.findall(r"\\solution(?:\s|\)|\\ans(?:\s|\)",t)) if topic else len(re.findall(r"\\ans(?:\s|\)",t))
    assert (nq2,na2)==(nq,na)
    for p in s["pairs"]:
        if p["source_file"]==f:
            assert p["question_tex"] in t and p["archived_answer_tex_after_review"] in t
print("QA24 corrected structure/SHA PASS: 24 calculations, 23 new IDs, 869/3031.")
