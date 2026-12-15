#!/usr/bin/env python3
"""Historical diagram math regression; not original-image, copyright or PDF approval."""
import csv
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def eq(a,b):
    assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-9),(a,b)
def sub(a,b): return a[0]-b[0],a[1]-b[1]
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def norm(a): return math.hypot(*a)
def dist(a,b): return norm(sub(a,b))
def foot(p,a,b):
    v=sub(b,a);t=dot(sub(p,a),v)/dot(v,v)
    return a[0]+t*v[0],a[1]+t*v[1]
def angle(a,b,c):
    v,w=sub(a,b),sub(c,b)
    return math.acos(max(-1,min(1,dot(v,w)/(norm(v)*norm(w)))))
def cross(a,b,c):
    u,v=sub(b,a),sub(c,a)
    return u[0]*v[1]-u[1]*v[0]

def test_registry():
    with (ROOT/'data/question-only-index.csv').open(encoding='utf-8-sig',newline='') as fh: rows=list(csv.DictReader(fh))
    ids=[r['id'] for r in rows]
    assert len(ids)==len(set(ids)) and len(ids)>=911
    assert sum(int(x[:4])<=2021 for x in ids)==734
    with (ROOT/'data/full-audit-12-rounds.csv').open(encoding='utf-8-sig',newline='') as fh: rounds=list(csv.DictReader(fh))
    assert len(rounds)==12
    assert sum(int(r['registered_items']) for r in rounds)==len(ids)
    assert all(0<=int(r['final_verified_items'])<=int(r['source_image_first_pass'])<=int(r['registered_items']) for r in rounds)

def test_1984_1987():
    eq(.65**2+(1-.65**2),1)
    # The 1987-04 source states UNIT circle; previous regression wrongly used radius=2.
    eq(.35**2+(1-.35**2),1)

def test_1987_two_right_isosceles_rotations():
    # S1 p.20 source orientation, plus rotations. M is midpoint of E,C.
    # All angles yield the same right-isosceles BMD construction.
    u,v=2.,.75
    A=(0.,0.); B=(u,u); C=(2*u,0.)
    for deg in [0,50,110,205,350]:
        theta=math.radians(deg); c=math.cos(theta);s=math.sin(theta)
        D=(v*(c+s),v*(s-c))
        E=(2*v*c,2*v*s)
        M=((E[0]+C[0])/2,(E[1]+C[1])/2)
        eq(dot(sub(B,M),sub(D,M)),0)
        eq(dist(B,M),dist(D,M))
        # Two independent right isosceles triangles with right angles at B,D.
        eq(dot(sub(A,B),sub(C,B)),0)
        eq(dist(A,B),dist(C,B))
        eq(dot(sub(A,D),sub(E,D)),0)
        eq(dist(A,D),dist(E,D))
        assert abs(dist(A,B)-dist(A,D))>1
    # 1987-04: actual radius 1 and included angle 2 asin(7/20).
    yy=-math.sqrt(1-.35*.35); left=(-.35,yy); right=(.35,yy)
    eq(norm(left),1);eq(norm(right),1)
    eq(angle(left,(0.,0.),right),2*math.asin(.35))

def test_1985_conics():
    m,n=-20/3,4
    for y in [-1,-.5,0,.5,1]:
        x=-n/m*y*y;eq(m*x+n*y*y,0)
    for x in [-1.1,0,1.1]:
        y=math.sqrt(.25+(5/3)*x*x);eq(m*x*x+n*y*y,1)
    m,n=1/1.28**2,1/.68**2
    for y in [-.64,0,.64]:
        x=-n/m*y*y;eq(m*x+n*y*y,0)
    t=(-n+math.sqrt(n*n+4*n*n/m))/(2*n*n/m)
    eq(m*(-n/m*t)**2+n*t,1)

def test_1990_ellipse():
    for u in [.01,.07,.15,.19]:
        v=1-4*u
        assert 0<u<v
        eq(4*u+v,1)
        for y in [1.05,1.2]:
            x2=(1-v*y*y)/u
            if x2>=0:assert x2+y*y<5

def test_1991_curve():
    for x,y in [(-.5,0),(-.25,math.sqrt(.5)),(0,1),(.5,0),(.75,math.sqrt(.5)),(1,-1)]:
        eq(abs(x-y*y),1-abs(x))

def test_1993_confocal():
    for y0,a,b,h in [(1.32,1.16,.65,.28),(-.72,1.02,.65,.32),(-.15,1.02,.65,.30),(-.88,1.02,.65,.30)]:
        c2=a*a-b*b;q2=c2-h*h
        assert c2>q2>0
        for x in [-1,0,1]:
            y=y0+h*math.sqrt(1+x*x/q2)
            eq(((y-y0)/h)**2-x*x/q2,1)

def test_1995_tangencies():
    a,b=2.6,3.5;r=a*b/math.hypot(a,b)
    e=(-a*a*b/(a*a+b*b),a*b*b/(a*a+b*b))
    eq(norm(e),r);eq(e[1],a+a*e[0]/b)
    eq(dot(e,(-b,-a)),0)
    m=(-r,a*(1-r/b));q=(r,a*(1-r/b))
    eq(m[1],a+a*m[0]/b);eq(q[1],a-a*q[0]/b)

