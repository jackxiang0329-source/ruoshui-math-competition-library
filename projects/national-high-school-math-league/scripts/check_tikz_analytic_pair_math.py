#!/usr/bin/env python3
"""Exact independent analytic samples for 2005-04 and 2009-12; NOT source-image approval."""
import csv
import math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def eq(a,b,tol=1e-9):
    assert math.isclose(a,b,abs_tol=tol,rel_tol=tol),(a,b)
def xy(deg):
    angle=math.radians(deg)
    return (math.cos(angle),math.sin(angle))
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def norm(a):return math.hypot(*a)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def distance(a,b):return norm(sub(a,b))
def angle(a,b,c):
    u,v=sub(a,b),sub(c,b)
    return math.degrees(math.acos(max(-1,min(1,dot(u,v)/(norm(u)*norm(v))))))
def incenter(a,b,c):
    sa,sb,sc=distance(b,c),distance(c,a),distance(a,b)
    total=sa+sb+sc
    return ((sa*a[0]+sb*b[0]+sc*c[0])/total,
            (sa*a[1]+sb*b[1]+sc*c[1])/total)
def check_2005_cube():
    # Unit cube [0,1]^3; AC=(1,1,0), so every perpendicular
    # slicing plane has equation x+y=c.
    # Meeting faces x=0 and x=1 requires 1<=c<=1 once combined
    # with meeting y=0 and y=1. Thus c=1 is the sole possibility.
    feasible=[c for c in range(-3,5) if 0<=c<=1 and 1<=c<=2]
    assert feasible==[1]
    B=(1,0,0);D=(0,1,0);Bp=(1,0,1);Dp=(0,1,1)
    e1=(D[0]-B[0],D[1]-B[1],D[2]-B[2])
    e2=(Bp[0]-B[0],Bp[1]-B[1],Bp[2]-B[2])
    eq(sum(x*y for x,y in zip(e1,e2)),0)
    eq(math.sqrt(sum(x*x for x in e1)),math.sqrt(2))
    eq(math.sqrt(sum(x*x for x in e2)),1)
    for p in (B,D,Bp,Dp):eq(p[0]+p[1],1)
    eq(math.sqrt(2)*1,math.sqrt(2))
    eq(2*(1+math.sqrt(2)),2+2*math.sqrt(2))
def check_2009_circle():
    A,B,C,M,N,Q=[xy(t) for t in (110,210,330,270,40,140)]
    eq(angle(B,A,C),60)
    eq(angle(A,B,C),70)
    eq(angle(A,C,B),50)
    # M is the BC arc midpoint not containing A, N is AC
    # arc midpoint not containing B. Q lies on AB arc opposite C.
    v=sub(N,M)
    lam=-2*dot(C,v)/dot(v,v)
    P=(C[0]+lam*v[0],C[1]+lam*v[1])
    I=incenter(A,B,C)
    w=sub(I,P)
    mu=-2*dot(P,w)/dot(w,w)
    T=(P[0]+mu*w[0],P[1]+mu*w[1])
    I1=incenter(A,Q,C)
    I2=incenter(Q,C,B)
    assert 0<lam<1 and mu>1
    for pt in (A,B,C,M,N,P,Q,T):eq(dot(pt,pt),1)
    eq(cross(sub(P,C),v),0)
    eq(cross(sub(T,P),w),0)
    # Triangle incenter: equal distances to its supporting edges.
    for X,Y,Z,J in ((A,B,C,I),(A,Q,C,I1),(Q,C,B,I2)):
        vals=[abs(cross(sub(J,X),sub(Y,X)))/distance(X,Y),
              abs(cross(sub(J,Y),sub(Z,Y)))/distance(Y,Z),
              abs(cross(sub(J,Z),sub(X,Z)))/distance(Z,X)]
        eq(vals[0],vals[1]);eq(vals[1],vals[2])
    eq(distance(M,P)*distance(M,T),distance(N,P)*distance(N,T))
    # Q,I1,I2,T are cyclic iff their determinant vanishes.
    pts=(Q,I1,I2,T)
    def det4(rows):
        a,b,c,d=rows
        return sum(((-1)**i)*a[i]*det3([[b[j] for j in range(4) if j!=i],[c[j] for j in range(4) if j!=i],[d[j] for j in range(4) if j!=i]]) for i in range(4))
    def det3(x):
        a,b,c=x
        return (a[0]*(b[1]*c[2]-b[2]*c[1])
                -a[1]*(b[0]*c[2]-b[2]*c[0])
                +a[2]*(b[0]*c[1]-b[1]*c[0]))
    eq(det4([[x,y,x*x+y*y,1] for x,y in pts]),0)
def check_repository_links():
    for pid,year in (('2005-04','2005'),('2009-12','2009')):
        source=(ROOT/'league-tex/questions'/f'{year}.tex').read_text(encoding='utf-8')
        diagram=(ROOT/'league-tex/diagrams'/f'{pid}.tex').read_text(encoding='utf-8')
        assert f'\\begin{{rsproblem}}{{{pid}}}' in source
        assert f'\\input{{league-tex/diagrams/{pid}.tex}}' in source
        assert '\\begin{tikzpicture}' in diagram
    with (ROOT/'data/tikz-qa-ledger.csv').open(encoding='utf-8',newline='') as fh:
        entries=list(csv.DictReader(fh))
    ids=[r['question_id'] for r in entries]
    assert len(ids)==len(set(ids))
    assert all((ROOT/r['tikz_path']).is_file() for r in entries)
    assert all(r['full_pdf_pass']=='no' and r['final_approved']=='no' for r in entries)
if __name__=='__main__':
    for name,func in sorted(globals().copy().items()):
        if name.startswith('check_') and callable(func):
            func();print('PASS',name)
    print('Independent math/static checks passed; does not certify S2 page images or full PDF.')
