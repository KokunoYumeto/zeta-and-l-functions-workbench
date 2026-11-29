"""The function G_2 for L''(E,1) = 4 sum (a_n/n) G_2(2 pi n/sqrt N), checked against mpmath at import; imported by o55_rank2_lattices.py.
Statement: WB-0018.005.
Run: python -I -B o55_second_derivative.py D1 D2 ...
Expected output: printed values
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import math
import os
import sys

import mpmath
import numpy as np
from scipy.special import exp1, roots_laguerre

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o55_ec as E  # noqa: E402

EULER = 0.57721566490153286061
SL, WL = roots_laguerre(80)


def G2(x):
    x = np.asarray(x, dtype=np.float64)
    out = np.empty_like(x)
    small = x <= 2.0
    xs = x[small]
    s = 0.5 * (np.log(xs) + EULER) ** 2 + math.pi ** 2 / 12
    term = np.ones_like(xs)
    for k in range(1, 60):
        term = term * (-xs) / k
        s = s + term / (k * k)
    out[small] = s
    xl = x[~small]
    if len(xl):
        t = xl[:, None] + SL[None, :]
        f = exp1(t) / t * np.exp(SL[None, :])
        out[~small] = (f * WL[None, :]).sum(axis=1)
    return out


# self-check of G2 against mpmath
for xv in (0.003, 0.5, 1.9, 2.1, 7.0, 25.0):
    ref = float(mpmath.quad(lambda y: mpmath.e ** (-xv * y) * mpmath.log(y) / y, [1, 2, 10, mpmath.inf]))
    got = float(G2(np.array([xv]))[0])
    assert abs(got - ref) <= 1e-10 * max(1.0, abs(ref)) + 1e-14, (xv, got, ref)
print("G_2 checked against mpmath at x = 0.003, 0.5, 1.9, 2.1, 7, 25")

for arg in sys.argv[1:]:
    D = int(arg)
    a = (0, 0, 0, -D, 0)
    bad = sorted(set([2] + [q for q in range(3, abs(D) + 1) if abs(D) % q == 0 and all(q % r for r in range(2, int(q ** 0.5) + 1))]))
    N = 1
    for p in bad:
        k, f, c, _ = E.tate(a, p)
        N *= p ** f
    nmax = E.nterms_needed(N, y=1.27, eps=1e-13)
    primes = E.primes_upto(nmax)
    apv = {p: E.ap_brute(a, p) for p in primes.tolist() if p not in bad}
    A = E.an_list(lambda p: apv[p], {p: 0 for p in bad}, nmax, primes)
    th = E.theta_test(A, N)
    n = np.arange(1, len(A), dtype=np.float64)
    x = 2 * math.pi * n / math.sqrt(N)
    L1 = 2.0 * float((A[1:] / n * np.exp(-x)).sum())
    L2 = 4.0 * float((A[1:] / n * G2(x)).sum())
    print("D = %6d  N = %9d  theta test %+.8f %+.8f  L(E,1) = %+.2e  L''(E,1) = %.6f  L''(E,1)/2 = %.6f" % (
        D, N, th[0], th[1], L1, L2, L2 / 2))
