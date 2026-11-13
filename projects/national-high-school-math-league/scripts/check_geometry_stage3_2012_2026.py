#!/usr/bin/env python3
"""Integrity of three rounds of added diagrams; no whole-volume approval."""
from pathlib import Path
import csv, re, math
ROOT=Path(__file__).resolve().parents[1]
def csv_rows(p):
    with (ROOT/p).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))
stages=[csv_rows(f'data/geometry-figures-stage{i}.csv') for i in (1,2,3)]
assert [len(s) for s in stages]==[17,25,39]
rows=[item for stage in stages for item in stage]
ids=[r['problem_id'] for r in rows]
assert len(set(ids))==len(ids)==81
assert len({r['diagram'] for r in rows})==80
assert {r['diagram'] for r in stages[2] if r['problem_id'] in
        ('2023-A07','2023-B10')}=={'league-tex/diagrams/2023-ellipse-circle.tex'}
ledger=csv_rows('data/tikz-qa-ledger.csv')
m={r['question_id']:r for r in ledger}
assert len(ledger)==len(m)>=155
for r in rows:
    q=r['problem_id']
    image=ROOT/r['diagram']
    assert image.is_file(),q
    tex=image.read_text(encoding='utf8')
    assert tex.count(r'\begin{tikzpicture}')==1,q
    assert tex.count(r'\end{tikzpicture}')==1,q
    assert not any(c in tex for c in ('\ufffd','\ufeff')),q
    pieces=q.split('-')
    stem='-'.join(pieces[:-1])
    if len(pieces)==2 and re.fullmatch(r'[AB]\d\d',pieces[1]):
        stem=pieces[0]+'-'+pieces[1][0]
    doc=(ROOT/'league-tex/questions'/f'{stem}.tex').read_text(encoding='utf8')
    match=re.search(r'\\begin\{rsproblem\}\{'+re.escape(q)
                    +r'\}([\s\S]*?)\\end\{rsproblem\}',doc)
    assert match and match.group(1).count(r'\input{'+r['diagram']+'}')==1,q
    assert m[q]['tikz_path']==r['diagram'],q
    assert m[q]['final_approved']=='no' and m[q]['full_pdf_pass']=='no',q
# Independent exact numerical checks on difficult representative models.
def near(a,b):
    assert math.isclose(a,b,abs_tol=1e-8,rel_tol=1e-8),(a,b)
def dist(p,q): return math.dist(p,q)
def sub(p,q): return tuple(x-y for x,y in zip(p,q))
def dot(p,q): return sum(x*y for x,y in zip(p,q))
s2,s3,s5=math.sqrt(2),math.sqrt(3),math.sqrt(5)
# 2012-04: angle AFB=60°.
A,B,F=(3,2*s3),(1/3,2/s3),(1,0)
near(dot(sub(A,F),sub(B,F))/(dist(A,F)*dist(B,F)),.5)
# 2012-05: common circumsphere of the two pyramids.
for p in ((2,0,0),(-1,s3,0),(-1,-s3,0),(0,0,1),(0,0,-4)):
    near(dist(p,(0,0,-1.5)),2.5)
# 2018-A04: two exact chords through P=(-2,-1).
for x,y in ((-4,-1),(4,-1),(-2,-2),(-2,2)):
    near(x*x/20+y*y/5,1)
# 2019-A04: focal distances have product 2.
p=(2*math.sqrt(2/3),1/s3)
near(dist(p,(-s3,0))*dist(p,(s3,0)),2)
# 2020-B02: circle through three stated points.
for p in ((0,0),(2,4),(3,3)):near(dist(p,(1,2)),s5)
# 2022-A05: the two exceptional base edges are sqrt2; others 1.
a=(0,math.sqrt(2/3),0);b=(2/s3,0,0)
c=(0,-math.sqrt(2/3),0);d=(-1/s3,0,0);p=(1/(2*s3),0,.5)
for u,v,l in ((a,b,s2),(b,c,s2),(c,d,1),(d,a,1)):
    near(dist(u,v),l)
for v in (a,b,c,d):near(dist(p,v),1)
# 2022-A2-09: both B,C lie on an ellipse with foci A,D.
a=(16/7,24*s5/7);b=(0,0);c=(7,0);d=(4,0)
near(dist(a,b)+dist(b,d),12)
near(dist(a,c)+dist(c,d),12)
# 2023-A07 / B10: same circle-ellipse tangency.
p=(8,9)
near(p[0]**2/160+p[1]**2/135,1)
near(dist(p,(5,5)),5)
near((8/160)/(9/135),3/4)
# 2024-B07: exact skew tetrahedron distances.
a,b,c,d=(1,0,0),(0,0,0),(0,2,0),(-1,2,2*s2)
for u,v,l in ((a,b,1),(b,c,2),(c,d,3),(d,a,4)):
    near(dist(u,v),l)
near(dot(sub(a,b),sub(c,b)),0)
near(dot(sub(c,b),sub(d,c)),0)
# 2024-B11: two externally tangent 'good' circles.
for h in (-s2,s2):
    x,y=math.sqrt(1+h*h/4),h/2
    near(x*x-y*y,1);near(dist((x,y),(0,h)),s2)
# 2025-A03: triangle perimeter exactly 8.
f2=(0,s5);q=(6/s5,math.sqrt(14/5))
p=(3.585685828003176,2.988071523335977)
near(dist(p,q)+dist(p,f2)+dist(q,f2),8)
# 2025-B10: four distinct intersections on two parabolas.
xx=[6-4*s2,6+4*s2,-6+4*s2,-6-4*s2]
assert len(set(xx))==4
for x in xx:
    y=x/2+1
    near(y*y,x+3*abs(x))
# 2026-A10: the small balls touch both large balls and side wall.
for p in ((-.75,2),(.75,2)):
    near(dist(p,(0,1)),1.25)
    near(dist(p,(0,3)),1.25)
    near(abs(p[0])+.25,1)
# 2026-B06: two distinct parallel lines with equal focus distance.
near(49-144/3,1)
near(abs(3*2-3)/math.sqrt(10),abs(3*2-9)/math.sqrt(10))
print('PASS: 3-stage diagram registry 17+25+39=81 problems / 80 unique sources')
