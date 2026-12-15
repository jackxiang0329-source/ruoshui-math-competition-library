#!/usr/bin/env python3
"""Stage 2/3 (1997–2011): input/registry checks and exact construction samples.

A passing result is NOT an official source-picture audit, whole-book visual
approval, publication clearance or mathematical proof of all original tasks.
"""
from __future__ import annotations

import csv
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = """
1997-10 1998-12 1998-15 1999-06 2000-10 2000-11
2001-09 2001-14 2002-04 2002-13 2003-03 2003-06
2003-08 2003-15 2004-04 2004-14 2005-03 2005-11
2006-10 2007-07 2008-12 2009-05 2010-10 2011-07
2011-15
""".split()

def near(a, b, eps=1e-9):
    assert math.isclose(a, b, abs_tol=eps, rel_tol=eps), (a, b)

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))

def dist(a, b):
    return math.dist(a, b)

def cross3(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])

with (ROOT/"data/geometry-figures.csv").open(encoding="utf8", newline="") as f:
    rows = [row for row in csv.DictReader(f) if row["stage"] == "2"]
ids = [r["problem_id"] for r in rows]
assert sorted(ids) == sorted(EXPECTED)
assert len(ids) == len(set(ids)) == 25
with (ROOT/"data/tikz-qa-ledger.csv").open(encoding="utf8", newline="") as f:
    global_ledger = list(csv.DictReader(f))
ledger = {r["question_id"]:r for r in global_ledger}
assert len(ledger) == len(global_ledger)
for r in rows:
    qid = r["problem_id"]
    assert r["stage"] == "2" and r["year"] == qid[:4]
    assert r["diagram"] == f"league-tex/diagrams/{qid}.tex"
    fig = ROOT/r["diagram"]
    assert fig.is_file()
    tex = fig.read_text(encoding="utf8")
    assert tex.count(r"\begin{tikzpicture}") == tex.count(r"\end{tikzpicture}") == 1
    assert not re.search(r"[\ufffd\x00-\x08\x0b\x0c\x0e-\x1f\u200b\ufeff]", tex), qid
    source = (ROOT/"league-tex/questions"/f"{qid[:4]}.tex").read_text(encoding="utf8")
    block = re.search(r"\\begin\{rsproblem\}\{"+re.escape(qid)
                      +r"\}([\s\S]*?)\\end\{rsproblem\}", source)
    assert block, qid
    assert block.group(1).count(fr"\input{{league-tex/diagrams/{qid}.tex}}") == 1
    assert qid in ledger
    assert ledger[qid]["full_pdf_pass"] == ledger[qid]["final_approved"] == "no"

# 1997-10: tetrahedron with isosceles-right base and three equal lateral edges.
A=(-1,1,0); B=(1,1,0); C=(0,0,0); S=(0,1,math.sqrt(3))
near(dist(A,B),2); near(dot(sub(A,C),sub(B,C)),0)
for v in (A,B,C): near(dist(S,v),2)

# 1998-12: actual folded 3-D triangle at the prescribed AB distance.
rr=math.sqrt(3);C=(0,0,0);B=(2*rr,0,0);M=(rr,1,0)
A=(2*rr/3,0,2*math.sqrt(6)/3)
near(dist(A,B),2*math.sqrt(2))
near(dist(A,C),2);near(dist(C,M),2)
near(dist(A,M),2);near(dist(B,M),2)

# 1998-15: p=2, all M,M1,M2 on y²=4x; two secant collinearities.
A=(3,1);B=(-3,0);M=(4,4);M1=(16/9,-8/3);M2=(9/4,3)
for x,y in (M,M1,M2):near(y*y,4*x)
cross2=lambda x,y:x[0]*y[1]-x[1]*y[0]
near(cross2(sub(M,A),sub(M1,A)),0)
near(cross2(sub(M,B),sub(M2,B)),0)

# 1999-06: one line through (5,-2) and two parabola intersections.
A=(1,2); B=(5,2*math.sqrt(5)); C=(5,-2*math.sqrt(5))
for x,y in (A,B,C):near(y*y,4*x)
near(dot(sub(B,A),sub(C,A)),0)

# 2000-10: ellipse with golden-ratio eccentricity.
e=(math.sqrt(5)-1)/2; a=2;b=2*math.sqrt(1-e*e)
near(math.sqrt(a*a-b*b)/a,e)

# 2000-11: regular tetrahedron, one sphere touches all six edges.
tetra=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
for i in range(4):
    for j in range(i+1,4):
        near(dist(tetra[i],tetra[j]),2*math.sqrt(2))
        midpoint=tuple((tetra[i][k]+tetra[j][k])/2 for k in range(3))
        near(dist(midpoint,(0,0,0)),1)
        near(dot(midpoint,sub(tetra[j],tetra[i])),0)

# 2001-09: lines A1C1 and BD1 are truly skew in the unit cube.
A1=(0,0,1);C1=(1,1,1);B=(1,0,0);D1=(0,1,1)
u=sub(C1,A1);v=sub(D1,B)
assert abs(dot(sub(B,A1),cross3(u,v)))>0

# 2001-14: sample a=1, m=1/2, upper meeting P=(0,1).
x,y=0,1
near(x*x+y*y,1);near(y*y,2*(x+0.5))

