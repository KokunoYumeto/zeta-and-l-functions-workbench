"""Own checks (fork 2 = session 78d702d1, Claude Opus 5.5 at effort max, 1 Dec 2026) for version 2 of hexagon:2612.00031.
1. The test function of Chirre, Goncalves and de Laat as corrected by Wiktorowicz (Zenodo 24416605, 20_DATA_kernel_row.txt):
   signs on the two sides of |v| = 1 and positivity of the Fourier transform, in exact rational arithmetic (own method: a polynomial
   that is a lower bound for all z >= 0, Bernstein coefficients on a bisection of [0, M], Taylor shift on [M, infinity));
   the constants A, B, d, 1/d with 45 digits, B by two formulas.
2. The Montgomery-Taylor and the triangular weights: the same constants.
3. The scalar comparison of the packing step for every d <= 43/50 and A <= 11/10, with exact rationals.
Needs mpmath. usage: python -I -B fork2_weil_v2_check.py PATH_OF_20_DATA_kernel_row.txt"""
import hashlib
import math
import sys
from fractions import Fraction as Fr
from math import comb, factorial
from pathlib import Path

import mpmath as mp

N = [0]


def ok(c, what):
    assert c, what
    N[0] += 1
    print("ok  ", what, flush=True)


raw = Path(sys.argv[1]).read_bytes()
ok(hashlib.sha256(raw).hexdigest() == "7116a005ec866534eac01bf9a039a381eeaf6d0b694e9d8fbd2f6de17cacb2fb", "SHA-256 of the data file")
l1, l2 = raw.decode("ascii").splitlines()
R = Fr(l1)
c = [Fr(s.strip()) for s in l2.strip("[]").split(",")]
n = len(c) - 1
ok(n == 81, "degree 81")


