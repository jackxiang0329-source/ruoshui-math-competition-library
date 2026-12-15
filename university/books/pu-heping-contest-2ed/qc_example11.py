"""Exact rational certificate for Pu Heping, section 1.1 example 11.
Run with python3 qc_example11.py; no third-party dependencies.
Taylor remainder signs justify the lower bound in main.tex.
"""
from fractions import Fraction
from math import factorial

def p(n, u):
    return sum(((-u)**j / factorial(j) for j in range(n + 1)), Fraction(0))

lower = sum((p(41, Fraction(4)**k) - p(40, 2*Fraction(4)**k)
             for k in range(-8, 2)), Fraction(0))
assert lower > Fraction(5001, 10000) > Fraction(1, 2)
print("Exact rational inequality verified")
