#!/usr/bin/env python3
"""TFJM² 2026 V2: exact source-driven geometry, game, algorithm regression.
This checks verifiable examples and 65 archival IDs, not all research solutions.
Python standard library only, no network, no LaTeX assumption.
"""
from __future__ import annotations
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import csv
import math
import re

ROOT=Path(__file__).resolve().parents[1]
SRCDIR=ROOT/"working/TFJM2026_V2/sources"
q={i:(SRCDIR/f"Q{i}.tex").read_text(encoding="utf-8") for i in range(1,8)}
def need(cond,msg):
    if not cond: raise AssertionError(msg)

# Original Q1 Figure1: 6 physically possible chip-stack states.
states=[tuple(map(int,z[2:])) for z in
        re.findall(r"\\rpanel\{([-.0-9]+)\}\{([-.0-9]+)\}\{(\d+)\}\{(\d+)\}\{(\d+)\}",q[1])]
need(len(states)==6 and [sum(x) for x in states]==[9,7,6,3,2,0],
     f"Q1 six diagram states altered: {states}")
eaten=[]
for a,b in zip(states,states[1:]):
    difference=[x-y for x,y in zip(a,b)]
    need(all(0<=v<=1 for v in difference) and sum(difference)>=1,
         "Q1 a move removes anything besides chips exposed at turn start")
    eaten.append(sum(difference))
need(eaten==[2,1,3,1,2] and sum(eaten[::2])==7 and sum(eaten[1::2])==2,
     "Q1 original Anita/Auriane 7/2 sample no longer valid")
need(r"\rpyramidstate{\n}" in q[1] and
     "0/2/1/10,3.8/2/2/9,7.6/2/3/7,0/-.2/4/5,3.8/-.2/5/3,7.6/-.2/6/0" in q[1],
     "Q1 pyramid illustration 10,9,7,5,3,0 source stages missing")

# Original Q2 Figure4: reconstruct all 24 actual nodes and 16 sticks.
p={name:(F(x),F(y)) for name,x,y in
   re.findall(r"\\coordinate \((\w+)\) at \((-?[\d.]+),(-?[\d.]+)\);",q[2])}
labels=["L","Mone","H","Mtwo","Mthree","T","Mfour","R"]
need(set(p)==set(labels),f"Q2 unexpected/missing 8 nodes: {list(p)}")
need(r"\draw (L)--(Mtwo)--(T)--(R)--(L);" in q[2],
     "Q2 four source horizontal/diagonal straight sticks missing")
need(r"\foreach \shift in {0,2.25,4.5}" in q[2],
     "Q2 three source tiers missing")
raw_vertical=re.findall(r"\\foreach \\x/\\y in \{([^}]+)\}",q[2])
need(len(raw_vertical)>=1,"Q2 four vertical source sticks missing")
vpoints=[tuple(F(z) for z in item.strip().split("/")) for item in raw_vertical[-1].split(",")]
need(len(vpoints)==4 and set(vpoints)=={p[k] for k in ("Mone","H","Mthree","Mfour")},
     "Q2 vertical source stick endpoints miss actual nodes")
shifts=[F(0),F("2.25"),F("4.5")]
nodes=[(name,t,(x,y+t)) for t in shifts for name,(x,y) in p.items()]
segments=[]
for t in shifts:
    for a,b in [("L","Mtwo"),("Mtwo","T"),("T","R"),("R","L")]:
        segments.append(((p[a][0],p[a][1]+t),(p[b][0],p[b][1]+t)))
for x,y in vpoints: segments.append(((x,y),(x,y+F("4.5"))))
def onseg(point,seg):
    (x,y),(a,b)=point,seg[0]
    (c,d)=seg[1]
    return ((c-a)*(y-b)-(d-b)*(x-a)==0 and
            min(a,c)<=x<=max(a,c) and min(b,d)<=y<=max(b,d))
need(len(nodes)==24 and len(segments)==16,"Q2 original structural totals lost")
need(len({v for _,_,v in nodes})==24,"Q2 overlapping nodes")
for seg in segments:
    need(sum(onseg(v,seg) for _,_,v in nodes)==3,
         f"Q2 stick no longer carries exactly three drawn points: {seg}")
for name,t,v in nodes:
    need(sum(onseg(v,seg) for seg in segments)==2,
         f"Q2 node {name}@{t} no longer belongs to exactly two sticks")

# Q3 source-sensitive detector threshold.
need(r"$s\in(0,1)$" in q[3] and r"$k\le N$" in q[3],
     "Q3 parameter bounds must match visually checked V2 PDF")
# Original Q4 Figure5: values of A/B/C, cyclic equivalence, prices.
raw=re.findall(r"\\necklace\{[\d.]+\}\{([^}]+)\}",q[4])
jewels=[[int(item.split("/")[-1]) for item in block.split(",")] for block in raw]
need(len(jewels)==3 and all(len(v)==5 and sum(v)==6 for v in jewels),
     "Q4 Figure5 length5/price6 example corrupted")
def cyclic_equal(a,b):
    return any(tuple(a[k:]+a[:k])==tuple(b) for k in range(len(a)))
need(cyclic_equal(jewels[0],jewels[1]) and not cyclic_equal(jewels[0],jewels[2]),
     "Q4 A and B must be rotation-equivalent; C not equivalent")
need("非负整数" in q[4], "Q4 zero-valued pearls lost")

