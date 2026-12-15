#!/usr/bin/env python3
"""Check the TRUE S2 printed theorem 2019-B14, preventing its old false-negative."""
import math
def eq(x,y,eps=1e-10):
 assert math.isclose(x,y,rel_tol=eps,abs_tol=eps),(x,y)
def dist(a,b):return math.hypot(a[0]-b[0],a[1]-b[1])
def cyclic(a,k,l,e):
 def proxy(z):return (z[0]-a[0])*(z[0]-e[0])+z[1]*z[1]
 return proxy(k)*l[1]-proxy(l)*k[1]
def check_general_seven_parameter_sets():
 for s,u,h in ((1,1,2),(2,1,3),(3,2,4),(3,4,5),(4,2,6),(2,3,5),(5,4,7)):
  v=s*s/u;T=math.hypot(s,h);W=T*T
  root=lambda a,b,c:(-b+math.sqrt(b*b-4*a*c))/(2*a)
  t=root(v*W,2*s**3,-s*s*(2*s+v))
  z=root(u*W,2*s**3,-s*s*(2*s+u))
  assert 0<t<1 and 0<z<1
  A=(-s-u,0);B=(-s,0);C=(0,0);D=(s,0);E=(s+v,0);P=(0,h)
  K=(-s+s*t,h*t);L=(s-s*z,h*z)
  eq(dist(B,C),dist(C,D));eq(dist(A,B)*dist(D,E),s*s)
  eq(dist(P,B),dist(P,D))
  eq(dist(B,K)/dist(K,E),dist(B,C)/dist(C,E))
  eq(dist(A,L)/dist(L,D),dist(A,C)/dist(C,D))
  eq(cyclic(A,K,L,E),0)
  def circle(X):
   x,y=X
   return (x+s+u)*(x-s-v)+y*y+s*(2*s+u+v)/h*y
  for X in (A,K,L,E):eq(circle(X),0)
def check_old_false_positive_reversed():
 t=(6*math.sqrt(3)-2)/13;z=10/13
 A=(0,0);E=(9,0);K=(1+2*t,3*t);L=(5-2*z,3*z)
 for x,y in (A,K,L,E):eq(x*x+y*y-9*x+6*y,0)
 eq(cyclic(A,K,L,E),0)
 proxy=lambda X:X[0]*(X[0]-9)+X[1]**2
 eq(proxy(K)-proxy(L),108*(2-math.sqrt(3))/13)
 assert proxy(K)-proxy(L)>2
 eq(proxy(K)/K[1],proxy(L)/L[1])
if __name__=='__main__':
 for n,f in sorted(globals().copy().items()):
  if n.startswith('check_') and callable(f):
   f();print('PASS',n)
 print('The general theorem is true; former counterexample was a defective circle criterion.')
