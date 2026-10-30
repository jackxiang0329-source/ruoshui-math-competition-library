#!/usr/bin/env python3
"""QA20 historical-ID, source snapshot and structure guard; NOT a math proof."""
from pathlib import Path
import json, re, hashlib
ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "meta"
NAMES = [
 "qa10_12_rounds_slotwise_recheck_2026-10-30.json",
 "qa11_third_pass_13_more_checks_2026-10-30.json",
 "qa12_third_pass_44_checks_2026-10-30.json",
 "qa13_third_pass_48_checks_2026-10-30.json",
 "qa14_third_pass_48_checks_2026-10-30.json",
 "qa15_third_pass_48_checks_2026-10-30.json",
 "qa16_100_strict_math_checks_2026-10-30.json",
 "qa17_100_strict_math_checks_2026-10-30.json",
 "qa18_100_strict_math_checks_2026-10-30.json",
 "qa19_100_strict_math_checks_2026-10-30.json",
]
def load(name):
    return json.loads((META / name).read_text(encoding="utf-8"))
old = [c["slot"] for name in NAMES for c in load(name)["checks"]]
q = load("qa20_48_strict_math_checks_2026-10-30.json")
snap = load("qa20_48_full_question_answer_source_snapshot_2026-10-30.json")
new = [c["slot"] for c in q["checks"]]
assert len(old) == len(set(old)) == 626, "historical ID collision"
assert len(new) == len(set(new)) == 48 and not set(new) & set(old)
assert q["third_pass_before"] == 626 and q["third_pass_cumulative"] == 674
assert q["pending_math_recheck"] == 3031-674 == 2357
assert q["topic_slots_checked"] == q["exam_slots_checked"] == 24
assert len(snap["pairs"]) == snap["count"] == 48
pairs = {p["slot"]: p for p in snap["pairs"]}
assert len(pairs) == 48 and set(pairs) == set(new)
rounds = load(NAMES[0])["rounds"]
for n, r in enumerate(rounds, 1):
    subset = [c for c in q["checks"] if c["round"] == n]
    assert len(subset) == 4 and sum(c["slot"].startswith("T") for c in subset) == 2
    assert sum(c["slot"].startswith("E") for c in subset) == 2
    for c in subset:
        ix = int(c["slot"][1:])
        lo, hi = r["topic_slots"] if c["slot"].startswith("T") else r["exam_slots"]
        assert lo <= ix <= hi
for c in q["checks"]:
    p = pairs[c["slot"]]
    assert p["source_file"] == c["source_file"] and p["round"] == c["round"]
    assert p["source_git_blob_sha"] == c["source_git_blob_sha"]
    assert c["question_examined"] is True and c["archived_solution_examined"] is True
    assert c["source_pdf_reopened"] is False and len(c["independent_math_basis"]) >= 65
    assert len(p["question_tex"]) > 45 and len(p["archived_answer_tex"]) > 30
    assert p["excerpt_truncated"] is False
assert snap["original_tex_blob_sha"] == q["source_git_blob_sha"]
names = ["01-topics-foundations.tex","02-topics-advanced.tex",
         "03-exams-historical.tex","04-exams-current.tex"]
texts = {}
for name in names:
    b = (ROOT/"book"/name).read_bytes()
    git_sha = hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
    assert git_sha == q["source_git_blob_sha"][name], (name,git_sha)
    texts[name] = b.decode("utf-8")
for p in snap["pairs"]:
    source = texts[p["source_file"]]
    assert p["question_tex"] in source, ("question text mismatch",p["slot"])
    assert p["archived_answer_tex"] in source, ("answer text mismatch",p["slot"])
topic_count = sum(len(re.findall(r"\\problem\{|\\begin\{taskbox\}\{", texts[s])) for s in names[:2])
exam_count = sum(len(re.findall(r"\\begin\{paperbox\}\{", texts[s])) for s in names[2:])
ans_count = sum(len(re.findall(r"\\ans(?:\s|\\)", texts[s])) for s in names[2:])
assert (topic_count, exam_count, ans_count) == (1500, 1531, 1531)
print("QA20 structural PASS: 48 new unique slots, 12 rounds, 3031 aligned archive slots, SHA verified.")
print("NOTE: This is NOT an independent mathematical proof or school-PDF verification.")
