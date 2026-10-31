#!/usr/bin/env python3
"""QA47 reproducible structural guard only. Not a substitute for proofs or original-source verification."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parents[1]
meta = root / "meta"
ledger = json.loads((meta/"qa47_100_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
snapshot = json.loads((meta/"qa47_100_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
mask = json.loads((meta/"qa47_history_mask_before_selection_2026-10-31.json").read_text(encoding="utf-8"))

def hist_file(n):
    if n == 10:
        return "qa10_12_rounds_slotwise_recheck_2026-10-30.json"
    if n == 11:
        return "qa11_third_pass_13_more_checks_2026-10-30.json"
    if n <= 15:
        return f"qa{n}_third_pass_{44 if n == 12 else 48}_checks_2026-10-30.json"
    if n <= 35:
        count = 100 if n in (16,17,18,19,21) else 48 if n in (20,23) else 24
        return f"qa{n}_{count}_strict_math_checks_2026-10-30.json"
    count = 48 if n == 43 else 52 if n == 44 else 24 if n <= 38 else 100
    return f"qa{n}_{count}_strict_math_checks_2026-10-31.json"

history = [entry["slot"] for n in range(10,47) for entry in
           json.loads((meta/hist_file(n)).read_text(encoding="utf-8"))["checks"]]
assert len(history) == 1906 and len(set(history)) == 1895
assert len(mask["hex"]) == 758
def ordinal(slot):
    assert re.fullmatch(r"[TE]\d{4}", slot)
    i = int(slot[1:])
    assert (1 <= i <= 1500) if slot[0] == "T" else (1 <= i <= 1531)
    return (0 if slot[0] == "T" else 1500) + i - 1

def hit(slot):
    i=ordinal(slot)
    return bool(int(mask["hex"][i//4],16) & (1 << (i%4)))
for s in history:
    assert hit(s), ("missing in history mask", s)
assert sum((int(h,16) >> b) & 1 for h in mask["hex"] for b in range(4)) == 1895

selected = [c["slot"] for c in ledger["checks"]]
assert len(selected) == len(set(selected)) == 100
assert len(snapshot["pairs"]) == 100
assert [p["slot"] for p in snapshot["pairs"]] == selected
assert not set(selected).intersection(history)
assert not any(hit(s) for s in selected)
assert ledger["third_pass_cumulative"] == len(set(history).union(selected)) == 1995
assert ledger["pending_math_recheck"] == 3031-1995 == 1036

for round_no in range(1,13):
    for prefix in ("T","E"):
        n=sum(c["round"] == round_no and c["slot"].startswith(prefix) for c in ledger["checks"])
        assert n == (5 if round_no<=2 else 4), (round_no,prefix,n)

book_names = ("01-topics-foundations.tex", "02-topics-advanced.tex",
              "03-exams-historical.tex", "04-exams-current.tex")
for idx,name in enumerate(book_names):
    raw=(root/"book"/name).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    assert sha == ledger["source_git_blob_sha"][name]
    txt=raw.decode("utf-8")
    q=txt.count(r"\problem{")+txt.count(r"\begin{taskbox}{") if idx < 2 else txt.count(r"\begin{paperbox}{")
    ans=len(re.findall(r"\\(?:solution|ans)\b" if idx<2 else r"\\ans\b",txt))
    assert q == ans == (808,692,1273,258)[idx], (name,q,ans)
    for p in snapshot["pairs"]:
        if p["source_file"] != name:
            continue
        assert p["source_git_blob_sha"] == sha
        assert p["question_tex"] in txt and p["archived_answer_tex"] in txt

assert [(x["slot"],x["source_index"]) for x in ledger["checks"]] == [
       (x["slot"],x["source_index"]) for x in snapshot["pairs"]]
assert all(c["independent_math_basis"] and c["domain_conditions_checked"] and
           c["question_examined"] and c["archived_answer_examined"] for c in ledger["checks"])
print("QA47 STRUCTURAL PASS: 100 unique additions, cumulative 1995 / 3031.")
print("Source-PDF authenticity, original math proofs and XeLaTeX compilation remain separate.")
