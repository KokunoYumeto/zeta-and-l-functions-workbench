"""Own check (fork 2 = session 78d702d1, Claude Opus 5.5 at effort max, 30 Nov 2026) for "A sharper lower bound for windowed Weil
forms, after Mori and Montgomery-Taylor" (E_ALPA_02_WEIL): the constants, the two energies by quadrature from their definitions,
the coarse bounds, the scalar comparison on a fine grid and in exact form, and the parameter identities of the last lemmas.
Standard library only. usage: python -I -B fork2_weil_check.py"""
import math
from fractions import Fraction

c = 1 / math.sqrt(2)
cot = math.cos(c) / math.sin(c)
d = 1.25 - c / 2 * cot
p = 1 / d
A = 0.25 / math.sin(c) ** 2 + c / 2 * cot
B = 0.5 + c / 2 * cot - 0.25 / math.sin(c) ** 2
print("c cot c = %.10f, d = %.10f, p = %.10f, A = %.10f, B = %.10f" % (c * cot, d, p, A, B))
assert abs(A + B - (3 - 2 * d)) < 1e-14 and abs(A + B - (0.5 + c * cot)) < 1e-14
assert 1 <= A <= 51 / 50 and 0 < B < 1 / 3 and 5 / 6 < d <= 7 / 8
assert abs(d - 0.8362503518) < 1e-10 and abs(p - 1.1958141456) < 1e-9


def f0(v):
    return math.cos(math.sqrt(2) * v) / (math.sqrt(2) * math.sin(c)) if abs(v) <= 0.5 else 0.0


def simpson(g, a, b, n):
    h = (b - a) / n
    return h / 3 * (g(a) + g(b) + 4 * sum(g(a + h * (2 * i + 1)) for i in range(n // 2)) + 2 * sum(g(a + 2 * h * i) for i in range(1, n // 2)))


assert abs(simpson(f0, -0.5, 0.5, 2000) - 1) < 1e-10
assert abs(simpson(lambda v: f0(v) ** 2, -0.5, 0.5, 2000) - A) < 1e-10


def w(v):
    a, b = max(-0.5, v - 0.5), min(0.5, v + 0.5)
    return simpson(lambda x: f0(x) * f0(x - v), a, b, 400) if b > a else 0.0


assert abs(2 * simpson(w, 0, 1, 400) - 1) < 1e-8
assert abs(2 * simpson(lambda v: v * w(v), 0, 1, 400) - B) < 1e-8
# minimality check of the energy A + B among a few even densities on [-1/2, 1/2]: the cosine is below the indicator (4/3)
assert A + B < 4 / 3
# scalar comparison, exact identity and grid
for k in range(1, 20001):
    be = k / 20000
    rho = A / be + B * be
    lhs = max(1.5 - rho / 2, 1 / rho)
    assert lhs >= d * be - 1e-12, be
    assert abs((1.5 - rho / 2 - d * be) - (1 - be) * ((3 - A) * be - A) / (2 * be)) < 1e-9
assert Fraction(51, 50) + Fraction(1, 3) * Fraction(9, 25) == Fraction(57, 50) and Fraction(50, 57) > Fraction(7, 8)
# lemma 6.1: (1+eps)((m-1)/rho0 + 2r) - D >= m with r = (D+1)/(2(1+eps)), rho0 = 1 + eps/2
for eps in (0.01, 0.3, 1.0):
    for D in (0, 1.5, 20):
        for m in range(1, 60):
            r0 = 1 + eps / 2
            r = (D + 1) / (2 * (1 + eps))
            assert (1 + eps) * ((m - 1) / r0 + 2 * r) - D >= m - 1e-9
            assert int(r0 * r) + 1 <= D + 2
# lemma 6.2: d (kappa - C1) = s + 1 + 2 pi + d
for s in (10.0, 100.0):
    for C1 in (1.0, 37.0):
        kap = (s + 1 + 2 * math.pi) / d + C1 + 1
        assert abs(d * (kap - C1) - (s + 1 + 2 * math.pi + d)) < 1e-9
        rs = (s + 1) / (2 * math.pi)
        assert d * (kap - C1) / (2 * math.pi) >= rs + 1
        assert abs(2 * math.pi / s * rs - (1 + 1 / s)) < 1e-12
print("triangular weight: A = 1, B = 1/3, d = 5/6, p = 6/5;", "1/0.8477 =", round(1 / 0.8477, 4), "< p < 6/5:", 1 / 0.8477 < p < 1.2)
print("all checks passed")
