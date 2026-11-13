#!/usr/bin/env python3
"""BWM 2026 source-math regression against the already-existing GitHub Chinese study text.
Does NOT grant translation/republishing permission or certify independent round PDFs.
"""
from pathlib import Path
from math import comb
import csv
R=Path(__file__).resolve().parents[1]
s=(R/"working/library-restored/2026_Germany_BWM_Rounds1_2_8q.tex").read_text(encoding="utf-8")
a,b=s.split("试卷 12｜德国联邦数学竞赛 BWM 2026 · 第二轮",1)
for n in range(1,5):
    assert r"\problem{"+str(n)+"}" in a
    assert r"\problem{"+str(n)+"}" in b
assert a.count(r"\problem{")==4 and b.count(r"\problem{")==4
for st in ("不等于零",r"ab+bc+ca\mid a^2+b^2+c^2",r"180^\circ",
           "周长相等","大于 $2026$","初始数为 $2$"):
    assert st in a,st
for st in ("$2026^{2026}$",r"\sum_{j=0}^{k}\binom{n}{j}",
           "$0<q<1$",r"\textbf{每一个}",r"\textbf{任意矩形}",
           r"\textbf{(a)}",r"\textbf{(b)}"):
    assert st in b,st
# phone number d contributes 10-d counts; missing d in [1,9] uniquely chosen.
assert all(sum(d<t for t in range(1,11))==10-d for d in range(10))
assert all((sum_known+((1-sum_known)%9 or 9)-1)%9==0 for sum_known in range(82))
z=2026;digits=""
while z: z,r=divmod(z,3);digits=str(r)+digits
assert digits=="2210001" and pow(2026,2026,3**len(digits))==2026
for n in range(1,8):
    for k in range(1,10):
        assert sum(comb(n,j) if j<=n else 0 for j in range(k+1))==sum(comb(n,j) for j in range(min(n,k)+1))
with (R/"qa/round135_BWM_2026_8_official_source_QA.csv").open(encoding="utf-8-sig",newline="") as f:
    items=list(csv.DictReader(f))
assert len(items)==8 and set((x["round"],x["official_question"]) for x in items)=={(r,str(n)) for r in ("I","II") for n in range(1,5)}
assert all(x["strict_full_paper"]=="NO_RIGHTS_PENDING" for x in items)
print("PASS BWM original math: 2 rounds * 4 problems, exact modular/base3 and sum indexing; NO publication rights certified")
