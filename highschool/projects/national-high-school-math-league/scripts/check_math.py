#!/usr/bin/env python3
"""Independent exact-arithmetic spot checks for math olympiad archive.

No external dependencies. Exercises source ambiguities and difficult counts
against deterministic integer arithmetic, not against the book answer key.
"""
from itertools import combinations
from math import comb
from fractions import Fraction

def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])

def det(a, b, c):
    return dot(a, cross(b, c))

def test_1981_05():
    """Count skew pairs of the 12 named prism diagonals exactly."""
    A=(0,0,0); B=(2,0,0); C=(2,3,0); D=(0,3,0)
    Ap=(0,0,5); Bp=(2,0,5); Cp=(2,3,5); Dp=(0,3,5)
    L = [(A,Bp),(B,Ap),(C,Dp),(D,Cp),(A,Dp),(D,Ap),
         (B,Cp),(C,Bp),(A,C),(B,D),(Ap,Cp),(Bp,Dp)]
    parallel=intersect=skew=0
    for i,j in combinations(range(len(L)),2):
        p,u_end=L[i]; q,v_end=L[j]
        u=sub(u_end,p);v=sub(v_end,q)
        if cross(u,v)==(0,0,0):
            parallel+=1
        elif det(u,v,sub(q,p))==0:
            intersect+=1
        else:
            skew+=1
    assert (parallel,intersect,skew)==(6,30,30), (parallel,intersect,skew)

def test_2002_09():
    """The same 10 tetrahedral points give 33 or 24 depending on P1."""
    V=[(0,0,0),(2,0,0),(0,2,0),(0,0,2)]
    edges=list(combinations(range(4),2))
    P=V+[tuple((V[i][k]+V[j][k])//2 for k in range(3)) for i,j in edges]
    def four_coplanar_with(fixed):
        total=0
        for others in combinations([i for i in range(10) if i!=fixed],3):
            if det(*(sub(P[i],P[fixed]) for i in others))==0:
                total+=1
        return total
    assert all(four_coplanar_with(i)==33 for i in range(4))
    assert all(four_coplanar_with(i)==24 for i in range(4,10))

def test_2002_14():
    """Check exact rational area recurrence against explicit solution."""
    area=Fraction(1)
    for n in range(1,16):
        area+=Fraction(3*4**(n-1),9**n)
        assert area==Fraction(8,5)-Fraction(3,5)*Fraction(4,9)**n

def test_2002_18():
    """Positive composition count equals 42244 for training intervals."""
    pairs=[(m,n) for m in range(4,39) for n in range(3,30) if 7*m+13*n==270]
    assert sorted(pairs)==[(7,17),(20,10),(33,3)]
    count=sum(comb(m-1,3)*comb(n-1,2) for m,n in pairs)
    assert count==42244

def test_2003_17():
    """Multiplicative order of 3 modulo 10000 is 500."""
    assert pow(3,500,10000)==1
    assert all(pow(3,k,10000)!=1 for k in range(1,500))
    n,m,l=501,1001,1501
    assert n+m>l and l>m>n and (l+m+n)==3003
    assert pow(3,l,10000)==pow(3,m,10000)==pow(3,n,10000)

def test_2003_10():
    assert 5**2 - 2**4 == 9
    assert 5**3 - 2**5 == 93

def run():
    tests=[test_1981_05,test_2002_09,test_2002_14,
           test_2002_18,test_2003_17,test_2003_10]
    for t in tests:
        t()
        print("PASS",t.__name__)
    print(f"OK: {len(tests)} deterministic mathematics QA tests")

if __name__=="__main__":
    run()
