#!/usr/bin/env python3
"""Math invariants for five new R11 TikZ illustrations; NOT original facsimile or full-PDF approval."""
import math,csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def eq(x,y):assert math.isclose(x,y,rel_tol=1e-9,abs_tol=1e-9),(x,y)
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def dot(u,v):return u[0]*v[0]+u[1]*v[1]
def cross(u,v):return u[0]*v[1]-u[1]*v[0]
def dist(a,b):return math.hypot(*sub(a,b))
def col(p,a,b):return cross(sub(p,a),sub(b,a))
def angle(a,b,c):
 u,v=sub(a,b),sub(c,b)
 return math.acos(max(-1,min(1,dot(u,v)/(math.hypot(*u)*math.hypot(*v)))))
def cyclic(a,b,c,d):
 pts=[(x,y,x*x+y*y,1) for x,y in (a,b,c,d)]
 p,q,r,s=pts
 def d3(rows):
  a,b,c=rows
  return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
 return sum((-1)**i*p[i]*d3([[z[j] for j in range(4) if j!=i] for z in (q,r,s)]) for i in range(4))
def check_2021_B12():
 t=math.sqrt(2);A=(0,3);B=(-3,0);C=(3,0);I=(0,3*(t-1))
 P=(3/t-3,3/t);Q=(3-3/t,3/t);X=(-3/t,3/t);Y=(3/t,3/t)
 eq(dist(A,I),3*(2-t));eq(dot(sub(P,I),sub(B,A)),0);eq(dot(sub(Q,I),sub(C,A)),0)
 for z in (A,B,C,X,Y):eq(dist(z,(0,0)),3)
 assert X[0]<P[0]<Q[0]<Y[0]
 eq(cyclic(B,I,P,X),0);eq(cyclic(C,I,Q,Y),0)
def check_2022_A_and_B12():
 A=(-1,0);B=(4/5,3/5);C=(1,0);D=(3/5,-4/5);O=(0,0)
 P=(3/4,1/4);X=(2/5,1/5);Y=(-3/10,1/10)
 for Z in (A,B,C,D):eq(dist(Z,O),1)
 eq(dot(sub(A,B),sub(C,B)),0);eq(dot(sub(A,D),sub(C,D)),0)
 eq(col(P,B,D),0);eq(col(X,A,P),0);eq(col(Y,A,P),0)
 for Z in (X,Y):assert 0<dist(A,Z)<dist(A,P)
 eq(angle(A,P,B),2*angle(C,P,D))
 eq(angle(A,X,B),2*angle(A,D,B))
 eq(angle(A,Y,D),2*angle(A,B,D))
 eq(angle(A,P,C),angle(B,P,C))
 eq(cyclic(A,O,X,B),0);eq(cyclic(A,Y,O,D),0)
 eq(dist(B,D),2*dist(X,Y))
def check_2022_A1_13():
 A=(2,5);B=(0,0);C=(6,0);H=(2,8/5);M=(3,0);P=(1,0)
 D=(150/41,120/41);E=(24/29,60/29)
 Q=(E[0]+(D[0]-E[0])/6,E[1]+(D[1]-E[1])/6)
 k=6/dist(D,E)
 T=k/(1+k)
 Rr=(P[0]+T*(Q[0]-P[0]),P[1]+T*(Q[1]-P[1]))
 L=(2-(Rr[1]-5)*(Rr[1]-8/5)/(Rr[0]-2),Rr[1])
 eq(dot(sub(D,B),sub(C,A)),0);eq(dot(sub(E,C),sub(B,A)),0)
 eq(col(H,B,D),0);eq(col(H,C,E),0)
 assert 0<P[0]<M[0]<C[0]
 eq(col(Q,E,D),0);eq(col(Rr,P,Q),0)
 eq(dist(B,P)/dist(E,Q),k);eq(dist(C,P)/dist(D,Q),k);eq(dist(P,Rr)/dist(Q,Rr),k)
 eq(dot(sub(L,A),sub(Rr,H)),0);eq(dot(sub(L,Rr),sub(A,H)),0)
 middle=((L[0]+Rr[0])/2,(L[1]+Rr[1])/2)
 eq(col(middle,Q,M),0)
def check_2023_A12():
 A=(-1,0);B=(1,0);T=(0,1);P=(3/5,4/5)
 O=(-1/4,1/4);C=(2/5,7/10);D=(2/5,-1/5);K=(3/4,1/4)
 for Z in (A,T,C,D):eq(dist(Z,O),math.sqrt(10)/4)
 for Z in (A,T,P,B):eq(dist(Z,(0,0)),1)
 eq(col(C,A,P),0);assert C[1]>0>D[1] and C[0]==D[0] and dist(A,C)<dist(A,P)
 eq(dist(K,C),dist(K,D));eq(dist(K,D),dist(K,P));eq(cyclic(T,D,P,K),0)
 eq(col(K,T,B),0);eq(K[1],O[1])
def check_repo_links():
 ids={"2021-B12":"2021-B","2022-A12":"2022-A","2022-A1-13":"2022-A1","2022-B12":"2022-B","2023-A12":"2023-A"}
 for q,year in ids.items():
  t=(R/"league-tex/questions"/f"{year}.tex").read_text(encoding="utf-8")
  diagram = "2022-AB12-circle.tex" if q in {"2022-A12", "2022-B12"} else f"{q}.tex"
  d=(R/"league-tex/diagrams"/diagram).read_text(encoding="utf-8")
  assert f"\\begin{{rsproblem}}{{{q}}}" in t and f"\\input{{league-tex/diagrams/{diagram}}}" in t
  assert "\\begin{tikzpicture}" in d and "\\end{tikzpicture}" in d
 with (R/"data/tikz-qa-ledger.csv").open(encoding="utf8") as f:rows=list(csv.DictReader(f))
 ids=[x["question_id"] for x in rows]
 assert len(ids)==len(set(ids))
 for x in rows:
  assert (R/x["tikz_path"]).exists()
  assert x["full_pdf_pass"]=="no" and x["final_approved"]=="no"
if __name__=="__main__":
 for name,f in sorted(list(globals().items())):
  if name.startswith("check_") and callable(f):
   f();print("PASS",name)
 print("Not original facsimile, source rights, or whole-book PDF final review.")
