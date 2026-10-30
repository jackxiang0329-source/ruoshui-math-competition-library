#!/usr/bin/env python3
"""QA29 structural/ledger guard; never substitutes for mathematics or source PDF verification."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = ["01-topics-foundations.tex", "02-topics-advanced.tex",
         "03-exams-historical.tex", "04-exams-current.tex"]
EXPECTED = [808, 692, 1273, 258]
ledger = json.loads((ROOT / "meta/qa29_24_strict_math_checks_2026-10-30.json").read_text(encoding="utf-8"))
snapshot = json.loads((ROOT / "meta/qa29_24_full_question_answer_snapshot_2026-10-30.json").read_text(encoding="utf-8"))
assert ledger["third_pass_before_unique"] == 965
assert ledger["third_pass_cumulative"] == 989
assert ledger["pending_math_recheck"] == 2042
ids = [x["slot"] for x in ledger["checks"]]
assert len(ids) == len(set(ids)) == len(snapshot["pairs"]) == 24
assert sum(x.startswith("T") for x in ids) == 12
assert sum(x.startswith("E") for x in ids) == 12
assert len(ledger["per_round_distribution"]) == 12
assert all(len(v) == 2 for v in ledger["per_round_distribution"].values())
for k, name in enumerate(NAMES):
    data = (ROOT / "book" / name).read_bytes()
    text = data.decode("utf-8")
    sha = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert sha == ledger["source_git_blob_sha_after"][name], (name, sha)
    if k < 2:
        q = len(re.findall(r"\\begin\{taskbox\}|\\problem\{", text))
        a = len(re.findall(r"\\ans\b|\\solution\b", text))
    else:
        q = text.count(r"\begin{paperbox}")
        a = len(re.findall(r"\\ans\b", text))
    assert (q, a) == (EXPECTED[k], EXPECTED[k]), (name, q, a)
assert "设实数 $a<b$" in (ROOT / "book/01-topics-foundations.tex").read_text(encoding="utf-8")
assert "QA29 勘误（2026-10-30）" in (ROOT / "book/01-topics-foundations.tex").read_text(encoding="utf-8")
# The following checks prove no QA29 overlap with prior QA10--QA28 ledgers.
history = []
for n in range(10, 29):
    paths = sorted((ROOT / "meta").glob(f"qa{n}_*.json"))
    paths = [p for p in paths if "snapshot" not in p.name]
    assert len(paths) == 1, (n, paths)
    old = json.loads(paths[0].read_text(encoding="utf-8"))
    rows = old.get("checks", old.get("entries", old.get("items", old.get("reviewed_slots", old.get("reviews", [])))))
    assert isinstance(rows, list)
    for row in rows:
        history.append(row if isinstance(row, str) else row.get("slot", row.get("id", row.get("problem_id"))))
assert len(history) == 966
assert len(set(history)) == 965
assert set(history).isdisjoint(ids)
print("QA29 structural counts, Git blob SHA, historic ID uniqueness, round balance: PASS")
print("This is not a mathematical proof, original-school-PDF check, or XeLaTeX compilation.")
