#!/usr/bin/env python3
"""QA42 source blob, 3031 question-answer slots, history IDs and round guard.
Not mathematical proof or official school PDF provenance confirmation.
"""
from pathlib import Path
import re, json, hashlib
root=Path(__file__).resolve().parents[1]
meta=root/"meta"
L=json.loads((meta/"qa42_100_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
S=json.loads((meta/"qa42_100_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
paths={10:"qa10_12_rounds_slotwise_recheck_2026-10-30.json",11:"qa11_third_pass_13_more_checks_2026-10-30.json",12:"qa12_third_pass_44_checks_2026-10-30.json",13:"qa13_third_pass_48_checks_2026-10-30.json",14:"qa14_third_pass_48_checks_2026-10-30.json",15:"qa15_third_pass_48_checks_2026-10-30.json"}
for n in range(16,36):
    count=100 if n in (16,17,18,19,21) else 48 if n in (20,23) else 24
    paths[n]=f"qa{n}_{count}_strict_math_checks_2026-10-30.json"
for n in (36,37,38):
    paths[n]=f"qa{n}_24_strict_math_checks_2026-10-31.json"
for n in (39,40,41):
    paths[n]=f"qa{n}_100_strict_math_checks_2026-10-31.json"
historical=[]
for number,path in paths.items():
    data=json.loads((meta/path).read_text(encoding="utf-8"))
    historical.extend(c["slot"] for c in data["checks"])
assert len(historical)==1506 and len(set(historical))==1495,(len(historical),len(set(historical)))
assert len(historical)-len(set(historical))==11
new=[c["slot"] for c in L["checks"]]
assert len(new)==len(set(new))==len(S["pairs"])==100
assert set(new).isdisjoint(set(historical))
assert len(set(new)|set(historical))==1595
assert L["pending_math_recheck"]==3031-1595
assert sum(id.startswith("T") for id in new)==50
assert sum(id.startswith("E") for id in new)==50
for r in range(1,13):
    group=[c for c in L["checks"] if c["round"]==r]
    need=5 if r<=2 else 4
    assert sum(c["slot"].startswith("T") for c in group)==need
    assert sum(c["slot"].startswith("E") for c in group)==need
    for c in group:
        n=int(c["slot"][1:])
        expected=(n-1)//125+1 if c["slot"][0]=="T" else ((n-1)//128+1 if n<=896 else 7+(n-897)//127+1)
        assert expected==r,(c["slot"],r,expected)
names=["01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex"]
for i,name in enumerate(names):
    raw=(root/"book"/name).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    assert sha==L["source_git_blob_sha"][name],(name,sha)
    text=raw.decode("utf-8")
    if i<2:
        nq=text.count(r"\problem{")+text.count(r"\begin{taskbox}{")
        na=len(re.findall(r"\\(?:solution|ans)\b",text))
    else:
        nq=text.count(r"\begin{paperbox}{")
        na=len(re.findall(r"\\ans\b",text))
    assert nq==na==[808,692,1273,258][i],(name,nq,na)
    for x in S["pairs"]:
        if x["source_file"]==name:
            assert x["source_git_blob_sha"]==sha
            assert x["question_tex"] in text
            assert x["archived_answer_tex"] in text
assert [(x["slot"],x["source_index"]) for x in L["checks"]]==[(x["slot"],x["source_index"]) for x in S["pairs"]]
assert all(x["question_examined"] and x["archived_answer_examined"] and x["domain_conditions_checked"] for x in L["checks"])
print("QA42 structural guard PASS: 100 new unique IDs, 1595/3031 cumulative.")
print("Not mathematical theorem proof, university source certification or successful PDF build.")
