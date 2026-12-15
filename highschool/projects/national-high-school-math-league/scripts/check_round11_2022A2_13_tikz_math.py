#!/usr/bin/env python3
"""2022-A2-13 independently analytic source-consistent sample, not original image approval."""
import math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def xy(a):a=math.radians(a);return (math.cos(a),math.sin(a))
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def dist(a,b):return math.hypot(*sub(a,b))
def close(a,b):assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-9),(a,b)
def check_2022_A2_13():
 A,B,C,D,E=[xy(x) for x in (0,100,180,200,260)]
 s,c=math.sin(math.radians(10)),math.cos(math.radians(10))
 P=(-s,0);Q=(1,-2*c);Ap=(-1-2*s,2*c)
 W=((1-s)/2,-c)
 r=dist(W,A)
 T=(2*W[0]*W[0]/dot(W,W)-1,2*W[0]*W[1]/dot(W,W))
 for X in (A,B,C,D,E,T):close(dot(X,X),1)
 close(dist(A,B),dist(B,D));close(dist(B,C),dist(C,E))
 for X,u,v in ((P,A,C),(P,B,E),(Q,D,E)):close(cross(sub(X,u),sub(v,u)),0)
 close(cross(sub(Q,A),sub(E,B)),0)
 for X in (A,P,Q,T):close(dist(X,W),r)
 theta=(math.degrees(math.atan2(T[1],T[0]))+360)%360
 assert 200<theta<260
 M=((A[0]+Ap[0])/2,(A[1]+Ap[1])/2)
 close(cross(sub(M,B),sub(C,B)),0)
 close(dot(sub(A,Ap),sub(C,B)),0)
 # Independently derive circle through A',B,P and test T.
 X,Y,Z=Ap,B,P
 vx,vy=sub(Y,X);ux,uy=sub(Z,X)
 v=(dot(Y,Y)-dot(X,X))/2
 u=(dot(Z,Z)-dot(X,X))/2
 den=vx*uy-vy*ux
 assert abs(den)>1e-6
 center=((v*uy-vy*u)/den,(vx*u-v*ux)/den)
 close(dist(T,center),dist(X,center))
 assert not (-1e-8<T[1]<1e-8), "T must not collapse onto A or P"
def check_tikz_entry():
 qid="2022-A2-13"
 src=(ROOT/"league-tex/questions/2022-A2.tex").read_text(encoding="utf8")
 dia=(ROOT/"league-tex/diagrams/2022-A2-13.tex").read_text(encoding="utf8")
 assert f'\\begin{{rsproblem}}{{{qid}}}' in src
 assert f'\\input{{league-tex/diagrams/{qid}.tex}}' in src
 assert '\\begin{tikzpicture}' in dia
 assert "not original scan facsimile" in dia
if __name__=="__main__":
 check_2022_A2_13();print("PASS analytic geometry")
 check_tikz_entry();print("PASS file references")
 print("No claim of full-book XeLaTeX, source facsimile or final approval.")
