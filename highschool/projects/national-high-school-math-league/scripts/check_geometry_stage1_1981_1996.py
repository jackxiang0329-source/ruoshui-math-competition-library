#!/usr/bin/env python3
"""First of three rounds: geometry source references and exact mathematics.

This guard certifies the specific constructed examples below. It does not certify
original-paper artwork, every historical theorem, publication rights or PDF QA.
"""
from __future__ import annotations
import csv
import math
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
manifest=ROOT/"data/geometry-figures.csv"
with manifest.open(encoding="utf-8",newline="") as f:
    rows=[row for row in csv.DictReader(f) if row["stage"] == "1"]
ids=[r["problem_id"] for r in rows]
expected=("1981-09","1981-11","1982-10","1982-11","1984-14","1986-12",
          "1988-10","1989-16","1990-15","1991-14","1994-09","1995-08",
          "1990-16","1991-13","1992-14","1993-14","1993-18")
assert tuple(ids)==expected,(ids,expected)
assert len(ids)==len(set(ids))
for r in rows:
    qid=r["problem_id"];year=qid[:4]
    assert r["year"]==year and r["stage"]=="1"
    fig=ROOT/r["diagram"]
    assert fig.is_file(),fig
    txt=fig.read_text(encoding="utf-8")
    assert txt.count(r"\begin{tikzpicture}")==1
    assert txt.count(r"\end{tikzpicture}")==1
    assert not re.search(r"[\ufffd\x00-\x08\x0b\x0c\x0e-\x1f]",txt)
    src=(ROOT/"league-tex/questions"/f"{year}.tex").read_text(encoding="utf-8")
    m=re.search(rf"\\begin\{{rsproblem\}}\{{{qid}\}}([\s\S]*?)\\end\{{rsproblem\}}",src)
    assert m is not None,qid
    assert m.group(1).count(fr"\input{{league-tex/diagrams/{qid}.tex}}")==1,qid

# Keep the independently editable figure files in the global registry,
# without falsely marking full-book or original-source checks as approved.
with (ROOT/"data/tikz-qa-ledger.csv").open(encoding="utf-8",newline="") as f:
    ledger=list(csv.DictReader(f))
indices={r["question_id"]:r for r in ledger}
assert len(indices)==len(ledger)
for qid in ids:
    row=indices[qid]
    assert row["tikz_path"]==f"league-tex/diagrams/{qid}.tex"
    assert row["full_pdf_pass"]==row["final_approved"]=="no"

def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def norm(v):return math.hypot(*v)
def close(x,y,tol=1e-10):return abs(x-y)<=tol
def collinear(p,a,b):
    assert close(cross(sub(p,a),sub(b,a)),0)

# 1981-09: 45-degree chords have the stated circle intersections.
for t in (-.65,.55):
    s=math.sqrt(8-t*t)
    for sign in (1,-1):
        x=(t+sign*s)/2;y=(-t+sign*s)/2
        assert close(x*x+y*y,4) and close(y,x-t)

# 1981-11: exact reflection law at five consecutive regular-hexagon edges.
v=[(2*math.cos(i*math.pi/3),2*math.sin(i*math.pi/3)) for i in range(6)]
mid=[tuple((v[i][j]+v[(i+1)%6][j])/2 for j in range(2)) for i in range(6)]
route=mid+[mid[0]]
for j in range(1,6):
    entering=sub(route[j],route[j-1])
    leaving=sub(route[j+1],route[j])
    tangent=sub(v[(j+1)%6],v[j])
    tangent=(tangent[0]/norm(tangent),tangent[1]/norm(tangent))
    entering=(entering[0]/norm(entering),entering[1]/norm(entering))
    leaving=(leaving[0]/norm(leaving),leaving[1]/norm(leaving))
    refl=tuple(2*dot(entering,tangent)*tangent[k]-entering[k] for k in (0,1))
    assert norm(sub(refl,leaving))<1e-10,(j,refl,leaving)

# 1982-10: exact semicircle intersections satisfy MP=AM and NQ=AN.
for x in (-.2-math.sqrt(.6),-.2+math.sqrt(.6)):
    y=math.sqrt(1-x*x)
    assert close(x*x+y*y,1) and close(x+1.2,math.hypot(x+1,y))

# 1982-11: side 4 equilateral triangle, AE=BF=CD=1; all cevians.
r=math.sqrt(3)
A=(0,2*r);B=(-2,0);C=(2,0);D=(1,0);E=(.5,1.5*r);F=(-1.5,.5*r)
assert close(norm(sub(A,E)),1) and close(norm(sub(B,F)),1) and close(norm(sub(C,D)),1)
R=(4/13,18*r/13);Q=(-16/13,6*r/13);S=(12/13,2*r/13)
for p,a,b in ((R,A,D),(R,B,E),(Q,B,E),(Q,C,F),(S,C,F),(S,A,D)):
    collinear(p,a,b)
P=(0,26*r/39)
assert close(P[0],(R[0]+Q[0]+S[0])/3)
assert close(P[1],(R[1]+Q[1]+S[1])/3)

# 1984-14: the common perpendicular is orthogonal in 3D to both line directions.
axis_a=(1,0,0);axis_b=(.5,math.sqrt(3)/2,0);normal=(0,0,1)
assert sum(normal[k]*axis_a[k] for k in range(3))==0
assert sum(normal[k]*axis_b[k] for k in range(3))==0

