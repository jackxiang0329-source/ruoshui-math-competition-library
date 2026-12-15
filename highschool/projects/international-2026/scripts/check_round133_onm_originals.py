#!/usr/bin/env python3
"""2026 ONM original-problem semantic anchors; checks the GITHUB study files only."""
from __future__ import annotations
from pathlib import Path
import csv

from read_archive import open_text

R=Path(__file__).resolve().parents[1]
D=R/"working"
src={
 "XI":(D/"ONM2026_G11_study_draft.tex").read_text(encoding="utf-8"),
 "XII":(D/"ONM2026_G12_study_draft.tex").read_text(encoding="utf-8"),
}
def need(t,s,desc):
    if s not in t:
        raise AssertionError(desc+" missing: "+s)
for grade,content in src.items():
    for n in range(1,5):
        need(content,r"\section*{第"+str(n)+"题",grade+f" Q{n}")
    assert content.count(r"\section*{第")==4
    need(content,r"\end{document}",grade+" standalone TeX")

for item,desc in [
("f_n(x)<h(x)<g_n(x)","strict pointwise squeeze"),
("g_n(x)-f_n(x)","vanishing upper-lower gap"),
("a_0\\ne0","nonzero polynomial constant"),
("a_m\\ne0","nonzero polynomial leading"),
("AB=BA","matrix commutativity target"),
("s>1","original convex-function exponent"),
("t\\ge1","original extension all exponents"),
("2026\\times2026","exact matrix dimensions"),
("1013","exact half-rank threshold")
]:
    need(src["XI"],item,"G11 "+desc)
for item,desc in [
("OP\\le n","closed lattice disk"),
("a_n}{n^2}","asymptotic normalization"),
("无平方因子","squarefree natural group order"),
("\\varphi(n)","Euler totient inequality"),
("\\frac{|A|}{p}","nilpotent upper cardinal count"),
("幂零元素","nilpotent element definition"),
("\\int_x^y","integral direction"),
("互异","every unequal x and y")
]:
    need(src["XII"],item,"G12 "+desc)

with open_text("qa/round133_ONM_G11_G12_8_official_source_QA.csv", encoding="utf-8-sig") as f:
    qa=list(csv.DictReader(f))
assert len(qa)==8 and len({(x["grade"],x["question"]) for x in qa})==8
assert all("CURRENT_GITHUB_SHA_NOT_COMPILED" in x["tex_current_git_build_status"] for x in qa)
print("PASS ONM: 8 source-grounded problem keys across G11 and G12. "
      "No source-byte-identical GitHub build or public translation licence claimed.")
