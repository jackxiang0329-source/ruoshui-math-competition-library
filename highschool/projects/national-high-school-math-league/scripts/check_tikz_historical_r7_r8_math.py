#!/usr/bin/env python3
"""R7/R8 historical exact figure regressions. NOT original-image or full-PDF approval."""
import math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def eq(a,b): assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-9),(a,b)
def sub(a,b): return a[0]-b[0],a[1]-b[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def col(p,a,b):return cross(sub(p,a),sub(b,a))
def dist(a,b):return math.dist(a,b)
def angle(a,b,c):
 u,v=sub(a,b),sub(c,b)
 return math.acos(max(-1,min(1,dot(u,v)/(math.hypot(*u)*math.hypot(*v)))))
def check_2005_tetra():
 a=(math.sqrt(2),0,0);b=(1/math.sqrt(2),1/math.sqrt(2),0)
 c=(0,0,0);d=(math.sqrt(2),0,1)
 area=abs((a[0]-c[0])*(b[1]-c[1])-(a[1]-c[1])*(b[0]-c[0]))/2
 eq(area*1/3,1/6);eq(angle(a,c,b),math.pi/4)
 eq(dist(a,d)+dist(b,c)+dist(a,c)/math.sqrt(2),3)
def check_2005_tangent_arc():
 t=math.sqrt(34)
 a=(0,0);b=(5,0);c=(0,3);d=(3,0)
 e=(9/t,-15/t);f=(-9/t,15/t);o=(2.5,1.5)
 i=(15/(8+t),15/(8+t));j=(15/(8-t),15/(8-t))
 for x in (a,b,c):eq(dist(x,o),t/2)
 eq(dot(sub(e,a),sub(a,o)),0);eq(dot(sub(f,a),sub(a,o)),0)
 for x in (d,e,f):eq(dist(a,x),3)
 eq(col(i,d,f),0);eq(col(j,d,e),0)
def check_2007_two_centers():
 a=(-1,4);b=(-3,0);c=(3,0);d=(-1,0);p=(-1,2)
 e=(0,3);f=(-9/5,12/5);o1=(-2,1);o2=(1,1)
 eq(dot(sub(p,e),sub(a,c)),0);eq(dot(sub(p,f),sub(a,b)),0)
 eq(dot(sub(a,d),sub(c,b)),0)
 for x in (b,d,f):eq(dist(x,o1),dist(b,o1))
 for x in (c,d,e):eq(dist(x,o2),dist(c,o2))
 # Circle through o1, o2, e has center (-1/2,7/4).
 center=(-.5,1.5)
 for x in (o1,o2,e,f):eq(dist(x,center),dist(o1,center))
def check_2010_extended_lines():
 a=(0,4);b=(-3,0);c=(3,0);o=(0,7/8)
 k=(-.5,0);d=(-11/20,-2/5)
 m=(-231/65,-48/65);n=(165/43,-48/43)
 for x in (a,b,c):eq(dist(x,o),25/8)
 for u,v in zip(sub(d,a),sub(k,a)):eq(u,1.1*v)
 for x,p,q in ((m,a,b),(m,c,d),(n,a,c),(n,b,d)):eq(col(x,p,q),0)
 assert k!=(0,0)
def check_2011_cyclic_midpoints():
 a=(1,0);b=(.5,math.sqrt(3)/2);c=(-1,0);d=(.5,-math.sqrt(3)/2)
 p=(0,0);q=(.5,0)
 for x in (a,b,c,d):eq(dist(x,(0,0)),1)
 for u,v,w in ((p,a,c),(q,b,d)):
  eq(u[0],(v[0]+w[0])/2);eq(u[1],(v[1]+w[1])/2)
 eq(angle(b,p,a),angle(d,p,a))
 eq(angle(a,q,b),angle(c,q,b))
def check_2012_two_circumcenters():
 a=(0,0);b=(6,8);c=(-3,4)
 m=(12/5,32/5);n=(-12/7,32/7)
 o1=(25/12,75/16);o2=(146/105,219/70)
 assert dist(a,b)>dist(a,c)
 eq(col(m,b,c),0);eq(col(n,b,c),0)
 eq(angle(b,a,m),angle(c,a,n))
 for x in (a,b,c):eq(dist(x,o1),dist(a,o1))
 for x in (a,m,n):eq(dist(x,o2),dist(a,o2))
 eq(o2[0]/o1[0],584/875);eq(o2[1]/o1[1],584/875)
def check_tex_links():
 for qid,year in (('2005-10','2005'),('2005-16','2005'),('2007-16','2007'),
                  ('2010-12','2010'),('2011-12','2011'),('2012-12','2012')):
  tex=(ROOT/'league-tex/questions'/f'{year}.tex').read_text(encoding='utf-8')
  fig=(ROOT/'league-tex/diagrams'/f'{qid}.tex').read_text(encoding='utf-8')
  assert f'\\begin{{rsproblem}}{{{qid}}}' in tex
  assert f'\\input{{league-tex/diagrams/{qid}.tex}}' in tex
  assert '\\begin{tikzpicture}' in fig and '\\end{tikzpicture}' in fig
if __name__=='__main__':
 for k,v in sorted(globals().copy().items()):
  if k.startswith('check_') and callable(v):
   v();print('PASS',k)
 print('Mathematical example guards passed; not original visual, final PDF or legal approval.')
