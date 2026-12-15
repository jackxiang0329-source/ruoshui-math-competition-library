#!/usr/bin/env python3
"""Sixth chronological stage 2021–2026: 14 independent analytic illustrations.
Not a scan facsimile, whole-volume LaTeX validation or copyright certification.
"""
import csv,math
from pathlib import Path
R=Path(__file__).resolve().parents[1]
IDS="2021-A1-04 2021-A1-06 2021-B07 2022-A1-04 2022-B02 2023-A09 2023-B03 2024-A04 2025-A09 2025-B06 2026-A05 2026-A08 2026-B08 2026-B10".split()
def eq(a,b):
 assert math.isclose(float(a),float(b),abs_tol=1e-9,rel_tol=1e-9),(a,b)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def d(a,b):return math.dist(a,b)
def ang(a,b,c):
 u,v=sub(a,b),sub(c,b)
 return math.degrees(math.acos(dot(u,v)/(d(a,b)*d(c,b))))
def check_2021():
 A=(-1,0);P=(2,3);eq(P[0]**2-P[1]**2/3,1)
 eq((P[1]-A[1])/(P[0]-A[0]),1)
 sq=[(0,0,0),(2,0,0),(2,2,0),(0,2,0)]
 T=(1,1,2);G=tuple((T[i]+sq[1][i]+sq[2][i])/3 for i in range(3))
 for u,v in zip(sq,sq[1:]+sq[:1]):eq(d(u,v),2)
 for x,y in zip(G,(5/3,1,2/3)):eq(x,y)
 eq(d(T,(1,1,0)),2)
 # reflection over y=x-6 maps f(x)=x²/4-3x+3 to y²=4x
 for n in range(-20,21):
  x=n/5;y=x*x/4-3*x+3;X=y+6;Y=x-6
  eq(Y*Y,4*X)
 eq((1/4)*2*(-6),-3)
def check_2022():
 k=(3-math.sqrt(3))/2;A=(0,0);B=(1,0);C=(k,k)
 eq(ang(B,A,C),45);eq(ang(A,B,C),60);eq(ang(A,C,B),75)
 eq(abs(1.5-(-1.5)),3)
 for y in range(-8,9):eq(y*y,6*(y*y/6))
def check_2023():
 A=(.25,1);B=(1,-2);P=(.5,0);Q=(.75,-1)
 for x,y in (A,B):eq(y*y,4*x)
 for i in (0,1):
  eq(P[i],(2*A[i]+B[i])/3);eq(Q[i],(A[i]+2*B[i])/3)
 assert 0<=P[0]<=1 and P[1]==0
 a=1;b=math.sqrt(8)
 eq(math.sqrt(1+(b/a)**2),3)
 eq(math.sqrt(1+(a/b)**2),3/math.sqrt(8))
def check_2024():
 A=(0,0,0);B=(1,0,0);C=(2.5,3*math.sqrt(3)/2,0);P=(0,0,math.sqrt(3))
 for u,v,L in ((A,B,1),(B,P,2),(B,C,3),(C,P,4)):eq(d(u,v),L)
 eq(dot(sub(P,A),sub(B,A)),0);eq(dot(sub(P,A),sub(C,A)),0)
def check_2025():
 P=(-1,0);Q=(2,2*math.sqrt(2));M=tuple((x+y)/2 for x,y in zip(P,Q))
 for x,y in (P,Q,M):eq(y*y,2*x+2*abs(x))
 eq(dot(P,Q),-2)
 F1=(-3,0);F2=(3,0);X=(5,4)
 eq(X[0]**2/45+X[1]**2/36,1)
 eq((X[1]-F1[1])/(X[0]-F1[0]),.5)
 eq((X[1]-F2[1])/(X[0]-F2[0]),2)
def check_2026():
 P=(1,0);Q=(7,12);F=(2,0);N=(-3,1)
 for x,y in (P,Q):eq(x*x-y*y/3,1)
 assert dot(N,P)!=dot(N,Q)
 eq(abs(dot(N,F)-dot(N,P)),abs(dot(N,F)-dot(N,Q)))
 red={"A1-B1","B1-C1","C1-D1","D1-A1","A-A1","B-B1"}
 assert len(red)==6
 assert len(red & {"A-D","D-D1","D1-A1","A-A1"})==2
 r=.25;eq(math.hypot(1-r,1),1+r)
 eq(4*math.pi*r**3/3,math.pi/48)
 A=(9,3);B=(9,-3);P=(9,math.sqrt(3));Q=(3,math.sqrt(3))
 eq(A[1]**2,A[0]);eq(B[1]**2,B[0]);eq(Q[1]**2,Q[0])
 assert B[1]<P[1]<A[1]
 eq(P[1],Q[1]);eq(d(P,Q),d(A,B))
 eq(P[1]/P[0],math.sqrt(3)/9)
def check_repository_wiring_and_provenance():
 def route(q):
  if q.startswith("2021-A1") or q.startswith("2022-A1"):return q[:7]
  return q[:6]
 for q in IDS:
  source=(R/"league-tex/questions"/(route(q)+".tex")).read_text(encoding="utf8")
  fig=(R/"league-tex/diagrams"/(q+".tex")).read_text(encoding="utf8")
  assert f"\\begin{{rsproblem}}{{{q}}}" in source
  assert f"\\input{{league-tex/diagrams/{q}.tex}}" in source
  assert "\\begin{tikzpicture}" in fig and "\\end{tikzpicture}" in fig
 with (R/"data/tikz-qa-ledger.csv").open(encoding="utf8",newline="") as f:
  led=list(csv.DictReader(f))
 ids=[r["question_id"] for r in led]
 assert len(ids)==len(set(ids)) and len(ids)>=74
 assert set(IDS).issubset(set(ids))
 assert all(r["final_approved"]=="no" and r["full_pdf_pass"]=="no" for r in led)
 with (R/"data/tikz-six-chronological-stages.csv").open(encoding="utf8",newline="") as f:
  stages=list(csv.DictReader(f))
 assert len(stages)==6 and sum(int(x["registered_items"]) for x in stages)==911
 assert stages[5]["new_tikz_this_stage"]=="14"
 assert stages[5]["final_approved"]=="no" and stages[5]["whole_book_xelatex"]=="no"
 with (R/"data/tikz-period-audit.csv").open(encoding="utf8",newline="") as f:
  rows=[row for row in csv.DictReader(f) if row["stage"] == "6"]
 assert len(rows)==36 and len({x["question_id"] for x in rows})==36
 assert all(x["final_approved"]=="no" and x["whole_book_pdf"]=="no" for x in rows)
if __name__=="__main__":
 for name,fn in sorted(globals().copy().items()):
  if name.startswith("check_"):fn();print("PASS",name)
 print("Stage6 14 geometry figures and source references tested; not a whole-volume PDF or print-approval gate.")
