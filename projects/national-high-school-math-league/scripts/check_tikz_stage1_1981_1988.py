#!/usr/bin/env python3
"""Stage 1/6 1981-1988 historical inline TikZ coverage and independent math guards.
This validates figures and status bookkeeping, not original-publication or full PDF approval.
"""
import csv,math,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FIG_IDS={1981:['1981-05'],1982:[],1983:['1983-14'],1984:['1984-02','1984-09','1984-15'],1985:['1985-04','1985-12'],1986:[],1987:['1987-04','1987-10'],1988:['1988-14']}
def eq(a,b):assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-9),(a,b)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def dist(a,b):return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def area(a,b,c):return abs(cross(sub(b,a),sub(c,a)))/2
def check_1983_diagram():
 A=(0,0);B=(12/5,-3/5);C=(6,0);D=(18/5,18/5);E=(18/7,0);M=(3,0);N=(24/5,9/5)
 eq(area(A,B,D)/area(B,C,D),3/4);eq(area(A,B,C)/area(B,C,D),1/4)
 eq(cross(sub(E,B),sub(D,B)),0);eq(cross(sub(E,A),sub(C,A)),0)
 eq(cross(sub(M,B),sub(N,B)),0)
 eq(dist(A,M)/dist(A,C),dist(C,N)/dist(C,D));eq(dist(A,M)/dist(A,C),.5)
def check_1984_diagrams():
 x=.65;y=math.sqrt(1-x*x);eq(x*x+y*y,1)
 A=(3,3.7);B=(0,0);C=(6.5,0);P=(2.7,0)
 F=(3*27/65,3.7*27/65);E=(3+3.5*27/65,3.7*38/65)
 eq(cross(sub(F,P),sub(A,C)),0);eq(cross(sub(E,P),sub(A,B)),0)
 eq(cross(sub(F,A),sub(B,A)),0);eq(cross(sub(E,A),sub(C,A)),0)
 for x,y in ((.5,math.sqrt(.75)),(2,2)):
  assert math.log(math.log(y*y,x),x)>0
 for x,y in ((.5,math.sqrt(.3)),(2,1)):
  inner=math.log(y*y,x)
  assert inner<=0 or math.log(inner,x)<=0
 # 1984-02 original S1 D shading does NOT certify the whole mathematical set.
def check_1985_diagrams():
 m,n=-20/3,4
 for y in (-1,0,1):
  x=-n*y*y/m;eq(m*x+n*y*y,0)
 for x in (-1,0,1):
  y=math.sqrt((1-m*x*x)/n);eq(m*x*x+n*y*y,1)
 m,n=1/1.28**2,1/.68**2
 for y in (-.65,-.3,0,.3,.65):
  x=-n*y*y/m;eq(m*x+n*y*y,0)
 A=(0,0,0);A1=(0,0,1);B=(1,0,0);C=(1,1,0);E=(1,.5,0);F=(0,0,2/3)
 eq(dist(B,E),dist(E,C));eq(dist(A1,F)/dist(F,A),.5)
def check_1987_diagrams():
 yy=-math.sqrt(1-.35*.35);A=(-.35,yy);B=(0,0);C=(.35,yy)
 eq(dist(A,B),1);eq(dist(C,B),1)
 a=(0,0);b=(2,2);c=(4,0);d=(.85,-.85);e=(1.7,0)
 eq(dot(sub(a,b),sub(c,b)),0);eq(dist(a,b),dist(b,c))
 eq(dot(sub(a,d),sub(e,d)),0);eq(dist(a,d),dist(d,e))
 assert not math.isclose(dist(a,b),dist(a,d))
def check_1988_diagram():
 A=(3,4);B=(0,0);C=(3,0)
 P=(3*.9,4*.9);Q=(3*.1,4*.1);W=(3,.5)
 eq(dist(P,Q),4);eq(dist(Q,B)+dist(B,C)+dist(C,W),4)
 eq(dist(W,A)+dist(A,P),4)
def check_repository_stage1_figure_coverage():
 ids=[];figures=[]
 for year,expected in FIG_IDS.items():
  doc=(ROOT/'league-tex/questions'/f'{year}.tex').read_text(encoding='utf8')
  blocks=re.findall(r'\\begin\{rsproblem\}\{([^}]*)\}([\s\S]*?)\\end\{rsproblem\}',doc)
  assert blocks,(year,'no problems')
  for qid,body in blocks:
   ids.append(qid)
   if '\\begin{tikzpicture}' in body or '\\input{league-tex/diagrams/' in body:figures.append(qid)
  assert set(qid for qid,_ in blocks if qid in expected)==set(expected)
 assert len(ids)==110 and len(ids)==len(set(ids))
 # The original ten printed figures remain the historic snapshot. New supplemental
 # figures are registered separately and must not change the original-source count.
 with (ROOT/'data/geometry-figures.csv').open(encoding='utf8',newline='') as f:
  supplemental={x['problem_id'] for x in csv.DictReader(f) if x['stage']=='1' and int(x['year'])<=1988}
 original={p for subset in FIG_IDS.values() for p in subset}
 assert set(figures)==original|supplemental,sorted(figures)
 with (ROOT/'data/tikz-six-chronological-stages.csv').open(encoding='utf8',newline='') as f:
  stages=list(csv.DictReader(f))
 assert len(stages)==6 and sum(int(s['registered_items']) for s in stages)==911
 assert stages[0]['figure_source_presence']=='10/10'
 assert stages[0]['original_image_reopened']=='10/10'
 assert stages[0]['whole_book_xelatex']=='no' and stages[0]['final_approved']=='no'
 with (ROOT/'data/tikz-period-audit.csv').open(encoding='utf8',newline='') as f:
  figs=[row for row in csv.DictReader(f) if row['stage']=='1']
 assert len(figs)==10 and {f['question_id'] for f in figs}==original
 assert all(f['figure_present']=='yes' and f['final_approved']=='no' for f in figs)
 tex=(ROOT/'league-tex/questions/1984.tex').read_text(encoding='utf8')
 d=next(body for q,body in re.findall(r'\\begin\{rsproblem\}\{([^}]*)\}([\s\S]*?)\\end\{rsproblem\}',tex) if q=='1984-02')
 assert 'S1扫描物理第12页' in d and 'gray!22' in d and 'plot[domain=2:1' in d
if __name__=='__main__':
 for name,func in sorted(globals().copy().items()):
  if name.startswith('check_') and callable(func):
   func();print('PASS',name)
 print('Stage1 math/source-figure guard passed; no whole-book/source-license approval.')