def positive_on_half_line(P, name):
    """exact: P(z) > 0 for every z >= 0. P: list of Fractions, constant term first."""
    den = 1
    for a in P:
        den = den * a.denominator // math.gcd(den, a.denominator)
    p = [int(a * den) for a in P]
    while p[-1] == 0:
        p.pop()
    deg = len(p) - 1
    assert p[-1] > 0 and p[0] > 0, name

    def shift(q, num):
        """coefficients of q(x + num)"""
        q = list(q)
        for i in range(deg):
            for j in range(deg - 1, i - 1, -1):
                q[j] += num * q[j + 1]
        return q
    M = 1
    while not all(a > 0 for a in shift(p, M)):
        M *= 2
    q = [a * M ** i for i, a in enumerate(p)]                   # p(M x), x in [0, 1]
    L = 1
    for i in range(deg + 1):
        L = L * comb(deg, i) // math.gcd(L, comb(deg, i))
    b = [sum(comb(k, i) * (L // comb(deg, i)) * q[i] for i in range(k + 1)) for k in range(deg + 1)]
    stack, leaves, deepest = [(b, 0)], 0, 0
    while stack:
        row, dep = stack.pop()
        if min(row) > 0:
            leaves += 1
            deepest = max(deepest, dep)
            continue
        assert dep < 200 and row[0] > 0 and row[-1] > 0, name
        left, right, cur = [row[0] << deg], [row[-1] << deg], row
        for s in range(1, deg + 1):
            cur = [cur[i] + cur[i + 1] for i in range(len(cur) - 1)]   # s-th row times 2^s
            left.append(cur[0] << (deg - s))
            right.append(cur[-1] << (deg - s))
        stack.append((left, dep + 1))
        stack.append((right[::-1], dep + 1))
    ok(True, "%s: positive on [0, oo); M = %d, %d leaves, depth %d" % (name, M, leaves, deepest))


# 1a. p(y) - p(R^2) = (R^2 - y) q(y), q > 0 on [0, oo)
r2 = R * R
q = [Fr(0)] * n
q[-1] = -c[-1]
for j in range(n - 1, 0, -1):
    q[j - 1] = r2 * q[j] - c[j]
delta = r2 * q[0] - c[0]
ct = [c[0] + delta] + c[1:]
ok(all((r2 * (q[j] if j < n else 0) - (q[j - 1] if j > 0 else 0)) == ct[j] for j in range(n + 1)),
   "exact factorization (R^2 - y) q(y); correction of the constant term %.6e" % float(delta))
positive_on_half_line(q, "q")

# 1b. the Fourier transform: f(x) = p(x^2) exp(-pi x^2) has transform F(pi y) exp(-pi y), y = xi^2,
#     F(z) = sum_j c_j j! pi^(-j) L_j^(-1/2)(z), L_j^(-1/2)(z) = sum_i (-1)^i binom(j-1/2, j-i) z^i/i!
mp.mp.dps = 700
scale = 10 ** 600
lo_ = Fr(int(mp.floor(scale / mp.pi)), scale)
hi_ = lo_ + Fr(1, scale)


def binom_half(j, k):
    """binom(j - 1/2, k) exactly"""
    x = Fr(1)
    for t in range(k):
        x *= (Fr(2 * j - 1, 2) - t)
    return x / factorial(k)


plo, phi = [lo_ ** j for j in range(n + 1)], [hi_ ** j for j in range(n + 1)]
Flow = []
for i in range(n + 1):
    s = Fr(0)
    for j in range(i, n + 1):
        t = ct[j] * factorial(j) * binom_half(j, j - i) * (-1) ** i / factorial(i)
        s += t * (plo[j] if t > 0 else phi[j])
    Flow.append(s)
# shorten the rationals downwards (a smaller polynomial on z >= 0)
Flow = [Fr(math.floor(a * 10 ** 400), 10 ** 400) for a in Flow]
positive_on_half_line(Flow, "lower polynomial of the transform")

# 1c. constants
mp.mp.dps = 260
Rm = mp.mpf(R.numerator) / R.denominator
cm = [mp.mpf(a.numerator) / a.denominator for a in ct]
F0 = sum(cm[j] * mp.factorial(j) * mp.binomial(j - mp.mpf(1) / 2, j) / mp.pi ** j for j in range(n + 1))
A = Rm * cm[0] / F0
B1 = sum(cm[j] * mp.gammainc(j + 1, 0, mp.pi * Rm ** 2) / mp.pi ** (j + 1) for j in range(n + 1)) / (Rm * F0)


def f(x):
    return mp.polyval(cm[::-1], x * x) * mp.exp(-mp.pi * x * x)


mp.mp.dps = 120
B2 = 2 * mp.quad(lambda v: v * Rm * f(Rm * v) / F0, mp.linspace(0, 1, 9))
mass = 2 * mp.quad(lambda v: Rm * f(Rm * v) / F0, list(mp.linspace(0, 1, 9)) + [2, 3, 4, 6, 8, 12])
ok(abs(B1 - B2) < mp.mpf(10) ** -30, "B by incomplete gamma functions and by quadrature")
ok(abs(mass - 1) < mp.mpf(10) ** -12, "total mass one (quadrature)")
d = (3 - A - B1) / 2
print("     A = %s\n     B = %s\n     d = %s\n     1/d = %s" % (mp.nstr(A, 45), mp.nstr(B1, 45), mp.nstr(d, 45), mp.nstr(1 / d, 45)))
ok(mp.nstr(A, 20).startswith("1.003874269622423133") and mp.nstr(B1, 20).startswith("0.31689022769913378"), "A and B agree with the digits printed by Wiktorowicz")
ok(mp.nstr(1 / d, 22).startswith("1.1910181727398721712"), "1/d agrees with the digits printed by Wiktorowicz")
ok(A <= mp.mpf(11) / 10 and mp.mpf(5) / 6 <= d <= mp.mpf(43) / 50, "hypotheses of the theorem")

# 2. Montgomery-Taylor and the triangle
cc = 1 / mp.sqrt(2)
AM = mp.csc(cc) ** 2 / 4 + cc / 2 * mp.cot(cc)
BM = mp.mpf(1) / 2 + cc / 2 * mp.cot(cc) - mp.csc(cc) ** 2 / 4
dM = (3 - AM - BM) / 2
ok(abs(dM - (mp.mpf(5) / 4 - cc / 2 * mp.cot(cc))) < mp.mpf(10) ** -50 and AM <= mp.mpf(11) / 10 and dM <= mp.mpf(43) / 50,
   "Montgomery-Taylor: A = %s, B = %s, d = 5/4 - (c/2) cot c = %s, 1/d = %s" % (mp.nstr(AM, 12), mp.nstr(BM, 12), mp.nstr(dM, 15), mp.nstr(1 / dM, 15)))
ok(Fr(3 - 1 - Fr(1, 3), 2) == Fr(5, 6), "triangle: d = 5/6")
ok(1 / d < 1 / dM < mp.mpf(6) / 5, "1/d (CGL) < 1/d (MT) < 6/5")

# 3. scalar comparison, d <= 43/50, A <= 11/10
dmax = Fr(43, 50)


def g(be):
    return 3 * be - 1 - (Fr(1, 3) + 2 * dmax) * be * be


ok(g(Fr(3, 5)) > 0 and g(Fr(9, 10)) > 0, "triangle, first branch, at 3/5 and 9/10 (concave between): %s, %s" % (g(Fr(3, 5)), g(Fr(9, 10))))
ok(1 / (1 + Fr(1, 3) * Fr(9, 25)) > dmax, "triangle, second branch, for beta <= 3/5: 25/28 > 43/50")
ok((3 - Fr(11, 10)) * Fr(9, 10) - Fr(11, 10) > 0, "weight W, first branch, for beta >= 9/10")
for k in range(1, 2001):
    be = Fr(k, 2000)
    for AA in (Fr(1), Fr(104, 100), Fr(11, 10)):
        BB = 3 - 2 * dmax - AA
        rW, rF = AA / be + BB * be, 1 / be + be / 3
        best = max(Fr(3, 2) - rW / 2 if be >= Fr(9, 10) else Fr(-1), Fr(3, 2) - rF / 2, 1 / rF)
        assert best >= dmax * be, (be, AA)
ok(True, "grid of 2000 values of beta, three values of A, d = 43/50")
print("%d checks passed" % N[0])
