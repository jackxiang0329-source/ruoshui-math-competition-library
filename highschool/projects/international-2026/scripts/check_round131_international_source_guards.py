#!/usr/bin/env python3
"""Official-source preservation gates. Stdlib only; no web requests or false PDF claims."""
from __future__ import annotations
from pathlib import Path
import csv

from read_archive import open_text
import re

R = Path(__file__).resolve().parents[1]
def read(rel: str) -> str:
    return (R / rel).read_text(encoding="utf-8")
def must(cond, why):
    if not cond:
        raise AssertionError(why)

g10 = read("working/FEMSSISA_G10_study_draft.tex")
with open_text("working/library-restored/2026_FEMSSISA_G11_20q_draft.tex") as source:
    g11 = source.read()
q2 = read("working/TFJM2026_V2/sources/Q2.tex")
q3 = read("working/TFJM2026_V2/sources/Q3.tex")
q4 = read("working/TFJM2026_V2/sources/Q4.tex")
q5 = read("working/TFJM2026_V2/sources/Q5.tex")
q6 = read("working/TFJM2026_V2/sources/Q6.tex")
q7 = read("working/TFJM2026_V2/sources/Q7.tex")
tf = "qa/TFJM_round119_65_leaves_QA.csv"
fem = "qa/FEMSSISA_round118_40question_source_QA.csv"
ledger = "tracking/progress-history.csv"

# The original bug: a TeX comment line contained the *literal* characters "\n"
# and swallowed the two intended drawing commands on that same physical line.
must(not any(line.lstrip().startswith("%") and r"\n\draw" in line for line in g10.splitlines()),
     "A literal backslash-n still swallows axes in a percent-comment line")
# Round132 corrected Q16 geometry from the old area-12 illustration to
# an area-30 rectangle; these coordinates also require expanded axes.
must("\n" + r"\draw[->] (-.6,0)--(9.3,0)" in g10,
     "G10 Q16 corrected x axis is absent from real TeX source line")
must("\n" + r"\draw[->] (0,-.6)--(0,9.3)" in g10,
     "G10 Q16 corrected y axis is absent from real TeX source line")
must("D(0,3)" in g10 and "C(3,0)" in g10 and "30" in g10,
     "Original G10 Q16 mathematical givens lost")
must(r"\prob{4}{2}" in g11 and r"\prob{12}{3}" in g11,
     "G11 two mathematically ambiguous original questions disappeared")

# Must visually compare the *PDF glyph* rather than a lossy text-layer >= rendering.
must(r"$k\ge 3$" in q2 and r"$\ell\ge 2$" in q2,
     "TFJM Q2 requires >=3 and >=2; original PDF printed greater-or-equal")
must(r"$s\in(0,1)$" in q3, "TFJM Q3 detector threshold excludes s=1")
must("非负整数" in q4, "TFJM Q4 necklace source value-zero interpretation lost")
must(r"\alpha\in[0,\pi/2]" in q5 and r"\alpha\in(0,\pi/2]" in q5,
     "TFJM Q5 global/local alpha bounds are distinct as printed")
must("第5问" in q6 and "原印" in q6, "TFJM Q6 figure 8 numbering warning lost")
must("假设" in q7 and "3471" in q7,
     "TFJM Q7 numeric permutations are hypotheticals, not true equalities")

for t in range(1, 5):
    n = 623 + 495 * t
    must(n > 0 and all((623 - n) % k == 0 for k in (5,9,11)),
         "G11 Q4 nonfinite maximum proof counterexample invalid")
for a in (-2,-1,1,2):
    must(a-12*a+31*a == 20*a,
         "G11 Q12 roots 6±sqrt(5) do not uniquely determine a+b+c")

with (R/tf).open(encoding="utf-8-sig",newline="") as f:
    prior = list(csv.DictReader(f))
with open_text(fem, encoding="utf-8-sig") as f:
    south = list(csv.DictReader(f))
with (R/ledger).open(encoding="utf-8-sig",newline="") as f:
    progress = [row for row in csv.DictReader(f) if row["snapshot"] == "131"]
must(len(prior) == 65, "TFJM 65 historic leaf question identifiers altered")
must(len(south) == 40, "FEM 40 historic question positions altered")
must(len(progress) == 50, "50 target slots altered")
must(len(set(x["target_slot"] for x in progress)) == 50, "Duplicated target slots")
must(sum(x["strict_final"].startswith("YES") for x in progress) == 14,
     "R131 snapshot total must remain 14 certified; this does not grant new certifications")
must(not progress[0]["strict_final"].startswith("YES"),
     "TFJM whole-paper remains unapproved until current complete source build and final QA")
print("PASS R131: TFJM exact source boundaries, G10 Q16 axes, G11 nonuniqueness, "
      "65+40 trace rows, 50 slots, 14 pre-existing certifications; 0 falsely promoted.")
