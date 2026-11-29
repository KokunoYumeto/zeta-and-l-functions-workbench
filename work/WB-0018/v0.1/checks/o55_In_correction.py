"""The local height term a(n-a)/n at an I_n fibre, on the torsion points of 11a1.
Statement: WB-0018.021 (Section 7).
Run: python -I -B o55_In_correction.py
Expected output: o55_In_correction_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import math
import os
import sys
from fractions import Fraction as Fr

import mpmath
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_ec as E  # noqa: E402
import o55_lambda_rule as LR  # noqa: E402

mpmath.mp.dps = 40


def lam_inf(a, P):
    """Archimedean term of height_local (Tate's series on the shifted model), applied to P itself."""
    b2, b4, b6, b8, _, _, _ = E.b_invariants(a)
    roots = np.roots([4.0, float(b2), 2.0 * float(b4), float(b6)])
    rr = sorted(float(z.real) for z in roots if abs(z.imag) < 1e-9 * max(1.0, abs(z)))
    r = math.floor(rr[0]) - 1
    a_sh = E.change(tuple(a), r, 0, 0)
    B2, B4, B6, B8, _, _, _ = E.b_invariants(a_sh)
    xs = mpmath.mpf(Fr(P[0]).numerator) / Fr(P[0]).denominator - r
    tot = mpmath.log(xs)
    t = 1 / xs
    for n in range(80):
        z = 1 - B4 * t ** 2 - 2 * B6 * t ** 3 - B8 * t ** 4
        tot += mpmath.mpf(4) ** (-n) / 4 * mpmath.log(z)
        t = (4 * t + B2 * t ** 2 + 2 * B4 * t ** 3 + B6 * t ** 4) / z
    return tot


a = (0, -1, 1, -10, -20)
print("11a1 Tate at 11:", E.tate(a, 11)[:3])
P = (Fr(5), Fr(5))
for k in (1, 2, 3, 4):
    Q = LR.mul(a, k, P)
    li = lam_inf(a, Q)
    print("%dP = %s: archimedean term %.12f ; /log 11 = %.12f" % (k, (str(Q[0]), str(Q[1])), float(li), float(li / mpmath.log(11))))
print("expected a(5-a)/5 = 4/5 (a = 1, 4), 6/5 (a = 2, 3)")