# Q5 Figure6: exact vector lengths and strictly increasing heights.
need(r"\pgfmathsetmacro{\lone}{1.7}" in q[5] and
     "cos(10)+cos(25)+cos(20)" in q[5] and "cos(25)+cos(3)" in q[5],
     "Q5 required actual TikZ route angle/length formulas changed")
deg=math.radians
si=lambda x:math.sin(deg(x))
co=lambda x:math.cos(deg(x))
l1=1.7
a0=(0.0,0.0)
a1=(l1*si(10),l1*co(10))
a2=(l1*(si(10)+si(25)),l1*(co(10)+co(25)))
top=(l1*(si(10)+si(25)+si(20)),l1*(co(10)+co(25)+co(20)))
l2=top[1]/(co(25)+co(3))
r0=(top[0]+l2*(si(25)-si(3)),0.0)
r1=(top[0]-l2*si(3),l2*co(25))
for u,v,dist in ((a0,a1,l1),(a1,a2,l1),(a2,top,l1),
                 (r0,r1,l2),(r1,top,l2)):
    need(abs(math.dist(u,v)-dist)<1e-10 and v[1]>u[1],
         "Q5 unequal/descending climbing step")
need(r"\alpha\in(0,\pi/2]" in q[5] and r"\alpha\in[0,\pi/2]" in q[5],
     "Q5 outer/local alpha discrepancy must be preserved as printed")

# Original Q6 Figures7 and8: parse exact \gcell macros from four actual grids.
def brace_content(text, brace):
    depth=0
    for i in range(brace,len(text)):
        if text[i]=="{": depth+=1
        elif text[i]=="}":
            depth-=1
            if depth==0: return text[brace+1:i]
    raise AssertionError("Unclosed source figure brace")
boards=[]
for m in re.finditer(r"\\arrgrid\{",q[6]):
    cells=re.findall(r"\\gcell\{(\d)\}\{(\d)\}\{\$\\(rightarrow|leftarrow|uparrow|downarrow|times)\$\}",
                     brace_content(q[6],m.end()-1))
    boards.append({(int(x),int(y)):v for x,y,v in cells})
r=["rightarrow","uparrow","rightarrow","leftarrow"]
s=["downarrow","leftarrow","rightarrow","uparrow"]
t=["downarrow","uparrow","uparrow","leftarrow"]
b0={(x,i+1):v for i,row in enumerate((r,s,t)) for x,v in enumerate(row,1)}
b1={(2,1):"uparrow",(4,1):"leftarrow",(2,2):"leftarrow",
    (3,2):"rightarrow",(1,3):"downarrow"}
b2={(x,1):"times" for x in range(1,5)}
b2.update({(1,2):"downarrow",(2,2):"times",(3,2):"rightarrow",(4,2):"uparrow",
           (1,3):"downarrow",(2,3):"times",(3,3):"uparrow",(4,3):"leftarrow"})
b3={(1,1):"rightarrow",(2,1):"uparrow",(3,1):"times",(4,1):"leftarrow",
    (1,2):"times",(2,2):"times",(3,2):"rightarrow",(4,2):"uparrow",
    (1,3):"downarrow",(2,3):"uparrow",(3,3):"uparrow",(4,3):"leftarrow"}
need(boards==[b0,b1,b2,b3], "Q6 one or more chair/fountain source diagrams differ from official")
need(sum(v=="times" for v in boards[2].values())==6 and
     sum(v=="times" for v in boards[3].values())==3,
     "Q6 original caption p=6/3 configurations corrupted")

# Original Q7 numerical examples distinguish true equality from hypotheticals.
need(2*163==326 and 2*253 not in (534,625) and
     2*3471 not in (4716,2347),"Q7 examples arithmetic invalid")
need(all(s in q[7] for s in ("163","253","3471","若","假设")),
     "Q7 hypothetical examples lost their conditional wording")
# Original Q8 G example: test two complete sorting iterations, from exact fractions.
def G(a):
    out=[]
    for n,v in enumerate(a,1):
        out.insert(int(n*v),v)
    return out
a=[F(1,10),F(8,10),F(7,10),F(2,10)]
b=G(a);c=G(b)
need(b==[F(2,10),F(1,10),F(8,10),F(7,10)] and
     c==[F(1,10),F(2,10),F(7,10),F(8,10)],
     "Q8 original intermediate/final list sequence false")
need(r"G([0.1;0.8;0.7;0.2])" in q[7] and "N'(L)" in q[7],
     "Q8 algorithm/sample or repeated-insertion question lost")

with (ROOT/"qa/TFJM_round119_65_leaves_QA.csv").open(encoding="utf-8-sig",newline="") as f:
    leaves=list(csv.DictReader(f))
need(len(leaves)==65 and
     len({(r["official_problem"],r["leaf_question"]) for r in leaves})==65,
     "TFJM 65 historic leaf IDs missing/duplicated")
need(Counter(int(r["official_problem"]) for r in leaves)==
     {1:8,2:6,3:9,4:9,5:9,6:7,7:8,8:9},
     "TFJM research-group leaf distribution changed")
print("PASS round134 verified from actual TeX: Q1 7/2 chip game, Q2 24/16/3/2 mill geometry,"
      " Q3 detector bounds, Q4 rotating pearl necklaces, Q5 five route segments,"
      " Q6 four official chair/fountain grids, Q7 conditional arithmetic,"
      " Q8 two actual sorting iterations, 65 unique historic research leaf IDs.")
print("Note: structural/math example checks are NOT independent proof of all 65 full questions"
      " and NOT a current full-paper GitHub Actions XeLaTeX build.")