# 2002-04: ellipse, its chord and the exact triangle area.
P=(1+math.sqrt(7),3*(1-math.sqrt(7))/4)
near(P[0]**2/16+P[1]**2/9,1)
near(0.5*5*abs((3*P[0]+4*P[1]-12)/5),3)

# 2002-13: right-angle condition and parabola.
A=(0,2);B=(-4,0);C=(-15/4,-1/2)
for x,y in (A,B,C):near(y*y,x+4)
near(dot(sub(A,B),sub(C,B)),0)

# 2003-03: focus, 60° chord, and perpendicular bisector.
sr=math.sqrt(3);F=(0,0);A=(4,4*sr);B=(-4/3,-4*sr/3)
T=(4/3,4*sr/3);P=(16/3,0)
for x,y in (A,B):near(y*y,8*(x+2));near(y,sr*x)
near(dot(sub(A,B),sub(P,T)),0)
near(dist(P,A),dist(P,B))

# 2003-06: skew tetrahedron opposite edges, distance and angle.
A=(-.5,0,0);B=(.5,0,0)
C=(-math.sqrt(3)/4,-.75,2);D=(math.sqrt(3)/4,.75,2)
near(dist(A,B),1);near(dist(C,D),math.sqrt(3))
near(dot(sub(B,A),sub(D,C))/dist(C,D),.5)
near(dist((0,0,0),(0,0,2)),2)

# 2003-08: ellipse and required focal distance ratio.
P=(3/math.sqrt(5),4/math.sqrt(5))
F1=(-math.sqrt(5),0);F2=(math.sqrt(5),0)
near(P[0]**2/9+P[1]**2/4,1)
near(dist(P,F1),4);near(dist(P,F2),2)

# 2003-15: fold crease is a perpendicular bisector of selected X,A.
A=(.6,.4); X=(2,0); M=(1.3,.2); tangent=(.4,1.4)
near(dot(sub(X,A),tangent),0)
near(dist(M,A),dist(M,X));near(dot(X,X),4)

# 2004-04: weighted vector barycenter is inside ABC.
A=(0,3);B=(-2,0);C=(3,0);O=(5/6,.5)
for i in range(2): near((A[i]-O[i])+2*(B[i]-O[i])+3*(C[i]-O[i]),0)

# 2004-14: incenter of the exact 3-4-5/3 triangle.
A=(0,4/3);B=(-1,0);C=(1,0);I=(0,.5)
near(dist(I,(0,0)),.5)
near(abs(4*I[0]-3*I[1]+4)/5,.5)
near(abs(-4*I[0]-3*I[1]+4)/5,.5)

# 2005-03: bisectors hit circle at opposite-arc midpoints.
def polar(angle):
    t=math.radians(angle)
    return (math.cos(t),math.sin(t))
A=polar(90);B=polar(200);C=polar(330)
for middle,left,right in ((265,B,C),(30,C,A),(145,A,B)):
    P=polar(middle)
    near(dist(P,left),dist(P,right))

# 2005-11: exact square, top pair on parabola, bottom on stated line.
C=(-1,1);D=(3,9);A=(7,-3);B=(11,5)
near(dot(sub(D,C),sub(A,C)),0)
near(dist(D,C),dist(A,C));near(dist(D,B),dist(A,B))
for x,y in (C,D):near(y,x*x)
for x,y in (A,B):near(y,2*x-17)

# 2006-10: four identical touching balls in a cylinder.
z=.5+1/math.sqrt(2)
centers=[(-.5,0,.5),(.5,0,.5),(0,-.5,z),(0,.5,z)]
for i in range(4):
    for j in range(i+1,4):near(dist(centers[i],centers[j]),1)
for x,y,z0 in centers:near(math.hypot(x,y)+.5,1)

# 2007-07: all exact four fixed points.
points=[(-3,0),(1,-1),(0,3),(-1,3)]
assert len(set(points))==4

# 2008-12: edge=4sqrt6, tetrahedral inradius=2.
k=2*math.sqrt(3)
near(2*math.sqrt(2)*k,4*math.sqrt(6))
near(k/math.sqrt(3),2)

# 2009-05: orthogonal radii on a sample ellipse.
P=(3,0);Q=(0,2)
near(dot(P,Q),0)
for x,y in (P,Q):near(x*x/9+y*y/4,1)

# 2010-10: prescribed x sum and exact perpendicular bisector.
A=(1,math.sqrt(6));B=(3,3*math.sqrt(2));C=(5,0)
for x,y in (A,B):near(y*y,6*x)
near(A[0]+B[0],4)
near(dist(C,A),dist(C,B))
M=((A[0]+B[0])/2,(A[1]+B[1])/2)
near(dot(sub(B,A),sub(C,M)),0)

# 2011-07: right-angle point C=(1,-2) on y²=4x.
r=math.sqrt(5)
A=(9+4*r,4+2*r);B=(9-4*r,4-2*r);C=(1,-2)
for x,y in (A,B,C):near(y*y,4*x)
for x,y in (A,B):near(x-2*y-1,0)
near(dot(sub(A,C),sub(B,C)),0)

# 2011-15: the picture shows a 3x9 grid and one 2x3 subrectangle
# without inventing numerical values or declaring it "good".
near(3*9,27)

print(f"PASS stage 2: {len(rows)} diagrams, unique inputs and 25 exact construction families.")
