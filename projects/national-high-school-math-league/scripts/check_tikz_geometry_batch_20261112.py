#!/usr/bin/env python3
"""Five independently accurate TikZ example regressions; NOT S2 source or PDF approval."""
import math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def eq(x,y):assert math.isclose(x,y,rel_tol=1e-9,abs_tol=1e-9),(x,y)
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def sq(a):return dot(a,a)
def norm(a):return math.sqrt(sq(a))
def col(p,a,b):return cross(sub(p,a),sub(b,a))
def test_2016():
 p=16/15;t=.75;P=(.6,1.6);Q=(-.6,0.)
 eq(P[1]**2,4*p*P[0]);eq(t*P[1],P[0]+p*t*t);eq(t*Q[1],Q[0]+p*t*t)
 eq(norm(sub(P,Q)),2)
 for u in ((3+math.sqrt(73))/40,(3-math.sqrt(73))/40):
  center=(P[0]-8*u,P[1]+3*u);radius=math.sqrt(73)*abs(u)
  eq(norm(sub(P,center)),radius);eq(center[1],radius);eq(dot(sub(P,center),P),0)
def test_2018_ellipse():
 A=(-3.,0.);B=(3.,0.);C=(0.,2.);P=(2.4,1.2)
 Q=(9*math.sqrt(10)/10,math.sqrt(10)/5);R=(-3/math.sqrt(10),6/math.sqrt(10));M=(-.3,.6)
 for x,y in (P,Q,R):eq(x*x/9+y*y/4,1)
 eq(cross(Q,sub(P,A)),0)
 eq(M[0],(A[0]+P[0])/2);eq(M[1],(A[1]+P[1])/2);eq(cross(R,M),0)
 assert dot(R,M)>0
 z=sorted((sq(Q),sq(R),sq(sub(B,C))));eq(z[0]+z[1],z[2])
def test_2018_circle():
 A=(0.,6.);B=(-3.,0.);C=(3.,0.);D=(.6,4.8);E=(15.,0.);F=(1.5,4.5)
 eq(norm(sub(A,B)),norm(sub(A,C)))
 eq(norm(sub(A,D))/norm(sub(D,C)),norm(sub(B,C))/(2*norm(sub(C,E))))
 eq(col(D,A,C),0);eq(col(F,D,E),0);assert 0<(F[0]-D[0])/(E[0]-D[0])<1
 eq(dot(sub(F,A),sub(F,B)),0)
 for X in (B,C,D,F):eq(sq(sub(X,(0.,1.5))),45/4)
def test_2019_cube():
 t=(3-math.sqrt(3))/2
 for x,y,z in ((0,0,0),(1,1,0),(t,0,1),(1,1-t,1)):eq(x-y-t*z,0)
 volume=(1-t+t*t/3)/2
 eq(volume,.25);eq(1-volume,.75);eq(t/(1-t),math.sqrt(3))
def test_2020_circle():
 s=math.sqrt(2);A=(3.,0.);B=(3/s,3/s);C=(0.,3.);D=(-3/s,3/s);E=(-3.,0.)
 Q=(-1.5+3*s/4,3*s/4);P=(6-9*s/2,12-15*s/2)
 for X in (A,B,C,D,E):eq(sq(X),9)
 angles=[math.atan2(y,x) for x,y in (A,B,C,D,E)]
 for i in range(3):eq(angles[i+2]-angles[i],math.pi/2)
 eq(col(Q,B,E),0);eq(col(P,A,D),0);eq(col(P,C,Q),0)
 assert 0<(P[0]-A[0])/(D[0]-A[0])<1
 assert 0<(P[0]-C[0])/(Q[0]-C[0])<1
 def angle(x,y):return math.acos(max(-1,min(1,dot(x,y)/(norm(x)*norm(y)))))
 eq(angle(sub(P,A),sub(Q,A)),angle(sub(P,E),sub(Q,E)))
def test_2017_three_circles():
 A=(0.,4.);B=(-3.,0.);C=(3.,0.);I=(0.,1.5)
 P=(-60/13,27/13);Q=(-1.5,4.5);R=(-2.4,1.8);N=(-2.25,2.25)
 eq(norm(sub(A,B)),norm(sub(A,C)))
 eq(norm(sub(A,P)),5)
 eq(norm(sub(I,B)),norm(sub(I,Q)))
 eq(norm(sub(N,B)),norm(sub(N,I)));eq(norm(sub(N,B)),norm(sub(N,P)))
 eq(norm(sub(N,B)),norm(sub(N,Q)))
 eq(col(R,I,P),0);eq(col(R,B,Q),0)
 eq(dot(sub(B,R),sub(C,R)),0)
def test_2020_incenter_arc():
 A=(-3.,0.);B=(0.,4.);C=(3.,0.);I=(0.,1.5)
 M=(0.,2.75);P=(1.5,0.);H=(-.625,2.125);Q=(-2.5,2.75)
 eq(norm(sub(A,B)),norm(sub(C,B)))
 eq(norm(sub(A,P))/norm(sub(P,C)),3)
 eq(M[1],(B[1]+I[1])/2)
 eq(col(P,I,H),0);assert H[1]>I[1]
 eq(dot(sub(M,H),sub(P,H)),0)
 center=(0.,.875)
 for X in (A,B,C,Q):eq(sq(sub(X,center)),(25/8)**2)
 eq(dot(sub(B,H),sub(Q,H)),0)
def test_source_links():
 for qid,file in (('2016-11','2016'),('2018-B11','2018-B'),('2018-B13','2018-B'),('2019-A07','2019-A'),('2020-B12','2020-B'),('2017-A12','2017-A'),('2020-A12','2020-A')):
  tex=(ROOT/'league-tex/questions'/f'{file}.tex').read_text()
  dia=(ROOT/'league-tex/diagrams'/f'{qid}.tex').read_text()
  assert f'\\begin{{rsproblem}}{{{qid}}}' in tex
  assert f'\\input{{league-tex/diagrams/{qid}.tex}}' in tex
  assert '\\begin{tikzpicture}' in dia and 'Independent' in dia
if __name__=='__main__':
 for name,fn in sorted(globals().copy().items()):
  if name.startswith('test_') and callable(fn):fn();print('PASS',name)
 print('Constructed examples verified. Not original-image or whole-book approval.')
