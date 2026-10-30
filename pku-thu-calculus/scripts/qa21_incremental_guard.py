#!/usr/bin/env python3
"""QA21 structural/provenance integrity guard, not a mathematical proof engine."""
from pathlib import Path
import json, re, hashlib
R = Path(__file__).resolve().parents[1]
def load(n):
    return json.loads((R / "meta" / n).read_text(encoding="utf-8"))
history = [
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
    "qa20_48_strict_math_checks_2026-10-30.json",
]
old = [x["slot"] for n in history for x in load(n)["checks"]]
qa = load("qa21_100_strict_math_checks_2026-10-30.json")
snap = load("qa21_100_problem_solution_source_snapshot_2026-10-30.json")
new = [x["slot"] for x in qa["checks"]]
assert len(old) == len(set(old)) == 674
assert len(new) == len(set(new)) == 100
assert not (set(old) & set(new))
assert qa["third_pass_before"] == 674
assert qa["third_pass_cumulative"] == 774
assert qa["pending_math_recheck"] == 2257
assert qa["archive_slot_count"] == 3031
assert qa["topic_slots_checked"] == qa["exam_slots_checked"] == 50
assert qa["overlap_with_qa10_to_qa20"] == 0
assert qa["archived_answer_agreements"] == 100
pairs = {x["slot"]: x for x in snap["pairs"]}
assert snap["count"] == len(pairs) == 100
assert set(pairs) == set(new)
for round_number in range(1, 13):
    x = [a for a in qa["checks"] if a["round"] == round_number]
    expected = 10 if round_number in (1, 12) else 8
    assert len(x) == expected
    assert sum(a["slot"].startswith("T") for a in x) == expected // 2
    assert sum(a["slot"].startswith("E") for a in x) == expected // 2
for x in qa["checks"]:
    p = pairs[x["slot"]]
    assert p["round"] == x["round"]
    assert p["source_file"] == x["source_file"]
    assert x["question_examined"] and x["archived_answer_examined"]
    assert x["school_original_pdf_reopened"] is False
    assert len(x["independent_math_basis"]) > 30
    assert len(p["question_tex"]) > 30
    assert len(p["archived_answer_excerpt_tex"]) > 20
assert qa["source_git_blob_sha"] == snap["original_tex_blob_sha"]
for filename, sha in qa["source_git_blob_sha"].items():
    data = (R / "book" / filename).read_bytes()
    actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert sha == actual, (filename, actual, sha)
proof = (R / qa["proof_report"]).read_text(encoding="utf-8")
ids = re.findall(r"^### ([TE]\d{4})$", proof, re.M)
assert len(ids) == len(set(ids)) == 100
assert set(ids) == set(new)
index = (R / "docs/qa21_100_strict_math_review_index_2026-10-30.md").read_text(encoding="utf-8")
assert "774 / 3031" in index and "2257" in index
assert qa["tex_original_changes"] == 0
assert qa["successful_xelatex_compile_confirmed"] is False
print("QA21 structural PASS 100, cumulative 774/3031. Math proofs are separately reviewed.")
