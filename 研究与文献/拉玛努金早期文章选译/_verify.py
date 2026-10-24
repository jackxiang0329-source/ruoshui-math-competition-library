# -*- coding: utf-8 -*-
import math

print("==== 第 11 章 因子验证 ====")
import decimal
from decimal import Decimal, getcontext
getcontext().prec = 50
q = Decimal('0.1')
s = Decimal('0')
for k in range(0, 40):
    T = k*(k+1)//2
    s += q ** T
val = Decimal('2') * s
print("2.2020020002... =", val)
target = Decimal(math.pi) / val
print("目标 π/(2.202...) =", target)

# 变量替换 x = tan u，u in (0, pi/2)，避免无限区间
# 但被积函数在 x 大时 ~1/(c x^{2m})，用分段积分
def f_A(x):
    p = 1.0
    e = 0.001
    for _ in range(14):
        p *= (1 + e*x*x)
        e *= 0.01
    return 1.0/p

def f_B(x):
    p = 1.0
    e = 0.01
    for _ in range(14):
        p *= (1 + e*x*x)
        e *= 0.01
    return 1.0/p

def f_C(x):
    p = (1 + 0.1*x*x)
    e = 0.001
    for _ in range(14):
        p *= (1 + e*x*x)
        e *= 0.01
    return 1.0/p

def quad(f, xmax=50.0, n=400000):
    h = xmax/n
    s = f(0.0)+f(xmax)
    for i in range(1, n):
        x = i*h
        s += f(x)*(4 if i%2==1 else 2)
    return s*h/3

for name, f in [("A: (1+.001x2)(1+.00001x2)...", f_A),
                ("B: (1+.01x2)(1+.0001x2)...", f_B),
                ("C: (1+.1x2)(1+.001x2)...", f_C)]:
    v = quad(f)
    print(f"{name}: 积分 ≈ {v:.6f}  目标={float(target):.6f}")

print("\n==== 第 6 章 验证 ====")
g22 = math.sqrt(1+math.sqrt(2))
e24 = 2**0.25 * g22
print("e^{pi sqrt22/12} =", e24**2, " 2+sqrt2 =", 2+math.sqrt(2))
print("e^{pi sqrt(22/12)} =", math.exp(math.pi*math.sqrt(22/12)))
g58 = math.sqrt((5+math.sqrt(29))/2)
e58 = (2**0.25*g58)**2
print("e^{pi sqrt58/12} =", e58, " (5+sqrt29)/sqrt2 =", (5+math.sqrt(29))/math.sqrt(2))
print("e^{pi sqrt(58/12)} =", math.exp(math.pi*math.sqrt(58/12)))
rhs = (2*math.sqrt(2)+math.sqrt(10))*(3+math.sqrt(10))
print("e^{pi sqrt190/12} 应 =", rhs)
print("e^{pi sqrt(190/12)} =", math.exp(math.pi*math.sqrt(190/12)))

print("\n==== 第 18 章 (104) 验证 ====")
t2 = -24
print("p=2: {2tau(2)}^2 =", (2*t2)**2, " 2^11 =", 2**11, " 违背:", (2*t2)**2 > 2**11)
print("正确: tau(2)^2 =", t2**2, " <= 4*2^11 =", 4*2**11, ":", t2**2 <= 4*2**11)
