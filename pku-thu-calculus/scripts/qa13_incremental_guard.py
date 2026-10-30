#!/usr/bin/env python3
"""QA13 provenance and slot QA check. Does not prove mathematics."""
from pathlib import Path
import json, hashlib
R=Path(__file__).resolve().parents[1]
def read(n):
    return json.loads((R/"meta"/n).read_text(encoding="utf8"))
a=read("qa10_12_rounds_slotwise_recheck_2026-10-30.json")
b=read("qa11_third_pass_13_more_checks_2026-10-30.json")
c=read("qa12_third_pass_44_checks_2026-10-30.json")
d=read("qa13_third_pass_48_checks_2026-10-30.json")
q=read("qa_second_pass_12_rounds_2026-10-30.json")
old=[x["slot"] for z in (a,b,c) for x in z["checks"]]
new=[x["slot"] for x in d["checks"]]
assert [len(z["checks"]) for z in (a,b,c,d)]==[25,13,44,48]
assert len(set(old))==82 and len(set(new))==48
assert not set(old)&set(new)
assert len(set(old+new))==d["cumulative_third_pass_math"]==130
assert d["remaining"]==3031-130==2901
s={x["slot"]:x for x in a["slots"]}
st={x["slot"]:x["math_status"] for x in q["entries"]}
for x in d["checks"]:
    assert s[x["slot"]]["round"]==x["round"]
    assert s[x["slot"]]["source_file"]==x["source_file"]
    if x["mathematics_status"]=="source_defect_reconfirmed":
        assert x["slot"] in ("E0540","T1200") and st[x["slot"]]=="source-defect"
    else:
        assert x["mathematics_status"]=="verified_against_archived_answer"
        assert st[x["slot"]]=="pass"
assert all(sum(x["round"]==i for x in d["checks"])==4 for i in range(1,13))
for file, sha in d["source_git_blob_sha"].items():
    content=(R/"book"/file).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(content)).encode()+b"\0"+content).hexdigest()==sha
assert not d["tex_compile_verified"]
print("PASS: QA13 48 new distinct math checks, 130 total, 2901 pending")
