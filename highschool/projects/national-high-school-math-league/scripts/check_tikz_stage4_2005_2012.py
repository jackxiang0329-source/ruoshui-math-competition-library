#!/usr/bin/env python3
"""Chronological stage4 2005–2012: exact math for eight auxiliary figures.
Checks do NOT certify original print, full-volume PDF, alternate editions or rights.
"""
import math,csv,re
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
AUX="2005-15 2006-04 2007-14 2008-13 2009-03 2010-07 2011-06 2012-01".split()
PRINTED="2005-04 2005-10 2005-16 2006-16 2007-01 2007-05 2007-12 2007-16 2007-17 2008-15 2008-16 2009-12 2010-12 2011-11 2011-12 2012-11 2012-12".split()
def near(a,b,eps=1e-9):
 assert math.isclose(a,b,rel_tol=eps,abs_tol=eps),(a,b)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def dist(a,b):return math.dist(a,b)
def check_2005_parabola_tangent():
 A=(F(1),F(1));B=(F(0),F(-1));C=(F(2),F(4));D=(F(1,2),F(0))
 E=(F(9,7),F(13,7));G=(F(3,4),F(7,8));P=(F(1),F(4,3))
 for x,y in (A,C):assert y==x*x
 for x,y in (B,D):assert y==2*x-1
 assert E==(A[0]+F(2,7)*(C[0]-A[0]),A[1]+F(2,7)*(C[1]-A[1]))
 assert G==(B[0]+F(3,8)*(C[0]-B[0]),B[1]+F(3,8)*(C[1]-B[1]))
 assert F(2,5)+F(3,5)==1
 assert cross(sub(P,C),sub(D,C))==0 and cross(sub(P,E),sub(G,E))==0
def check_2006_right_prism_perpendicular():
 A=(0,0,0);B=(1,0,0);C=(0,1,0);A1=(0,0,1);B1=(1,0,1);C1=(0,1,1)
 G=(.5,0,1);E=(0,1,.5);D=(0,.25,0);H=(.5,0,0)
 for u,v in ((A,B),(A,C),(A,A1)):near(dist(u,v),1)
 near(dot(sub(D,G),sub(H,E)),0)
 near(dist(A1,G),dist(G,B1));near(dist(C,E),dist(E,C1))
 assert 0<D[1]<1 and 0<H[0]<1
def check_2007_secant_and_two_tangents():
 x1=F(4,3);x2=F(4)
 f=lambda x:x+1/x
 l=lambda x:F(13,16)*x+1
 assert f(x1)==l(x1) and f(x2)==l(x2)
 m1=1-1/x1**2;m2=1-1/x2**2
 T=(F(2),F(19,8))
 assert T[1]==f(x1)+m1*(T[0]-x1)
 assert T[1]==f(x2)+m2*(T[0]-x2)
def check_2008_absolute_sine_three_intersections():
 t=4.493409457909028
 k=-math.sin(t)/t
 near(math.tan(t),t,1e-8);near(k,.21723362821122166)
 near(abs(math.sin(t)),k*t);near(-math.cos(t),k)
 lo,hi=2.,math.pi
 for _ in range(80):
  mid=(lo+hi)/2
  if math.sin(mid)-k*mid>0:lo=mid
  else:hi=mid
 assert 0<(lo+hi)/2<math.pi<t<2*math.pi
 assert k*2*math.pi>1
def check_2009_triangle_strip_overlap():
 P=[(.5,0),(.5,.5),(1,1),(1.5,.5),(1.5,0)]
 area=abs(sum(u[0]*v[1]-v[0]*u[1] for u,v in zip(P,P[1:]+P[:1])))/2
 near(area,.75)
 for x,y in P:
  assert y>=0 and y<=x and y<=2-x and .5<=x<=1.5
def check_2010_nine_equal_prism_edges():
 a=(0,0,0);b=(1,0,0);c=(.5,math.sqrt(3)/2,0)
 ap=(0,0,1);bp=(1,0,1);cp=(.5,math.sqrt(3)/2,1)
 p=(.5,math.sqrt(3)/2,.5)
 for u,v in ((a,b),(b,c),(c,a),(a,ap),(b,bp),(c,cp),(ap,bp),(bp,cp),(cp,ap)):
  near(dist(u,v),1)
 near(dist(c,p),dist(p,cp))
def check_2011_three_sixty_degree_angles():
 d=(0,0,0);a=(3,0,0);b=(1.5,3*math.sqrt(3)/2,0)
 c=(1,1/math.sqrt(3),math.sqrt(8/3))
 near(dist(d,a),3);near(dist(d,b),3);near(dist(d,c),2)
 for u,v in ((a,b),(b,c),(c,a)):
  near(dot(u,v)/(dist(u,d)*dist(v,d)),.5)
def check_2012_projection_dot_product():
 p=(2,3);a=(2.5,2.5);b=(0,3)
 near(p[1],p[0]+2/p[0]);near(a[1],a[0]);near(b[0],0)
 near(dot(sub(p,a),(1,1)),0)
 near(dot(sub(p,b),(0,1)),0)
 near(dot(sub(p,a),sub(p,b)),-1)
def check_files_and_stage4_ledger():
 seen=[]
 for y in range(2005,2013):
  src=(ROOT/"league-tex/questions"/f"{y}.tex").read_text(encoding="utf8")
  blocks=dict(re.findall(r'\\begin\{rsproblem\}\{([^}]*)\}([\s\S]*?)\\end\{rsproblem\}',src))
  seen.extend(blocks)
  for q in AUX+PRINTED:
   if not q.startswith(str(y)):continue
   assert q in blocks,q
   assert "\\begin{tikzpicture}" in blocks[q] or f"\\input{{league-tex/diagrams/{q}.tex}}" in blocks[q],q
 assert len(seen)==132 and len(seen)==len(set(seen))
 for q in AUX:
  fig=(ROOT/"league-tex/diagrams"/(q+".tex")).read_text(encoding="utf8")
  assert "\\begin{tikzpicture}" in fig and "\\end{tikzpicture}" in fig
  assert "Independent" in fig or "independent" in fig or "Auxiliary" in fig
 with (ROOT/"data/tikz-period-audit.csv").open(encoding="utf8") as f:rows=[row for row in csv.DictReader(f) if row["stage"] == "4"]
 assert len(rows)==25 and {x["question_id"] for x in rows}==set(AUX+PRINTED)
 assert all(x["final_approved"]=="no" and x["whole_book_pdf"]=="no" for x in rows)
 with (ROOT/"data/tikz-six-chronological-stages.csv").open(encoding="utf8") as f:stages=list(csv.DictReader(f))
 assert len(stages)==6 and sum(int(x["registered_items"]) for x in stages)==911
 assert stages[3]["source_figure_candidates"]=="17"
 assert stages[3]["figure_source_presence"]=="17/17"
 assert stages[3]["new_tikz_this_stage"]=="8" and stages[3]["final_approved"]=="no"
 with (ROOT/"data/tikz-qa-ledger.csv").open(encoding="utf8") as f:ledger=list(csv.DictReader(f))
 ids=[x["question_id"] for x in ledger]
 assert len(ids)==len(set(ids)) and len(ids)>=49
 assert all((ROOT/x["tikz_path"]).is_file() and x["final_approved"]=="no" for x in ledger)
if __name__=="__main__":
 for name,fn in sorted(globals().copy().items()):
  if name.startswith("check_") and callable(fn):
   fn();print("PASS",name)
 print("Eight mathematical auxiliary diagram checks; no official original/full-book approval.")