def test_1996_excenters():
    A,B,C=(0,2.3),(-3.5,0),(1,0)
    a,b,c=dist(B,C),dist(C,A),dist(A,B)
    o1=((-3.5*b-c)/(a+b-c),2.3*a/(a+b-c))
    o2=((3.5*b+c)/(a-b+c),2.3*a/(a-b+c))
    for o in [o1,o2]:
        eq(o[1],dist(o,foot(o,A,B)));eq(o[1],dist(o,foot(o,A,C)))
    E,F=(o1[0],0),(o2[0],0)
    G,H=foot(o1,A,C),foot(o2,A,B)
    def y0(p,q):return p[1]-(q[1]-p[1])*p[0]/(q[0]-p[0])
    eq(y0(E,G),y0(F,H))

def test_1997_circles():
    o1,o2=(-1.2,-1.6),(1.5,-2)
    eq(norm(o1)+2,4);eq(norm(o2)+1.5,4)
    s,t=(-2.4,-3.2),(2.4,-3.2)
    eq(norm(s),4);eq(dist(s,o1),2)
    eq(norm(t),4);eq(dist(t,o2),1.5)
    d=dist(o1,o2);u=(4-2.25+d*d)/(2*d);v=math.sqrt(4-u*u)
    ex,ey=sub(o2,o1);ex/=d;ey/=d
    p=(o1[0]+u*ex-v*ey,o1[1]+u*ey+v*ex)
    eq(dist(p,o1),2);eq(dist(p,o2),1.5)

def test_1998_counterexample():
    assert 0<6/(1+math.sqrt(10))<8/3
    assert abs(10/3-6/(math.sqrt(10)-1))>.01

def test_2000_perpendiculars():
    A,B,C=(0,4),(-3,0),(3,0)
    E,F=(-1,0),(1,0);O=(0,7/8);D=(-25/17,-32/17)
    for p in [A,B,C,D]:eq(dist(p,O),25/8)
    M,N=(-39/25,48/25),(57/25,24/25)
    eq(dot(sub(F,M),sub(B,A)),0)
    eq(dot(sub(F,N),sub(C,A)),0)
    eq(angle(B,A,E),angle(C,A,F))

def test_2001_altitudes():
    A,B,C=(0,6),(-2,0),(2,0)
    D,E,F=(0,0),(8/5,6/5),(-8/5,6/5)
    O,H=(0,8/3),(0,2/3);M,N=(-8/3,-2),(8/3,-2)
    for p in [A,B,C]:eq(dist(p,O),10/3)
    for p,q,a,b in [(A,D,B,C),(B,E,A,C),(C,F,A,B)]:eq(dot(sub(q,p),sub(b,a)),0)
    eq(dot(sub(B,O),sub(F,D)),0)
    eq(dot(sub(C,O),sub(E,D)),0)
    eq(dot(sub(H,O),sub(N,M)),0)
    eq(cross(E,D,M),0);eq(cross(F,D,N),0)

def test_2002_koch():
    pts=[(0,0),(54,0),(0,54)]
    for n in range(3):
        assert len(pts)==3*4**n
        if n==2:break
        new=[]
        for i,p in enumerate(pts):
            q=pts[(i+1)%len(pts)];da,db=sub(q,p)
            assert da%3==db%3==0
            new.extend([p,(p[0]+da//3,p[1]+db//3),
                (p[0]+(2*da+db)//3,p[1]+(db-da)//3),
                (p[0]+2*da//3,p[1]+2*db//3)])
        pts=new

def test_2003_tangents():
    P=(3,0);A=(4/3,2*math.sqrt(5)/3);B=(4/3,-2*math.sqrt(5)/3)
    C,D,Q=(2,0),(-2,0),(0,0)
    eq(norm(A),2);eq(norm(B),2)
    eq(dot(sub(P,A),A),0);eq(dot(sub(P,B),B),0)
    eq(angle(D,A,Q),angle(P,B,C));eq(angle(D,B,Q),angle(P,A,C))

def test_2004_auxiliary():
    A,B,C=(25,0),(0,0),(7,24)
    D,E,F=(16,12),(7,0),(16,0)
    G,H,K=(463/25,216/25),(7,21/4),(10441/625,1512/625)
    O=(23/2,6)
    eq(dist(B,C),25);eq(dist(B,D),20);eq(dist(B,E),7)
    for p in [E,D,F,G]:eq(dist(p,O),15/2)
    eq(cross(A,C,G),0);eq(cross(F,G,K),0);eq(cross(A,H,K),0)

def test_tex_signatures():
    guards={
      '1985':('Exact candidate (A): m=-20/3','sqrt(.25+(5/3)*'),
      '1991':('Four original choice topologies',),
      '1993':('exact confocal conics','sqrt(1+\\x*\\x'),
      '1997':('Original S1 PDF p.47 three internally tangent circles',),
      '2000':('Verified exact example',),
      '2001':('Source S1 p.59: exact sample',),
      '2003':('Exact sample P=(3,0)',),
      '2004':('Affine projection of a cube','Supplemental exact instance'),
    }
    for year,tokens in guards.items():
        tex=(ROOT/f'league-tex/questions/{year}.tex').read_text(encoding='utf-8')
        for token in tokens:assert token in tex,(year,token)

if __name__=='__main__':
    tests=sorted((name,obj) for name,obj in globals().items() if name.startswith('test_') and callable(obj))
    for name,fn in tests:fn();print('PASS',name)
    print(f'{len(tests)} numerical/index guards passed; not original-source, copyright or full-PDF approval.')
