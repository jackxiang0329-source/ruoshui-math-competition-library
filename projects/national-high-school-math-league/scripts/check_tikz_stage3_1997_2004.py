#!/usr/bin/env python3
"""Chronological TikZ stage3 1997–2004 math/source-figure coverage guard.
This test does NOT certify an official original print, whole PDF, or source rights.
"""
import csv,math,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
ORIGINAL=set("1997-02 1997-14 1997-16 1998-05 1999-16 2000-16 2001-12 2001-15 2001-16 2002-06 2002-09 2002-14 2002-16 2003-02 2003-16 2004-09".split())
ADDED=set("1998-11 1999-14 2000-03 2001-07 2002-06 2004-07 2004-12".split())
def eq(a,b):assert math.isclose(a,b,abs_tol=1e-9,rel_tol=1e-9),(a,b)
def check_1998_ellipse_parabola():
 for x,y in ((0,0),(math.sqrt(3),1.5),(-math.sqrt(3),1.5)):
  eq(x*x+4*(y-1)**2,4)
  eq(x*x,2*y)
def check_1999_ellipse():
 for x,y in ((0,4),(5,0),(-5,0)):eq(x*x/25+y*y/16,1)
 eq(25-16,3*3)
def check_2000_hyperbola_equilateral():
 a=(-1,0);b=(2,math.sqrt(3));c=(2,-math.sqrt(3))
 for x,y in (a,b,c):eq(x*x-y*y,1)
 eq(math.dist(a,b),math.dist(b,c))
 eq(math.dist(a,c),math.dist(b,c))
def check_2001_polar_to_cartesian():
 for deg in range(0,360,3):
  th=math.radians(deg);r=1/(2-math.cos(th))
  x,y=r*math.cos(th),r*math.sin(th)
  eq((x-1/3)**2/(4/9)+y*y/(1/3),1)
def check_2002_two_original_shaded_rotations():
 for i in range(401):
  y=4*i/400
  eq(16-4*y,16-y*y-(4-(y-2)**2))
 eq(2*math.pi*(16*4-2*4*4),64*math.pi)
 s=(R/"league-tex/diagrams/2002-06.tex").read_text(encoding="utf8")
 assert "(-8/3,4/3)" in s and "(8/3,4/3)" in s and "(0,2) circle (2)" in s
 assert s.count("\\fill[gray!27]")>=3
def check_2004_sine_and_MNP():
 for deg in range(361):
  x=math.radians(deg)
  assert math.sin(x)+math.cos(x)<=math.sqrt(2)+1e-10
 M=(-1,2);N=(1,4);P=(-.5,0)
 assert (M[0]-P[0])*(N[1]-P[1])!=(M[1]-P[1])*(N[0]-P[0])
def check_1997_to_2004_links_and_ledger():
 ids=[]
 for year in range(1997,2005):
  s=(R/"league-tex/questions"/f"{year}.tex").read_text(encoding="utf8")
  b=dict(re.findall(r'\\begin\{rsproblem\}\{([^}]*)\}([\s\S]*?)\\end\{rsproblem\}',s))
  ids.extend(b)
  for q in ORIGINAL|ADDED:
   if not q.startswith(str(year)):continue
   assert q in b
   assert "\\begin{tikzpicture}" in b[q] or f"\\input{{league-tex/diagrams/{q}.tex}}" in b[q],q
 assert len(ids)==144 and len(set(ids))==144
 for q in ADDED:
  s=(R/"league-tex/diagrams"/(q+".tex")).read_text(encoding="utf8")
  assert "\\begin{tikzpicture}" in s and "\\end{tikzpicture}" in s
 with (R/"data/tikz-period-audit.csv").open(encoding="utf8",newline="") as f:
  rows=[row for row in csv.DictReader(f) if row["stage"] == "3"]
 assert len(rows)==22 and {x["question_id"] for x in rows}==ORIGINAL|ADDED
 assert all(x["final_approved"]=="no" and x["whole_book_pdf"]=="no" for x in rows)
 with (R/"data/tikz-six-chronological-stages.csv").open(encoding="utf8",newline="") as f:
  st=list(csv.DictReader(f))
 assert len(st)==6 and sum(int(x["registered_items"]) for x in st)==911
 assert st[2]["source_figure_candidates"]=="16" and st[2]["new_tikz_this_stage"]=="7"
 assert st[2]["figure_source_presence"]=="16/16" and st[2]["final_approved"]=="no"
 with (R/"data/tikz-qa-ledger.csv").open(encoding="utf8",newline="") as f:
  ledger=list(csv.DictReader(f))
 q=[x["question_id"] for x in ledger]
 assert len(q)==len(set(q)) and len(q)>=41
 assert all((R/x["tikz_path"]).exists() and x["final_approved"]=="no" for x in ledger)
if __name__=="__main__":
 for name,fn in sorted(globals().copy().items()):
  if name.startswith("check_") and callable(fn):
   fn();print("PASS",name)
 print("Seven exact diagram math/source guard families; NOT official or whole-book approval.")
