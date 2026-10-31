#!/usr/bin/env python3
"""QA33 structural, source-SHA and historical-ID regression guard. Does NOT prove mathematics."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "meta"
BOOK = ROOT / "book"
ledger = json.loads((META / "qa33_24_strict_math_checks_2026-10-30.json").read_text(encoding="utf-8"))
snapshot = json.loads((META / "qa33_24_full_question_answer_snapshot_2026-10-30.json").read_text(encoding="utf-8"))
names = ["01-topics-foundations.tex", "02-topics-advanced.tex", "03-exams-historical.tex", "04-exams-current.tex"]
expected = [808, 692, 1273, 258]
texts = []
for i, name in enumerate(names):
    data = (BOOK / name).read_bytes()
    sha = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert sha == ledger["source_git_blob_sha_after"][name], (name, sha)
    s = data.decode("utf-8")
    texts.append(s)
    questions = len(re.findall(r"\\problem\{|\\begin\{taskbox\}\{", s)) if i < 2 else s.count(r"\begin{paperbox}")
    answers = len(re.findall(r"\\solution\b|\\ans\b", s)) if i < 2 else len(re.findall(r"\\ans\b", s))
    assert questions == answers == expected[i], (name, questions, answers)
assert sum(expected) == 3031

def topic_pairs(s):
    starts = list(re.finditer(r"\\problem\{|\\begin\{taskbox\}\{", s))
    pairs = []
    for i, m in enumerate(starts):
        chunk = s[m.start():starts[i + 1].start() if i + 1 < len(starts) else len(s)]
        ans = re.search(r"\\solution\b|\\ans\b", chunk)
        assert ans
        pairs.append((chunk[:ans.start()].strip(), re.split(r"\n{3,}", chunk[ans.start():].strip())[0].strip()))
    return pairs

def exam_pairs(s):
    q = []
    for m in re.finditer(r"\\begin\{paperbox\}", s):
        end = s.index(r"\end{paperbox}", m.start()) + len(r"\end{paperbox}")
        q.append(s[m.start():end])
    starts = list(re.finditer(r"\\ans\b", s))
    a = []
    for i, m in enumerate(starts):
        chunk = s[m.start():starts[i + 1].start() if i + 1 < len(starts) else len(s)]
        a.append(re.split(r"\\par\\medskip\\noindent\\hyperlink|\\clearpage|\\section\*\{|\\subsection\*\{|\\chapter(?:\[|\{)", chunk)[0].strip())
    assert len(q) == len(a)
    return list(zip(q, a))

tp = topic_pairs(texts[0]) + topic_pairs(texts[1])
ep = exam_pairs(texts[2]) + exam_pairs(texts[3])
assert len(tp) == 1500 and len(ep) == 1531
checks = ledger["checks"]
assert len(checks) == len(snapshot["pairs"]) == 24
ids = [c["slot"] for c in checks]
assert len(set(ids)) == 24
for c, snap in zip(checks, snapshot["pairs"]):
    assert c["slot"] == snap["slot"]
    number = int(c["slot"][1:])
    actual = (tp if c["slot"][0] == "T" else ep)[number - 1]
    assert (snap["question_tex"], snap["archived_answer_tex"]) == actual, c["slot"]
    assert c["source_git_blob_sha"] == ledger["source_git_blob_sha_after"][c["source_file"]]
history = []
for n in range(10, 33):
    paths = list(META.glob(f"qa{n}_*"))
    valid = [p for p in paths if p.name.endswith(".json") and ("strict_math_checks" in p.name or n <= 15 and ("slotwise_recheck" in p.name or "third_pass" in p.name))]
    assert len(valid) == 1, (n, valid)
    j = json.loads(valid[0].read_text(encoding="utf-8"))
    history.extend(c["slot"] for c in j["checks"])
assert len(history) == 1062 and len(set(history)) == 1085
assert {k for k, v in Counter(history).items() if v > 1} == {"T1188"}
assert set(ids).isdisjoint(history)
for k in range(1, 13):
    slots = ledger["per_round_distribution"][f"round{k}"]
    assert len(slots) == 2 and {s[0] for s in slots} == {"T", "E"}
    assert set(slots) == {c["slot"] for c in checks if c["round"] == k}
assert ledger["third_pass_cumulative"] == len(set(history) | set(ids)) == 1061
assert ledger["pending_math_recheck"] == 3031 - 1085 == 1946
print("QA33 structural guard PASS: 3031 pairs; history 1062/1061; new 24; cumulative 1085; SHA and snapshots match.")
