#!/usr/bin/env python3
"""Stage 5 2013-2020 ten exact auxiliary figures. Does not certify original art or full PDF."""
import math,re,csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
IDS="2013-04 2014-05 2015-06 2016-05 2017-A03 2017-B11 2018-A02 2018-B06 2019-A10 2020-A02".split()
def eq(a,b):assert math.isclose(float(a),float(b),rel_tol=1e-9,abs_tol=1e-9),(a,b)
def vsub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def distance(a,b):return math.dist(a,b)
def check_2013_2014_pyramids():
 A=(0,0,0);B=(1,0,0);C=(.5,math.sqrt(3)/2,0)
 G=(.5,math.sqrt(3)/6,0);P=(.5,math.sqrt(3)/6,math.sqrt(2))
 for u,v in ((A,B),(B,C),(C,A)):eq(distance(u,v),1)
 for u in (A,B,C):eq(distance(u,P),math.sqrt(7/3))
 eq(distance(P,G),math.sqrt(2))
 A=(0,0,0);B=(1,0,0);C=(1,1,0);D=(0,1,0);P=(.5,.5,1/math.sqrt(2))
 for u,v in ((A,B),(B,C),(C,D),(D,A)):eq(distance(u,v),1)
 for u in (A,B,C,D):eq(distance(u,P),1)
def check_2015_two_diamond_regions():
 f=lambda x,y:abs(x)+3*abs(y)-6
 g=lambda x,y:3*abs(x)+abs(y)-6
 for x,y in ((5,0),(0,5),(-5,0),(0,-5),(1,0),(0,1),(1.5,1.5)):
  assert ((f(x,y)*g(x,y)<=0)==(((f(x,y)<=0)!=(g(x,y)<=0)) or f(x,y)*g(x,y)==0))
 for x,y in ((2,0),(0,2),(-2,0),(0,-2),(1.5,1.5),(-1.5,-1.5)):eq(f(x,y)*g(x,y),0)
 for x,y in ((6,0),(0,2)):eq(f(x,y),0)
 for x,y in ((2,0),(0,6)):eq(g(x,y),0)
def check_2016_cone():
 A=(-1,0,0);B=(-.5,math.sqrt(3)/2,0);C=(1,0,0);P=(0,0,1)
 eq(distance(A,B),1);eq(distance(A,C),2);eq(distance(A,P),math.sqrt(2))
 eq(dot(vsub(A,B),vsub(C,B)),0)
def check_2017_ellipse_circle():
 P=(3/math.sqrt(2),math.sqrt(5))
 eq(P[0]**2/9+P[1]**2/10,1)
 assert P[0]>0 and P[1]>0
 eq(10-9,1)
 Q=((7-math.sqrt(15))/2,(1-math.sqrt(15))/2)
 S=((7+math.sqrt(15))/2,(1+math.sqrt(15))/2)
 for x,y in (Q,S):
  eq((x-4)**2+y*y,8);eq(y,x-3)
 eq((-2)**2,4*1)
 assert Q[0]!=S[0]
def check_2018_annulus_parabola():
 eq(math.degrees(math.atan(math.sqrt(3)/1)),60)
 eq(math.degrees(math.atan(math.sqrt(3)/3)),30)
 eq(math.pi*(3*3-1),8*math.pi)
 K=(1,math.sqrt(2))
 M=((3+2*math.sqrt(2))/2,math.sqrt(2)+1)
 N=((3-2*math.sqrt(2))/2,math.sqrt(2)-1)
 for x,y in (K,M,N):eq(y*y,2*x)
 eq(K[0]-math.sqrt(2)*K[1],-1)
 for x,y in (M,N):eq(x-math.sqrt(2)*y,-.5)
 assert M!=N
def check_2019_unique_circle_tangency():
 radius=4*math.sqrt(3)/9
 T=(1/3,2/math.sqrt(3));O=(1,radius)
 eq((T[0]-1)**2+(T[1]-radius)**2,radius**2)
 eq(T[1]**2,4*T[0])
 eq(-((T[0]-1)/(T[1]-radius)),math.sqrt(3))
 def rad(y):return y**3/32+y/4+1/(2*y)
 eq(rad(T[1]),radius)
 eq(3*T[1]**4+8*T[1]**2-16,0)
 for y in (.1,.8,1,1.5,2,3,6):assert rad(y)>radius
def check_2020_ellipse_foci():
 A=(math.sqrt(3),0);B=(0,1);F1=(-math.sqrt(2),0);F2=(math.sqrt(2),0)
 eq(dot(vsub(F1,A),vsub(F2,A))+dot(vsub(F1,B),vsub(F2,B)),0)
 eq(3-1,2)
def check_repo_links_and_ledger():
 qcount=0
 for yr in ("2013","2014","2015","2016","2017-A","2017-B","2018-A","2018-B","2019-A","2019-B","2020-A","2020-B"):
  src=(R/"league-tex/questions"/(yr+".tex")).read_text(encoding="utf8")
  blocks=dict(re.findall(r'\\begin\{rsproblem\}\{([^}]+)\}([\s\S]*?)\\end\{rsproblem\}',src))
  qcount+=len(blocks)
  for id in IDS:
   if not id.startswith(yr):continue
   assert id in blocks,id
   assert f"\\input{{league-tex/diagrams/{id}.tex}}" in blocks[id],id
 assert qcount==180
 for id in IDS:
  s=(R/"league-tex/diagrams"/(id+".tex")).read_text(encoding="utf8")
  assert "\\begin{tikzpicture}" in s and "\\end{tikzpicture}" in s
 with (R/"data/tikz-qa-ledger.csv").open(encoding="utf8") as f:ledger=list(csv.DictReader(f))
 q=[x["question_id"] for x in ledger]
 assert len(q)==len(set(q)) and len(q)>=60
 assert all(x["final_approved"]=="no" and x["full_pdf_pass"]=="no" for x in ledger)
 assert all((R/x["tikz_path"]).is_file() for x in ledger)
 with (R/"data/tikz-six-chronological-stages.csv").open(encoding="utf8") as f:stage=list(csv.DictReader(f))
 assert len(stage)==6 and sum(int(a["registered_items"]) for a in stage)==911
 assert stage[4]["new_tikz_this_stage"]=="11" and stage[4]["final_approved"]=="no"
if __name__=="__main__":
 for n,f in sorted(globals().copy().items()):
  if n.startswith("check_") and callable(f):f();print("PASS",n)
 print("Stage5 mathematical-only and source-link checks; NOT original-art or whole-book approval.")
