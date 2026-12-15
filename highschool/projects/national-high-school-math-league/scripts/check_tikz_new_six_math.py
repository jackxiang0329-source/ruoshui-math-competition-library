#!/usr/bin/env python3
"""Six R9/R10 figures, with a corrected TRUE 2019-B14 cyclicity guard; not full PDF/rights certification."""
import math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def eq(a,b):assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-9),(a,b)
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def col(p,a,b):return cross(sub(p,a),sub(b,a))
def length(v):return math.hypot(*v)
def dist(a,b):return length(sub(a,b))
def angle(a,b,c):return math.acos(max(-1,min(1,dot(sub(a,b),sub(c,b))/(dist(a,b)*dist(c,b)))))
def check_2014_tangents():
 t=math.sqrt(10);A=(1,4);B=(-3,0);C=(3,0);O=(0,1)
 D=(-3+3*t/5,-9*t/5);E=(3-3*t/5,-9*t/5)
 F=(-3-9*t/5,-9*t/5);G=(3+9*t/10,-9*t/5)
 M=(1-t,-12+3*t);N=(7-8*t/5,12-24*t/5)
 for X in (A,B,C):eq(dist(X,O),t)
 eq(dot(sub(D,B),sub(B,O)),0);eq(dot(sub(E,C),sub(C,O)),0)
 eq(dist(B,D),6);eq(dist(C,E),6)
 for X,a,b in ((F,A,B),(F,D,E),(G,A,C),(G,D,E),(M,C,F),(M,B,D),(N,C,E),(N,B,G)):eq(col(X,a,b),0)
 eq(dist(A,M),dist(A,N))
def check_2015_two_circles():
 A=(0,4);B=(-3,0);C=(3,0);P=(0,-9/4);K=(0,1.5)
 D=(15/8,1.5);E=(-33/37,24/37);F=(-15/11,24/11)
 O=(0,7/8);U=(15/16,-3/8);r=15*math.sqrt(5)/16
 for X in (A,B,C,P):eq(dist(X,O),25/8)
 for X in (K,P,C,D,E):eq(dist(X,U),r)
 for X,a,b in ((K,A,P),(D,A,C),(E,B,D),(F,P,E),(F,A,B)):eq(col(X,a,b),0)
 eq(abs(col(K,B,A))/dist(A,B),K[1])
 eq(angle(A,B,C),2*angle(F,C,B))
def check_2017_tangent_midpoints():
 # S2 original image p.254: D is the UPPER arc midpoint, not lower one.
 A=(7/8,31/8);B=(-3,0);C=(3,0);D=(0,4);O=(0,7/8)
 P=(-100/23,744/161);Q=(4,24/7)
 X=(3333/1927,4464/1927);Y=(-1317/1927,4464/1927)
 T=(72/193,2232/1351)
 for W in (A,B,C,D):eq(dist(W,O),25/8)
 assert D[1]>A[1]
 for W in (P,Q):eq(col(W,A,D),0)
 eq(dot(sub(P,B),sub(B,O)),0);eq(dot(sub(Q,C),sub(C,O)),0)
 for W,a,b in ((X,B,Q),(X,A,C),(Y,C,P),(Y,A,B),(T,B,Q),(T,C,P)):eq(col(W,a,b),0)
 midpoint=((X[0]+Y[0])/2,(X[1]+Y[1])/2)
 eq(col(midpoint,A,T),0)
def check_2018_incircle():
 r=math.sqrt(10);A=(-1,4);B=(-3,0);C=(3,0);O=(0,1);M=(0,0)
 D=(0,1+r);E=(0,1-r)
 S=6+4*math.sqrt(2)+2*math.sqrt(5)
 I=((-6-12*math.sqrt(2)+6*math.sqrt(5))/S,24/S)
 t=(7-I[0]-2*I[1])/10
 F=(-1-2*t,4-4*t);G=(-1+4/(3+r),0)
 alpha=(2*r-5)/(F[0]+2*F[1]-2+2*r)
 N=(alpha*F[0],E[1]+alpha*(F[1]-E[1]))
 for W in (A,B,C,D,E):eq(dist(W,O),r)
 assert dist(A,B)<dist(A,C)
 eq(dist(B,M),dist(M,C));eq(dist(I,F),I[1])
 for W,a,b in ((F,A,B),(G,A,E),(G,B,C),(N,E,F)):eq(col(W,a,b),0)
 eq(dot(sub(N,B),sub(A,B)),0)
 assert 0<alpha<1
def check_2019_two_circumcircles():
 A=(0,0);B=(3,4);C=(-6,8);M=(-1.5,6);U=(0,16/3);P=(0,8/3)
 D=(867/481,-644/481);E=(-582/481,2576/481)
 V=(43/18,4/3);W=(-59/9,4/3)
 eq(dist(A,B)/dist(A,C),dist(B,U)/dist(U,C))
 eq(col(U,B,C),0);eq(col(P,A,U),0)
 for H in (A,B,P,D):eq(dist(H,V),dist(A,V))
 for H in (A,C,P,E):eq(dist(H,W),dist(A,W))
 eq(col(D,P,M),0);eq(col(E,P,M),0)
def check_2019_source_cyclicity():
 # S2 printed theorem is correct; former difference-of-powers test was invalid.
 A=(0,0);B=(1,0);C=(3,0);D=(5,0);E=(9,0);P=(3,3)
 t=(6*math.sqrt(3)-2)/13;u=10/13
 K=(1+2*t,3*t);L=(5-2*u,3*u)
 eq(dist(B,C),dist(C,D));eq(dist(B,C)**2,dist(A,B)*dist(D,E))
 eq(dist(P,B),dist(P,D))
 assert 0<t<1 and 0<u<1
 eq(col(K,B,P),0);eq(col(L,D,P),0)
 eq(dist(B,K)/dist(K,E),dist(B,C)/dist(C,E))
 eq(dist(A,L)/dist(L,D),dist(A,C)/dist(C,D))
 for W in (A,K,L,E):
  eq(W[0]**2+W[1]**2-9*W[0]+6*W[1],0)
 # Old check compared the following raw values and falsely claimed a counterexample:
 def old_proxy(W):return W[0]*(W[0]-9)+W[1]**2
 assert old_proxy(K)!=old_proxy(L)
 eq(old_proxy(K)/K[1],old_proxy(L)/L[1])
def check_source_links():
 refs={'2014-13':'2014','2015-14':'2015','2017-B14':'2017-B',
       '2018-A13':'2018-A','2019-A12':'2019-A','2019-B14':'2019-B'}
 for qid,year in refs.items():
  tex=(ROOT/'league-tex/questions'/f'{year}.tex').read_text(encoding='utf8')
  fig=(ROOT/'league-tex/diagrams'/f'{qid}.tex').read_text(encoding='utf8')
  assert f'\\begin{{rsproblem}}{{{qid}}}' in tex
  assert f'\\input{{league-tex/diagrams/{qid}.tex}}' in tex
  assert '\\begin{tikzpicture}' in fig and '\\end{tikzpicture}' in fig
if __name__=='__main__':
 for name,fn in sorted(globals().copy().items()):
  if name.startswith('check_') and callable(fn):
   fn();print('PASS',name)
 print('All seven guards passed; not original-image, rights, full-PDF or final approval.')
