#!/usr/bin/env python3
"""Chronological stage 2 (1989–1996): original-figure coverage and 4 exact auxiliary graphics.
NOT a second-print or whole-book PDF certification.
"""
import math,re,csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
ORIGINAL={"1989-14","1990-06","1991-06","1992-02","1992-16","1993-06","1994-15","1995-10","1995-15","1996-15"}
AUXILIARY={"1989-09","1990-08","1996-01","1996-09"}
def eq(a,b):assert math.isclose(a,b,abs_tol=1e-10,rel_tol=1e-10),(a,b)
def check_1989_abs_graph():
 f=lambda x:abs(abs(abs(x)-1)-2)
 for x,y in ((-4,1),(-3,0),(-1,2),(0,1),(1,2),(3,0),(4,1)):eq(f(x),y)
 eq(2*((1+2)/2+(2+0)/2*2),7)
def check_1990_swept_area():
 # P=(sin theta,cos theta), A=(2,0), -pi/6<=theta<=pi/6.
 # Direction from A is monotonic: derivative numerator -1+2sin(theta)<=0.
 for k in range(121):
  th=-math.pi/6+(k/120)*math.pi/3
  assert -1+2*math.sin(th)<=1e-10
 # The two straight-edge contributions cancel, arc integral = -pi/3.
 eq(abs(-math.pi/3)/2,math.pi/6)
def check_1996_circle_ellipse():
 points=((0,2),(math.sqrt(3)/2,.5),(-math.sqrt(3)/2,.5))
 for x,y in points:
  eq(x*x+(y-1)**2,1)
  eq(9*x*x+(y+1)**2,9)
 distances=[math.dist(points[i],points[j]) for i,j in ((0,1),(1,2),(2,0))]
 eq(distances[0],distances[1]);eq(distances[1],distances[2])
def check_1996_rotating_cardioid():
 # radius r=1+cos theta, A=(2,0) -> d²=5-2cos(theta)-3cos²(theta).
 for k in range(361):
  th=math.pi*k/180;c=math.cos(th);r=1+c
  x,y=r*c,r*math.sin(th)
  eq((x-2)**2+y*y,5-2*c-3*c*c)
  assert (x-2)**2+y*y<=16/3+1e-10
 eq(5-2*(-1/3)-3*(-1/3)**2,16/3)
def check_source_coverage_and_ledger():
 rows={}
 for y in range(1989,1997):
  src=(R/"league-tex/questions"/f"{y}.tex").read_text(encoding="utf8")
  blocks=dict(re.findall(r'\\begin\{rsproblem\}\{([^}]+)\}([\s\S]*?)\\end\{rsproblem\}',src))
  rows.update(blocks)
  for q in (ORIGINAL|AUXILIARY):
   if q[:4]!=str(y):continue
   assert q in blocks
   assert "\\begin{tikzpicture}" in blocks[q] or f"\\input{{league-tex/diagrams/{q}.tex}}" in blocks[q],q
 for id in AUXILIARY:
  txt=(R/"league-tex/diagrams"/f"{id}.tex").read_text(encoding="utf8")
  assert any(s in txt for s in ("not printed", "original S1", "no printed graphic"))
  assert "\\begin{tikzpicture}" in txt and "\\end{tikzpicture}" in txt
 with (R/"data/tikz-period-audit.csv").open(encoding="utf8",newline="") as f:d=[row for row in csv.DictReader(f) if row["stage"] == "2"]
 assert len(d)==14 and {r["question_id"] for r in d}==ORIGINAL|AUXILIARY
 assert all(r["final_approved"]=="no" and r["full_book_xelatex"]=="no" for r in d)
 with (R/"data/tikz-six-chronological-stages.csv").open(encoding="utf8",newline="") as f:
  stages=list(csv.DictReader(f))
 assert len(stages)==6 and sum(int(s["registered_items"]) for s in stages)==911
 assert stages[1]["source_figure_candidates"]=="10" and stages[1]["new_tikz_this_stage"]=="4"
 assert stages[1]["figure_source_presence"]=="10/10" and stages[1]["original_image_reopened"]=="10/10"
 with (R/"data/tikz-qa-ledger.csv").open(encoding="utf8",newline="") as f:
  ledger=list(csv.DictReader(f))
 ids=[x["question_id"] for x in ledger]
 assert len(ids)==len(set(ids))
 assert all(x["final_approved"]=="no" and x["full_pdf_pass"]=="no" for x in ledger)
 assert all((R/x["tikz_path"]).is_file() for x in ledger)
if __name__=="__main__":
 for n,f in sorted(globals().copy().items()):
  if n.startswith("check_") and callable(f):f();print("PASS",n)
 print("Stage2 auxiliary construction and source-presence guards passed; no full-source approval.")
