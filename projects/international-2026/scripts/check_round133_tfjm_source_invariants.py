#!/usr/bin/env python3
"""Check France TFJM 2026 V2 source provenance without depending on South Africa.
This is a structural gate, NOT independent 65-leaf math certification.
"""
from __future__ import annotations
import csv
from collections import Counter
from pathlib import Path

R = Path(__file__).resolve().parents[1]
D = R / "working" / "TFJM2026_V2"
S = D / "sources"

def must(ok: bool, reason: str) -> None:
    if not ok:
        raise AssertionError(reason)

names = ["Preamble","Q1","Q2","Q3","Q4","Q5","Q6","Q7","Appendix"]
source = {}
for name in names:
    p = S / (name+".tex")
    must(p.is_file(), f"Missing exact TFJM V2 source: {p}")
    source[name] = p.read_text(encoding="utf-8")
    must(r"\begin{document}" in source[name] and r"\end{document}" in source[name],
         f"Missing complete standalone LaTeX document boundaries: {name}")

master=(D/"TFJM2026_V2_full_working_corrected.tex").read_text(encoding="utf-8")
for name in names:
    cmd = r"\includepdf[pages=-,pagecommand={}]{sources/" + name + ".pdf}"
    must(master.count(cmd)==1, f"Combined PDF missing/duplicating {name}")
must(master.count(r"\includepdf[pages=-,pagecommand={}]")==len(names),
     "Master combined PDF has extra or missing sections")

q2,q3,q4,q5,q6,q7 = (source[k] for k in ["Q2","Q3","Q4","Q5","Q6","Q7"])
must(r"$k\ge 3$" in q2 and r"$\ell\ge 2$" in q2,
     "Official V2 second game lower bounds >= lost")
must(r"$s\in(0,1)$" in q3, "Q3 official upper-open detector parameter lost")
must("非负整数" in q4, "Q4 original permissible 0 necklace values lost")
must(r"\alpha\in[0,\pi/2]" in q5 and r"\alpha\in(0,\pi/2]" in q5,
     "Q5 source's two distinct boundary claims lost")
must("原印" in q6 and "第5问" in q6, "Q6 Figure8 original caption discrepancy erased")
must("假设" in q7 and "3471" in q7, "Q7 conditional digit example misrepresented")

with (R/"qa/TFJM_round119_65_leaves_QA.csv").open(encoding="utf-8-sig",newline="") as f:
    rows=list(csv.DictReader(f))
must(len(rows)==65, f"Expected 65 historic leaf slots, got {len(rows)}")
must(len({(r["official_problem"],r["leaf_question"]) for r in rows})==65,
     "Duplicate TFJM research leaf IDs")
expected={1:8,2:6,3:9,4:9,5:9,6:7,7:8,8:9}
count=Counter(int(r["official_problem"]) for r in rows)
must(count==expected, f"Problem group leaf-count mismatch: {dict(count)}")
for row in rows:
    n=int(row["official_problem"])
    src=("Q7" if n==8 else f"Q{n}")+".tex"
    must(row["chinese_tex"]==src, f"Leaf {n}.{row['leaf_question']} wrong TeX path")
    must(not row["strict_final"].startswith("YES"), 
         "Historic leaf row marked strict certified without full official QA")
print("PASS: 9 standalone source docs; 9 unique ordered master includes; "
      "TFJM 65 unique leaf IDs across 8 research problems; source-sensitive bounds. "
      "This gate DOES NOT certify the whole-paper math, PDF, or GitHub Actions build.")