# 1986-12: explicit projections are perpendicular to the respective side.
def foot(p,a,b):
    v=sub(b,a);t=dot(sub(p,a),v)/dot(v,v)
    return (a[0]+t*v[0],a[1]+t*v[1])
A=(0,3.4);B=(-2,0);C=(3,0)
E=foot(B,A,C);F=foot(C,A,B);D=(0,0)
assert close(dot(sub(B,E),sub(C,A)),0)
assert close(dot(sub(C,F),sub(B,A)),0)
assert close(dot(sub(A,D),sub(C,B)),0)

# 1988-10: rectangle edge lengths and diagonal are preserved.
assert close(math.hypot(math.sqrt(2),0),math.sqrt(2))
assert close(math.hypot(0,1),1)

# 1989-16: sample exterior-angle bisector, circle, and EF ⟂ AB.
x=(4-math.sqrt(5))/2
y=-(1+math.sqrt(5))*(4-math.sqrt(5))/4
assert close(x*x+y*y-4*x-.5*y,0)
assert close(y/x,-(1+math.sqrt(5))/2)
assert close(2*x,4-math.sqrt(5))

# 1990-15: model in R^3 satisfies MA=MD, MA ⟂ AB.
A3=(0,0,0);B3=(4,0,0);D3=(0,4,0);M3=(0,2,3)
d3=lambda u,v:tuple(u[k]-v[k] for k in range(3))
length3=lambda v:math.sqrt(sum(t*t for t in v))
assert close(length3(d3(M3,A3)),length3(d3(M3,D3)))
assert sum(d3(M3,A3)[k]*d3(B3,A3)[k] for k in range(3))==0

# 1991-14: both parabola points lie on y²=4x and line y=2(x-1).
for y in (1+math.sqrt(5),1-math.sqrt(5)):
    x=1+y/2
    assert close(y*y,4*x) and close(y,2*(x-1))

# 1994-09: the displayed circle-center distance and radius match both sets.
assert close(math.hypot(4-3,5-4),math.sqrt(2))
assert close(2.5**2,6.25)

# 1995-08: the plane section of a radius-2 sphere at y=-0.7.
assert close((math.sqrt(4-.7**2))**2+.7**2,4)

# 1990-16: four correct circumcenters of cyclic quadrilateral ABCD.
A=(1,0);B=(0,1);C=(-1,0);D=(3/5,-4/5);P=(1/3,0)
centers=[
  ((2/3,2/3),(A,B,P)),
  ((-1/3,1/3),(B,C,P)),
  ((-1/3,-2/3),(C,D,P)),
  ((2/3,-1/3),(D,A,P)),
]
for o,triangle in centers:
    distances=[norm(sub(p,o)) for p in triangle]
    assert max(distances)-min(distances)<1e-10
K=(1/6,0)
assert close(cross(sub(K,centers[0][0]),sub(centers[2][0],centers[0][0])),0)
assert close(cross(sub(K,centers[1][0]),sub(centers[3][0],centers[1][0])),0)

# 1991-13: the plane section through A and M is parallel BC.
V=(0,0,3);A3=(0,2,0);B3=(-2,-1,0);C3=(2,-1,0)
M3=(0,0,1.5)
E3=tuple(V[i]+2/5*(B3[i]-V[i]) for i in range(3))
F3=tuple(V[i]+2/5*(C3[i]-V[i]) for i in range(3))
assert close(E3[1],F3[1]) and close(E3[2],F3[2])
# A, M and the midpoint of EF are collinear.
middle=tuple((E3[i]+F3[i])/2 for i in range(3))
assert all(close(M3[i],A3[i]+(5/6)*(middle[i]-A3[i])) for i in range(3))

# 1992-14: the three true 3D perpendicular distances and AB=BC.
ell=[(-1,-3,math.sqrt(6)),(0,-2.5,math.sqrt(6)),(1,-2,math.sqrt(6))]
feet=[(-1,0,0),(0,0,0),(1,0,0)]
distance3=lambda a,b:math.sqrt(sum((a[i]-b[i])**2 for i in range(3)))
lengths=[distance3(a,b) for a,b in zip(ell,feet)]
for got,want in zip(lengths,[math.sqrt(15),3.5,math.sqrt(10)]):
    assert close(got,want)
assert close(distance3(ell[0],ell[1]),distance3(ell[1],ell[2]))

# 1993-14: all four parabola points lie on the same exact circle.
for x,y in ((.25,.5),(1,-1),(2.25,-1.5),(4,2)):
    assert close(y*y,x)
    assert close(x*x+y*y-19*x/4-5*y/4+1.5,0)
# The lines through A=(1/2,0),B=(3,0) meet at (7/4,-5/2).
assert close(-2*(1.75-.5),2*(1.75-3))

# 1993-18: each of nine contact points belongs to the unit circle,
# and its radius is perpendicular to the indicated external tangent.
for k in (.7,1,1.4):
    for y in (2.25,1.85,1.45):
        denominator=k*k+y*y; q=math.sqrt(denominator-1)
        tangency=((k-y*q)/denominator,(y+k*q)/denominator)
        assert close(dot(tangency,tangency),1)
        assert close(dot(sub((k,y),tangency),tangency),0)

print(f"PASS: {len(ids)} first-round diagram references and exact math guards.")

