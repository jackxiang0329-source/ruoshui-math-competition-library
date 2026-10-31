#!/usr/bin/env python3
"""QA35 reproducible structural, historical-ID, and Git blob guard.
This is NOT an independent mathematics proof or a XeLaTeX/PDF build test.
"""
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
meta = root / "meta"
ledger = json.loads((meta / "qa35_24_strict_math_checks_2026-10-30.json").read_text(encoding="utf-8"))
snap = json.loads((meta / "qa35_24_full_question_answer_snapshot_2026-10-30.json").read_text(encoding="utf-8"))
names = ["01-topics-foundations.tex", "02-topics-advanced.tex",
         "03-exams-historical.tex", "04-exams-current.tex"]
expected = [808, 692, 1273, 258]
assert len(ledger["checks"]) == len(snap["pairs"]) == 24

history = []
for qa in range(10, 35):
    candidates = list(meta.glob(f"qa{qa}_*.json"))
    if qa >= 16:
        candidates = [p for p in candidates if "_strict_math_checks_" in p.name]
    else:
        candidates = [p for p in candidates if "snapshot" not in p.name]
    assert len(candidates) == 1, (qa, candidates)
    data = json.loads(candidates[0].read_text(encoding="utf-8"))
    history.extend(c["slot"] for c in data["checks"])
assert len(history) == 1110, len(history)
assert len(set(history)) == 1109, len(set(history))
assert history.count("T1188") == 2
assert all(history.count(slot) == 1 for slot in set(history) if slot != "T1188")

new_ids = [c["slot"] for c in ledger["checks"]]
assert len(new_ids) == len(set(new_ids)) == 24
assert not (set(new_ids) & set(history))
assert sum(x.startswith("T") for x in new_ids) == 12
assert sum(x.startswith("E") for x in new_ids) == 12
for round_no in range(1, 13):
    ids = [c["slot"] for c in ledger["checks"] if c["round"] == round_no]
    assert len(ids) == 2 and {x[0] for x in ids} == {"T", "E"}

for i, name in enumerate(names):
    raw = (root / "book" / name).read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + bytes([0]) + raw).hexdigest()
    assert blob == ledger["source_git_blob_sha"][name], (name, blob)
    source = raw.decode("utf-8")
    if i < 2:
        question_count = source.count(r"\problem{") + source.count(r"\begin{taskbox}{")
        answer_count = len(re.findall(r"\\(?:solution|ans)\b", source))
    else:
        question_count = source.count(r"\begin{paperbox}{")
        answer_count = len(re.findall(r"\\ans\b", source))
    assert (question_count, answer_count) == (expected[i], expected[i]), (name, question_count, answer_count)
    for pair in snap["pairs"]:
        if pair["source_file"] == name:
            assert pair["question_tex"] in source, pair["slot"]
            assert pair["archived_answer_tex"] in source, pair["slot"]
            assert pair["source_git_blob_sha"] == blob, pair["slot"]

for check, pair in zip(ledger["checks"], snap["pairs"]):
    assert check["slot"] == pair["slot"]
    assert check["source_index"] == pair["source_index"]
    assert check["source_file"] == pair["source_file"]
assert ledger["third_pass_cumulative"] == len(set(history) | set(new_ids)) == 1133
assert ledger["pending_math_recheck"] == 3031 - 1133
print("QA35 structural/historical guard PASSED: 24 new unique slots, 3031 paired slots.")
print("No mathematical proof, original-PDF certification or PDF compilation is implied.")
