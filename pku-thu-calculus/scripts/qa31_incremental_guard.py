#!/usr/bin/env python3
"""QA31: structural/ID/blob/source-snapshot checks, NOT math proof, school-PDF certification, or PDF compilation."""
import hashlib
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
names = ["01-topics-foundations.tex", "02-topics-advanced.tex", "03-exams-historical.tex", "04-exams-current.tex"]
expected = [808, 692, 1273, 258]
ledger = json.loads((root / "meta/qa31_24_strict_math_checks_2026-10-30.json").read_text(encoding="utf-8"))
snap = json.loads((root / "meta/qa31_24_full_question_answer_snapshot_2026-10-30.json").read_text(encoding="utf-8"))
topics, exams = [], []

for i, name in enumerate(names):
    data = (root / "book" / name).read_bytes()
    src = data.decode("utf-8")
    sha = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert sha == ledger["source_git_blob_sha_after"][name], (name, sha)
    if i < 2:
        starts = [m.start() for m in re.finditer(r"\\problem\{|\\begin\{taskbox\}\{", src)]
        answers = list(re.finditer(r"\\solution\b|\\ans\b", src))
        assert len(starts) == len(answers) == expected[i], name
        for j, pos in enumerate(starts):
            piece = src[pos:starts[j + 1] if j + 1 < len(starts) else len(src)]
            m = re.search(r"\\solution\b|\\ans\b", piece)
            assert m, (name, j)
            q = piece[:m.start()].strip()
            a = piece[m.start():].strip()
            a = re.split(r"\n{3,}(?=%|\\chapter|\\section)", a, maxsplit=1)[0].strip()
            topics.append((name, j + 1, q, a))
    else:
        starts = [m.start() for m in re.finditer(r"\\begin\{paperbox\}\{", src)]
        ends = [m.end() for m in re.finditer(r"\\end\{paperbox\}", src)]
        answers = [m.start() for m in re.finditer(r"\\ans\b", src)]
        assert len(starts) == len(ends) == len(answers) == expected[i], name
        for j, pos in enumerate(starts):
            q = src[pos:ends[j]].strip()
            a = src[answers[j]:answers[j + 1] if j + 1 < len(answers) else len(src)]
            a = re.split(r"\n(?:\\par\\medskip\\noindent\\hyperlink|\\subsection\*|\\section\*|\\chapter(?:\[|\{)|\\clearpage)", a, maxsplit=1)[0].strip()
            exams.append((name, j + 1, q, a))

assert len(topics) == 1500 and len(exams) == 1531
history = []
for n in range(10, 31):
    paths = [p for p in sorted((root / "meta").glob(f"qa{n}_*.json")) if "snapshot" not in p.name]
    assert len(paths) == 1, (n, paths)
    obj = json.loads(paths[0].read_text(encoding="utf-8"))
    rows = obj.get("checks", obj.get("entries", obj.get("items", obj.get("reviewed_slots", obj.get("reviews", [])))))
    history.extend(x if isinstance(x, str) else x.get("slot", x.get("id", x.get("problem_id"))) for x in rows)
assert len(history) == 1014 and len(set(history)) == 1013
assert sorted(x for x in set(history) if history.count(x) > 1) == ["T1188"]
ids = [x["slot"] for x in ledger["checks"]]
assert len(ids) == len(set(ids)) == len(snap["pairs"]) == 24
assert set(history).isdisjoint(ids)
assert sum(x.startswith("T") for x in ids) == sum(x.startswith("E") for x in ids) == 12
assert ledger["third_pass_cumulative"] == len(set(history) | set(ids)) == 1037
assert ledger["pending_math_recheck"] == 3031 - 1037 == 1994
for n in range(1, 13):
    pair = ledger["per_round_distribution"][f"round{n}"]
    assert len(pair) == 2 and pair[0].startswith("T") and pair[1].startswith("E")
    assert all(next(z for z in ledger["checks"] if z["slot"] == slot)["round"] == n for slot in pair)
assert [p["slot"] for p in snap["pairs"]] == ids
for p in snap["pairs"]:
    number = int(p["slot"][1:])
    source = (topics if p["slot"].startswith("T") else exams)[number - 1]
    assert (p["source_file"], p["source_index"]) == source[:2], p["slot"]
    assert (p["question_tex_after"], p["archived_answer_tex_after"]) == source[2:], p["slot"]
    if p["slot"] != "T0384":
        assert p["question_tex_before"] == p["question_tex_after"]
        assert p["archived_answer_tex_before"] == p["archived_answer_tex_after"]
for c in snap["previous_problem_context_snapshots"]:
    source = topics[int(c["slot"][1:]) - 1]
    assert (c["question_tex"], c["archived_answer_tex"]) == source[2:], c["slot"]
inventory = json.loads((root / "meta/exact_text_duplicate_candidates_2026-10-30.json").read_text(encoding="utf-8"))
lookup = {}
for group in inventory["groups"]:
    for slot in group["slots"]:
        lookup.setdefault(slot, set()).update(x for x in group["slots"] if x != slot)
for item in ledger["checks"]:
    assert set(item["exact_duplicate_candidates"]) == lookup.get(item["slot"], set()), item["slot"]
print("QA31 structural counts, history ID dedup, Git blob SHA, source snapshots, duplicate inventory: PASS")
print("This does not certify mathematics, original school PDFs or XeLaTeX compilation.")
