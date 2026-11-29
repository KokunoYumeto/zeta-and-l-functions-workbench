"""The fibre at discriminant -163: invariants, Hessian identities of four plane cubics, local points, a Kummer column, the generator.
Statement: Section 12 and the cited run.
Run: python -I -B o55_b16a_163.py
Expected output: o55_b16a_163_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import math
import os
import sys
from fractions import Fraction as Fr

import mpmath
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")
import o55_ec as E  # noqa: E402
import o55_lambda_rule as LR  # noqa: E402

mpmath.mp.dps = 50
A = -75065352465446420
B = 7916029533155605844266842
a = (0, 0, 1, A, B)
b2, b4, b6, b8, c4, c6, disc = E.b_invariants(a)
c4r, c6r = 3603136918341428160, -6839449516646443449446551704
print("1. c4, c6 equal the run's:", c4 == c4r, c6 == c6r, " Delta =", sp.factorint(disc), " = -7^6 11^6 19^6 127^6 163^3:",
      disc == -(7 ** 6 * 11 ** 6 * 19 ** 6 * 127 ** 6 * 163 ** 3))

x, y, z, l, m = sp.symbols("x y z l m")
Fs = [
    141*x**3 - 4091*x**2*y + 1075*x**2*z + 570*x*y**2 - 20602*x*y*z - 1325*x*z**2 + 181*y**3 + 11120*y**2*z + 91079*y*z**2 - 8520*z**3,
    5066*x**3 + 10939*x**2*y + 15283*x**2*z - 7672*x*y**2 + 1702*x*y*z - 1433*x*z**2 - 9110*y**3 + 3483*y**2*z + 11639*y*z**2 - 6643*z**3,
    -166*x**3 - 3123*x**2*y + 18441*x**2*z - 1587*x*y**2 + 11100*x*y*z - 601*x*z**2 + 3871*y**3 - 23045*y**2*z - 3357*y*z**2 - 96*z**3,
    126*x**3 - 1902*x**2*y + 1385*x**2*z - 3917*x*y**2 - 32790*x*y*z - 13242*x*z**2 - 1545*y**3 - 14193*y**2*z + 82565*y*z**2 + 21566*z**3,
]
V = (x, y, z)


def hess(F):
    M = sp.Matrix(3, 3, lambda i, j: sp.diff(F, V[i], V[j]))
    return sp.expand(-sp.Rational(1, 2) * M.det())


for i, F in enumerate(Fs, 1):
    H = hess(F)
    G = l * F + m * H
    lhs = hess(G)
    rhs = sp.expand(3 * (c4 * l ** 2 * m + 2 * c6 * l * m ** 2 + c4 ** 2 * m ** 3) * F + (l ** 3 - 3 * c4 * l * m ** 2 - 2 * c6 * m ** 3) * H)
    print("2. F_%d: Hessian syzygy with E's (c4, c6) holds exactly:" % i, sp.expand(lhs - rhs) == 0, flush=True)

Fl = [sp.lambdify((x, y, z), F, "math") for F in Fs]
gl = [[sp.lambdify((x, y, z), sp.diff(F, v), "math") for v in V] for F in Fs]
bad = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 127, 163]
for i in range(4):
    missing = []
    for p in bad:
        found = None
        for X in range(p):
            for Y in range(p):
                for Z in ((1,) if True else ()):
                    pass
        pts = [(X, Y, 1) for X in range(p) for Y in range(p)] + [(X, 1, 0) for X in range(p)] + [(1, 0, 0)]
        for P3 in pts:
            if Fl[i](*P3) % p == 0 and any(g(*P3) % p for g in gl[i]):
                found = P3
                break
        if found is None:
            missing.append(p)
    print("3. F_%d: Hensel-liftable residue point at every p in %s; missing: %s" % (i + 1, bad, missing), flush=True)

w3 = {439: 267, 607: 396}
xP, yP = 0, 2813543945481
for p, s in ((439, 10), (439, 132), (607, 26)):
    oct_ = (s ** 8 + 18 * A * s ** 4 + 27 * (4 * B + 1) * s ** 2 - 27 * A * A) % p
    inv = lambda u: pow(u % p, -1, p)
    xT = s * s * inv(3) % p
    yT = (s ** 3 * inv(6) + A * inv(2 * s) - inv(2)) % p
    on = (yT * yT + yT - (xT ** 3 + A * xT + B)) % p
    mm = (3 * xT * xT + A) * inv(2 * yT + 1) % p
    f = (yP - yT - mm * (xP - xT)) % p
    e = pow(f, (p - 1) // 3, p)
    k = next((k for k in range(3) if pow(w3[p], k, p) == e), None)
    print("4. (p, s) = (%d, %d): octic(s) = %d mod p, T on E: %s, f_T(P) = %d, character exponent %s" % (p, s, oct_, on == 0, f, k))
print("   the run's column: f_T(P) = 169, 76, 453 with vector (1, 1, 2)")

P = (Fr(xP), Fr(yP))
for p in (5, 13, 17, 41, 59):
    n = p + 1 - E.ap_brute(tuple(v % p for v in a), p)   # coefficients reduced mod p (int64 overflow otherwise)
    Pb = (xP % p, yP % p)
    order = None
    Q = None
    for k in range(1, n + 1):
        Q = LR.add(a, Q, (Fr(Pb[0]), Fr(Pb[1]))) if False else None
    # order by repeated addition mod p (my own F_p arithmetic on the general model)
    def addp(R, S):
        if R is None:
            return S
        if S is None:
            return R
        (x1, y1), (x2, y2) = R, S
        if x1 == x2 and (y1 + y2 + 1) % p == 0:
            return None
        if x1 == x2:
            lam = (3 * x1 * x1 + A) * pow((2 * y1 + 1) % p, -1, p) % p
        else:
            lam = (y2 - y1) * pow((x2 - x1) % p, -1, p) % p
        x3 = (lam * lam - x1 - x2) % p
        y3 = (-(lam * (x3 - x1) + y1) - 1) % p
        return (x3, y3)
    R = None
    for k in range(1, n + 1):
        R = addp(R, Pb)
        if R is None:
            order = k
            break
    print("5. p = %d: #E(F_p) = %d, order of P mod p = %s" % (p, n, order))
h = mpmath.mpf("4.33097849359212")
print("   H(2P) = 4 hhat(P) = %s (hhat(P) taken as given); run's bound 17.324" % mpmath.nstr(4 * h, 10))
# numerical minimum of the archimedean term on E(R): sample x over the real locus of the shifted model
rr = sorted(float(zz.real) for zz in np.roots([4.0, float(b2), 2.0 * float(b4), float(b6)]) if abs(zz.imag) < 1e-6 * max(1, abs(zz)))
print("   real roots:", rr)
# archimedean term in the normalization of the Birch-Swinnerton-Dyer formula (twice Silverman's; Tate's series on the shifted model), minimised over a grid of real x >= e1
r0 = math.floor(rr[0]) - 1
a_sh = E.change(tuple(a), r0, 0, 0)
B2, B4, B6, B8, _, _, _ = E.b_invariants(a_sh)
mpmath.mp.dps = 30
def lam_inf_x(xv):
    xs = mpmath.mpf(xv) - r0
    tot = mpmath.log(xs)
    t = 1 / xs
    for n in range(70):
        zz = 1 - B4 * t ** 2 - 2 * B6 * t ** 3 - B8 * t ** 4
        tot += mpmath.mpf(4) ** (-n) / 4 * mpmath.log(zz)
        t = (4 * t + B2 * t ** 2 + 2 * B4 * t ** 3 + B6 * t ** 4) / zz
    return tot
# the real locus is x >= e1, e1 the one real root (numpy's other two 'real' roots are a complex pair with small imaginary part)
_rts = mpmath.polyroots([4, b2, 2 * b4, b6], maxsteps=400, extraprec=600)
e1 = mpmath.re(min(_rts, key=lambda zz: abs(mpmath.im(zz))))
print("   roots (mpmath):", [mpmath.nstr(zz, 12) for zz in _rts])
best = None
grid = [mpmath.mpf(10) ** (k / 40) for k in range(-120, 641)]                       # d = x - e1 from 1e-3 to 1e16
grid += [mpmath.mpf(k) * 10 ** 6 for k in range(1, 1000)]                          # x - e1 up to 1e9, linear
for d in grid:
    v = lam_inf_x(e1 + d)
    if best is None or v < best[0]:
        best = (v, d)
print("   e1 = %s; min of the archimedean term over x = e1 + d (%d points, d from 1e-3 to 1e16): %s at d = %s; run's bound 13/20" % (
    mpmath.nstr(e1, 15), len(grid), mpmath.nstr(best[0], 10), mpmath.nstr(best[1], 6)))
