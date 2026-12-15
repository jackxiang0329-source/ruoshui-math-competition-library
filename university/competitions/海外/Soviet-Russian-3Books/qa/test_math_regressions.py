#!/usr/bin/env python3
"""Deterministic independent checks of selected newly proved identities.

This is numerical/algebraic regression only. Passing these tests is not
proof of correctness for all theorems or proof of original-PDF transcription.
Uses Python standard library only: no source-PDF or external dependencies.
"""
import math
import unittest
from fractions import Fraction


def triangular_convolution(a, n):
    return sum((a[i] * a[j] * a[n - i - j]
                for i in range(n + 1) for j in range(n - i + 1)),
               Fraction(0))


def taylor_ode262(a0, a1, degree=12):
    """Exact Taylor coefficients of y^3+(y')^3-y*y''=0 at y(0)!=0."""
    if not a0:
        raise ValueError("the nonzero branch requires y(0)!=0")
    a = [Fraction(a0), Fraction(a1)]
    for n in range(degree - 1):
        # coefficient of y^3
        y_cubed = triangular_convolution(a, n)
        # coefficient of (y')^3
        p_cubed = sum(
            (i + 1) * (j + 1) * (n - i - j + 1)
            * a[i + 1] * a[j + 1] * a[n - i - j + 1]
            for i in range(n + 1) for j in range(n - i + 1)
        )
        # coefficient of y*y'' excluding the a[0] * y'' contribution
        already = sum(
            a[i] * (n - i + 2) * (n - i + 1) * a[n - i + 2]
            for i in range(1, n + 1)
        )
        a.append(
            (y_cubed + p_cubed - already)
            / (a[0] * (n + 2) * (n + 1))
        )
    return a


class ThreeBookMathRegressions(unittest.TestCase):
    def test_lower_17_p12_exact_partial_sums(self):
        """The formerly external Brouncker step is an exact Leibniz sum."""
        p_prevprev, p_prev = 0, 1
        q_prevprev, q_prev = 1, 1
        q_factorial = 1
        leibniz = Fraction(1)
        self.assertEqual(Fraction(p_prev, q_prev), leibniz)
        for n in range(1, 101):
            p_new = 2 * p_prev + (2 * n - 1)**2 * p_prevprev
            q_new = 2 * q_prev + (2 * n - 1)**2 * q_prevprev
            q_factorial *= 2 * n + 1
            leibniz += Fraction((-1)**n, 2 * n + 1)
            self.assertEqual(q_new, q_factorial)
            self.assertEqual(Fraction(p_new, q_new), leibniz)
            p_prevprev, p_prev = p_prev, p_new
            q_prevprev, q_prev = q_prev, q_new

    def test_lower_17_p12_signed_integral_error_bounds(self):
        target = math.pi / 4
        p_old, p = 0, 1
        q_old, q = 1, 1
        self.assertGreater(p / q - target, 0)
        for n in range(1, 61):
            p_old, p = p, 2*p + (2*n - 1)**2*p_old
            q_old, q = q, 2*q + (2*n - 1)**2*q_old
            delta = p/q - target
            self.assertGreater(delta * ((-1)**n), 0.0)
            self.assertLessEqual(abs(delta), 1/(2*n+3)+1e-14)
            self.assertGreaterEqual(abs(delta), 1/(2*(2*n+3))-1e-14)

    def test_lower_18_p23_area_independent_quadrature(self):
        """Integrate ellipse strips directly instead of reusing final formula."""
        u0 = (2 + 6*math.sqrt(3)) / 13
        closed_form = math.sqrt(3)/2 * (u0 + 3*math.asin(u0))
        # Simpson integration over the farthest-vertex sector
        steps = 20000
        dx = u0 / steps
        def height(u):
            roof = (0.5-u) / math.sqrt(3)
            bottom = -math.sqrt(3)/2 * math.sqrt(max(0., 1-u*u))
            return roof - bottom
        sm = height(0)+height(u0)
        for j in range(1, steps):
            sm += (4 if j%2 else 2)*height(j*dx)
        integrated = 3*2*dx*sm/3
        self.assertAlmostEqual(integrated, closed_form, places=8)

    def test_lower_24_p23_refutation(self):
        # a=b=1, f(x)=1-(1-x)^3, sqrt(1+f'^2)>=1
        lower_bound = 2 * (1-Fraction(1, 4))
        self.assertEqual(lower_bound, Fraction(3, 2))
        self.assertGreater(float(lower_bound), math.sqrt(2))

    def test_russian_262_exact_series_residual(self):
        for a0, a1 in [(1,0),(1,1),(-2,1),(3,-4)]:
            coeffs = taylor_ode262(a0, a1, degree=13)
            self.assertEqual(coeffs[2],
                Fraction(a0**3 + a1**3, 2*a0))
            for n in range(12):
                y3 = triangular_convolution(coeffs, n)
                p3 = sum(
                    (i+1)*(j+1)*(n-i-j+1)*
                    coeffs[i+1]*coeffs[j+1]*coeffs[n-i-j+1]
                    for i in range(n+1) for j in range(n-i+1)
                )
                yy2 = sum(
                    coeffs[i]*(n-i+2)*(n-i+1)*coeffs[n-i+2]
                    for i in range(n+1)
                )
                self.assertEqual(y3+p3-yy2, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
