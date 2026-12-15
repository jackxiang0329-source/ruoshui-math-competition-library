#!/usr/bin/env python3
"""S2 physical pages 78/105/254/301/353; 4 figures, 1 corrected false-positive source-claim guard.
Independent geometry and reproducible source-reference checks, NOT whole-book PDF approval.
"""
import math,csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def eq(a,b):
 assert math.isclose(a,b,rel_tol=2e-9,abs_tol=2e-9),(a,b)
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(t,a):return t*a[0],t*a[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def col(p,a,b):return cross(sub(p,a),sub(b,a))
def dist(a,b):return math.hypot(*sub(a,b))
def angle(a,b,c):
 u,v=sub(a,b),sub(c,b)
 return math.acos(max(-1,min(1,dot(u,v)/(math.hypot(*u)*math.hypot(*v)))))
def cyclic(a,b,c,d):
 x0,y0=a
 rows=[(x-x0,y-y0,x*x+y*y-x0*x0-y0*y0) for x,y in (b,c,d)]
 x,y,z=rows
 w=(y[1]*z[2]-y[2]*z[1],y[2]*z[0]-y[0]*z[2],y[0]*z[1]-y[1]*z[0])
 return sum(a*b for a,b in zip(x,w))
def check_2006_ellipse_four_arcs():
 A=(0,3);B0=(1,0);B1=(-1,0);t=(18-2*math.sqrt(5))/19
 C0=(t,3-3*t);C1=(-t,3-3*t)
 for C in (C0,C1):eq(C[0]**2/2+C[1]**2,1)
 eq(col(C0,A,B0),0);eq(col(C1,A,B1),0)
 P0=add(A,mul(1.4,sub(B0,A)))
 r0=dist(B0,P0);Q0=add(B0,mul(r0/dist(B0,C1),sub(B0,C1)))
 r1=dist(C1,Q0);P1=add(C1,mul(r1/dist(A,B1),sub(A,B1)))
 r2=dist(B1,P1);Q1=add(B1,mul(r2/dist(B1,C0),sub(C0,B1)))
 r3=dist(C0,Q1);P0p=add(C0,mul(r3/dist(A,B0),sub(B0,A)))
 eq(dist(P0p,P0),0);eq(cyclic(P0,Q0,Q1,P1),0)
 for center,r,X,Y in ((B0,r0,P0,Q0),(C1,r1,Q0,P1),(B1,r2,P1,Q1),(C0,r3,Q1,P0)):
  eq(dist(center,X),r);eq(dist(center,Y),r)
 eq(col(P0,B0,C0),0)
 assert P0[0]>1 and Q1[0]>1 and P1[1]>A[1]
def check_2008_exact_original_numeric_conditions():
 A=(0,1);B=(0,-1);C=(1,0);D=(1,1);E=(-math.sqrt(3)/2,-.5)
 for X in (A,B,C,E):eq(math.hypot(*X),1)
 eq(dot(sub(D,A),A),0);eq(dot(sub(D,C),C),0)
 eq(dist(A,E)/dist(A,B),math.sqrt(3)/2)
 eq(dist(B,C)/dist(E,C),math.sqrt(3)-1)
 eq(2*angle(E,C,B),angle(E,C,A))
 eq(dist(A,C),math.sqrt(2))
 P=(2/3,1/3);eq(col(P,A,C),0);eq(col(P,B,D),0)
 assert angle(A,B,C)+angle(A,D,C)<math.pi
def check_2017_upper_arc_replaces_wrong_lower_arc():
 O=(0,7/8);A=(7/8,31/8);B=(-3,0);C=(3,0);D=(0,4)
 P=(-100/23,744/161);Q=(4,24/7)
 X=(3333/1927,4464/1927);Y=(-1317/1927,4464/1927)
 T=(72/193,2232/1351)
 for W in (A,B,C,D):eq(dist(O,W),25/8)
 assert D[1]>A[1] and D[1]>B[1] and D[1]>C[1]
 for W in (P,Q):eq(col(W,A,D),0)
 eq(dot(sub(P,B),sub(B,O)),0);eq(dot(sub(Q,C),sub(C,O)),0)
 for W,U,V in ((X,B,Q),(X,A,C),(Y,C,P),(Y,A,B),(T,B,Q),(T,C,P)):eq(col(W,U,V),0)
 M=((X[0]+Y[0])/2,(X[1]+Y[1])/2);eq(col(M,A,T),0)
def check_2021_two_circles_original_conditions():
 A=(0,12);B=(-9,0);C=(5,0);D=(-1.5,0)
 X=(-9/10,24/5);Y=(-39/50,144/25)
 P=(-171/775,4032/775);Q=(-65493/146120,-66051/36530)
 O1=(-64293/15500,451611/248000);O2=(2219/1550,81339/49600)
 R1=math.sqrt(330382452933/12300800000);R2=math.sqrt(7588440197/492032000)
 eq(dist(A,B),15);eq(dist(A,C),13)
 eq(dist(B,D)/dist(D,C),15/13)
 for W in (X,Y):eq(col(W,A,D),0)
 eq(angle(A,B,X),angle(A,C,Y))
 eq(col(P,B,X),0);eq(col(P,C,Y),0)
 assert dist(B,P)>dist(B,X) and dist(C,P)<dist(C,Y)
 for W in (B,P,Y,Q):eq(dist(O1,W),R1)
 for W in (C,P,X,Q):eq(dist(O2,W),R2)
 eq(col(Q,A,P),0)
def check_2019_printed_cyclicity():
 # S2 p.301 angles exactly as transcribed, and the conclusion is TRUE.
 # Prior false positive used F(K)-F(L) for F=x^2+y^2-9x;
 # points on one circle need F(K)/yK=F(L)/yL, not F(K)=F(L).
 A=(0,0);B=(1,0);C=(3,0);D=(5,0);E=(9,0);P=(3,3)
 t=(6*math.sqrt(3)-2)/13;u=10/13
 K=(1+2*t,3*t);L=(5-2*u,3*u)
 eq(dist(B,C),dist(C,D));eq(dist(B,C)**2,dist(A,B)*dist(D,E))
 eq(dist(P,B),dist(P,D))
 assert 0<t<1 and 0<u<1
 eq(dist(B,K)/dist(K,E),dist(B,C)/dist(C,E))
 eq(dist(A,L)/dist(L,D),dist(A,C)/dist(C,D))
 eq(cyclic(A,K,L,E),0)
 for W in (A,K,L,E):
  eq(W[0]**2+W[1]**2-9*W[0]+6*W[1],0)
 # This nonzero quantity was INCORRECTLY interpreted as non-concyclicity.
 def old_proxy(W):return W[0]*(W[0]-9)+W[1]**2
 eq(old_proxy(K)-old_proxy(L),108*(2-math.sqrt(3))/13)
 assert old_proxy(K)-old_proxy(L)>2
 eq(old_proxy(K)/K[1],old_proxy(L)/L[1])
def check_repo_figure_wiring_and_ledger():
 for q,year in (("2006-16","2006"),("2008-16","2008"),("2017-B14","2017-B"),("2021-A1-12","2021-A1")):
  source=(R/"league-tex/questions"/f"{year}.tex").read_text(encoding="utf8")
  diagram=(R/"league-tex/diagrams"/f"{q}.tex").read_text(encoding="utf8")
  assert f"\\begin{{rsproblem}}{{{q}}}" in source
  assert f"\\input{{league-tex/diagrams/{q}.tex}}" in source
  assert "\\begin{tikzpicture}" in diagram
 with (R/"data/tikz-qa-ledger.csv").open(encoding="utf8") as fh:rows=list(csv.DictReader(fh))
 ids=[row["question_id"] for row in rows]
 assert len(ids)==len(set(ids))
 for row in rows:
  assert (R/row["tikz_path"]).is_file()
  assert row["final_approved"]=="no" and row["full_pdf_pass"]=="no"
if __name__=="__main__":
 for name,f in sorted(globals().copy().items()):
  if name.startswith("check_") and callable(f):
   f();print("PASS",name)
 print("Independent math/source-topology checks are not original-image or full-PDF final approval")
