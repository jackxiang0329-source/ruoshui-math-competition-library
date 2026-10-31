#!/usr/bin/env python3
"""QA45 source SHA, 3031 TeX pairs, historical ID uniqueness and round guard.
Structural verification only: not an independent mathematical proof, university
original-paper provenance certificate or successful XeLaTeX build.
"""
from pathlib import Path
import json
import hashlib
import re

root = Path(__file__).resolve().parents[1]
meta = root / "meta"
ledger = json.loads((meta / "qa45_100_strict_math_checks_2026-10-31.json").read_text(encoding="utf-8"))
snapshot = json.loads((meta / "qa45_100_full_question_answer_snapshot_2026-10-31.json").read_text(encoding="utf-8"))
paths = {
    10: "qa10_12_rounds_slotwise_recheck_2026-10-30.json",
    11: "qa11_third_pass_13_more_checks_2026-10-30.json",
    12: "qa12_third_pass_44_checks_2026-10-30.json",
    13: "qa13_third_pass_48_checks_2026-10-30.json",
    14: "qa14_third_pass_48_checks_2026-10-30.json",
    15: "qa15_third_pass_48_checks_2026-10-30.json",
}
for n in range(16, 36):
    size = 100 if n in (16, 17, 18, 19, 21) else 48 if n in (20, 23) else 24
    paths[n] = f"qa{n}_{size}_strict_math_checks_2026-10-30.json"
for n in range(36, 39):
    paths[n] = f"qa{n}_24_strict_math_checks_2026-10-31.json"
for n in range(39, 43):
    paths[n] = f"qa{n}_100_strict_math_checks_2026-10-31.json"
paths[43] = "qa43_48_strict_math_checks_2026-10-31.json"
paths[44] = "qa44_52_strict_math_checks_2026-10-31.json"
history = []
for n, path in paths.items():
    data = json.loads((meta / path).read_text(encoding="utf-8"))
    history.extend(row["slot"] for row in data["checks"])
assert len(history) == 1706 and len(set(history)) == 1695
assert len(history) - len(set(history)) == 11
ids = [x["slot"] for x in ledger["checks"]]
assert len(ids) == len(set(ids)) == 100
assert set(ids).isdisjoint(history)
assert len(set(history) | set(ids)) == 1795
assert ledger["third_pass_cumulative"] == 1795
assert ledger["pending_math_recheck"] == 3031 - 1795
assert sum(x.startswith("T") for x in ids) == 50
assert sum(x.startswith("E") for x in ids) == 50
assert [x["slot"] for x in ledger["checks"]] == [x["slot"] for x in snapshot["pairs"]]
for r in range(1, 13):
    group = [x for x in ledger["checks"] if x["round"] == r]
    expected = 5 if r <= 2 else 4
    assert sum(x["slot"].startswith("T") for x in group) == expected
    assert sum(x["slot"].startswith("E") for x in group) == expected
    for x in group:
        n = int(x["slot"][1:])
        actual_round = ((n-1)//125+1 if x["slot"].startswith("T")
                        else ((n-1)//128+1 if n <= 896 else 8+(n-897)//127))
        assert actual_round == r, (x["slot"], r, actual_round)
names = ["01-topics-foundations.tex", "02-topics-advanced.tex", "03-exams-historical.tex", "04-exams-current.tex"]
for i, name in enumerate(names):
    raw = (root / "book" / name).read_bytes()
    sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    assert sha == ledger["source_git_blob_sha"][name], (name, sha)
    source = raw.decode("utf-8")
    if i < 2:
        nq = source.count(r"\problem{") + source.count(r"\begin{taskbox}{")
        na = len(re.findall(r"\\(?:ans|solution)\b", source))
    else:
        nq = source.count(r"\begin{paperbox}{")
        na = len(re.findall(r"\\ans\b", source))
    assert nq == na == [808, 692, 1273, 258][i], (name, nq, na)
    for pair in snapshot["pairs"]:
        if pair["source_file"] == name:
            assert pair["source_git_blob_sha"] == sha
            assert pair["question_tex"] in source
            assert pair["archived_answer_tex"] in source
assert all(x["question_examined"] and x["archived_answer_examined"]
           and x["domain_conditions_checked"] and x["independent_math_basis"]
           for x in ledger["checks"])
print("QA45 structural guard PASS: 100 new unique IDs; cumulative 1795/3031.")
print("No school-PDF provenance verification or successful XeLaTeX build asserted.")
