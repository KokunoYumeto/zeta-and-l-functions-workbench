"""Own check (fork 2 = session 78d702d1, Claude Opus 5.5 at effort max, 30 Nov 2026) for "Finite heat-flow tests for the simplicity of
the Riemann zeros, after de Bruijn, Newman and Shi" (E_ALPA_04_HEAT).
1. the local partition: exact Newton determinants of heat-evolved polynomials for all multiplicity patterns with at most 3 centres and
   degree at most 6: orders v_k and leading coefficients c_k of Proposition 5.1; the two printed determinant lists; the first negative
   minor D_{r+1}'(0); C(m,a) against Hermite roots;
2. orbital radii: phi_2, phi_3 by the HCIZ formula against Haar sampling; r_2 = pi, r_3 = 2 pi/sqrt3 and r_4, ..., r_7 from the Wronskian
   formula; the bounds pi/h_m <= r_m <= (m-1) pi/h_m, r_m^2 >= 4 pi^2 (m+1)/(3 m^2), (m-1) r_m^2 >= pi^2; the sinc parabola;
3. the Jensen threshold on polynomials with a double and with a triple zero: a j_*(-a) -> x_*^2/8 (numerically);
4. p_0 = xi''(1/2)/(8 xi(1/2)); the contour data (boundary minima on grids, the eight sign changes, the counts 1 and 8);
5. the constants of Lemma 8.1 and Corollary 8.2; the comparison of L_T and L_J.
usage: python -I -B fork2_heat_check.py"""
import itertools
import math
import random

import mpmath as mp
import numpy as np
import sympy as sp

z, t = sp.symbols("z t")


def heat(P):   # exp(-t D^2) P
    out, D, k = 0, P, 0
    while D != 0:
        out += (-t) ** k / sp.factorial(k) * D
        D = sp.diff(D, z, 2)
        k += 1
    return sp.expand(out)


def power_sums(H, M, n):   # Newton: power sums of the roots of a monic polynomial in z, coefficients polynomials in t
    c = sp.Poly(H, z).all_coeffs()
    assert c[0] == 1
    e = [sp.Integer(1)] + [(-1) ** i * c[i] for i in range(1, M + 1)]
    p = [sp.Integer(M)]
    for k in range(1, n):
        s = 0
        for i in range(1, min(k, M + 1)):
            if i <= M:
                s += (-1) ** (i - 1) * e[i] * p[k - i]
        if k <= M:
            s += (-1) ** (k - 1) * k * e[k]
        p.append(sp.expand(s))
    return p


def Cma(m, a):
    r = 1 if a == 0 else m**a
    for l in range(1, a):
        r *= (m - l) ** (a - l)
    return r


def vks(ms):
    b = sorted(x for m in ms for x in range(m))
    return list(itertools.accumulate(b))


def lead(ms, cs, k, v):
    tot = 0
    for a in itertools.product(*[range(m + 1) for m in ms]):
        if sum(a) == k and sum(x * (x - 1) // 2 for x in a) == v:
            term = 1
            for m, x in zip(ms, a):
                term *= Cma(m, x)
            for i in range(len(cs)):
                for j in range(i + 1, len(cs)):
                    term *= (cs[j] - cs[i]) ** (2 * a[i] * a[j])
            tot += term
    return 2**v * tot


def dets(ms, cs):
    P = sp.Integer(1)
    for m, c in zip(ms, cs):
        P *= (z - c) ** m
    M = sum(ms)
    H = heat(sp.expand(P))
    S = power_sums(H, M, 2 * M)
    return [sp.expand(sp.Matrix(k, k, lambda u, v: S[u + v]).det(method="berkowitz")) for k in range(1, M + 1)]


n = 0
for r in (1, 2, 3):
    cs = [0, 1, 3][:r]
    for ms in itertools.product(range(1, 5), repeat=r):
        if sum(ms) > 6:
            continue
        Ds = dets(ms, cs)
        for k, (D, v) in enumerate(zip(Ds, vks(ms)), 1):
            p = sp.Poly(D, t)
            low = min(mm[0] for mm in p.monoms())
            assert low == v and p.coeff_monomial(t**v) == lead(ms, cs, k, v) > 0, (ms, k)
            n += 1
        if r < sum(ms):
            D = sp.Poly(Ds[r], t)
            Q = lambda x: sp.prod([x - c for c in cs])
            dQ = [sp.prod([c - c2 for c2 in cs if c2 != c]) for c in cs]
            assert D.coeff_monomial(t) == 2 * Ds[r - 1].subs(t, 0) * sum(m * (m - 1) * q**2 for m, q in zip(ms, dQ))
D = dets((3, 1), (0, 1))
assert D[:3] == [4, 96 * t + 3, 9216 * t**3 + 864 * t**2 + 36 * t] and sp.Poly(D[3], t).coeff_monomial(t**3) == 864
D = dets((2, 2), (0, 1))
assert [sp.Poly(x, t).coeff_monomial(t**v) for x, v in zip(D, (0, 0, 1, 2))] == [4, 4, 32, 64]
for m in range(1, 7):
    roots = np.sort(np.roots(np.array([float(c) for c in sp.Poly(sp.expand(2 ** sp.Rational(-m, 2) * sp.hermite(m, z / sp.sqrt(2))), z).all_coeffs()])).real)
    for a in range(0, m + 1):
        s = sum(np.prod([(y - x) ** 2 for x, y in itertools.combinations(c, 2)]) for c in itertools.combinations(roots, a))
        assert abs(s - Cma(m, a)) < 1e-6 * max(1, Cma(m, a)), (m, a, s)
print("1. %d Newton determinants: orders and leading coefficients as stated; the two lists; C(m,a) for m <= 6" % n)

# 2
mp.mp.dps = 40


def hroots(m):
    c = [0] * (m + 1)
    for k in range(m // 2 + 1):
        c[2 * k] = mp.mpf((-1) ** k * math.factorial(m)) / (2**k * math.factorial(k) * math.factorial(m - 2 * k))
    return sorted((mp.re(x) for x in mp.polyroots(c, maxsteps=400, extraprec=400)))


def phi(h, lam):
    m = len(h)
    M = mp.matrix(m, m)
    for i in range(m):
        for j in range(m):
            M[i, j] = mp.exp(1j * h[i] * lam[j])
    dl = mp.mpf(1)
    for i in range(m):
        for j in range(i + 1, m):
            dl *= (1j * h[i] - 1j * h[j]) * (lam[i] - lam[j])
    return mp.re(mp.det(M) / dl) * mp.fprod(math.factorial(j) for j in range(1, m))


rng = np.random.default_rng(1)


def haar(m):
    g = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
    q_, r_ = np.linalg.qr(g)
    return q_ * (np.diag(r_) / abs(np.diag(r_)))


for m in (2, 3, 4):
    h = [float(x) for x in hroots(m)]
    lam = np.array([0.0, 1.3, 2.1, 3.0][:m])
    s = np.mean([np.exp(1j * np.trace(np.diag(h) @ u @ np.diag(lam) @ u.conj().T)) for u in (haar(m) for _ in range(20000))])
    assert abs(s.real - float(phi(hroots(m), [mp.mpf(x) for x in lam]))) < 0.03
for _ in range(20):
    lam = [mp.mpf(random.uniform(0, 4)) for _ in range(3)]
    pr = mp.fprod(mp.sinc(mp.sqrt(3) / 2 * (lam[i] - lam[j])) for i, j in ((0, 1), (0, 2), (1, 2)))
    assert abs(phi(hroots(3), lam) - pr) < 1e-20
R = {}
for m in range(2, 8):
    h = hroots(m)
    dP = [mp.fprod(1j * h[i] - 1j * h[j] for j in range(m) if j != i) for i in range(m)]

    def Sd(p, x):
        return mp.re(sum((1j * h[i]) ** p * mp.exp(1j * h[i] * x) / dP[i] for i in range(m)))

    def W(k, x):
        return mp.det(mp.matrix(k + 1, k + 1) + mp.matrix([[Sd(p + q_, x) for q_ in range(k + 1)] for p in range(k + 1)]))

    best = None
    for k in range(0, (m - 2) // 2 + 1):
        d = (k + 1) * (m - 1 - k)
        c = mp.mpf((-1) ** (k * (k + 1) // 2)) * mp.fprod(mp.mpf(math.factorial(j)) / math.factorial(m - 1 - j) for j in range(k + 1))
        f = lambda x: W(k, x) / (c * x**d)
        assert abs(f(mp.mpf("1e-3")) - 1) < 1e-4
        xs = [mp.mpf(i) / 100 for i in range(10, 1400)]
        prev = f(xs[0])
        pp = None
        for i in range(1, len(xs)):
            cur = f(xs[i])
            if prev > 0 >= cur:
                zr = mp.findroot(f, (xs[i - 1], xs[i]), solver="anderson", tol=1e-25)
                break
            if pp is not None and pp > prev < cur and prev < mp.mpf("1e-4"):   # tangential zero
                g = lambda x: mp.diff(f, x)
                zr = mp.findroot(g, xs[i - 1])
                if abs(f(zr)) < 1e-15:
                    break
            pp, prev = prev, cur
        else:
            zr = None
        if zr is not None and (best is None or zr < best):
            best = zr
    R[m] = best
    hm = max(h)
    assert mp.pi / hm - mp.mpf("1e-12") <= best <= (m - 1) * mp.pi / hm + mp.mpf("1e-12")
    assert best**2 >= 4 * mp.pi**2 * (m + 1) / (3 * m * m) and (m - 1) * best**2 >= mp.pi**2 - mp.mpf("1e-12")
assert abs(R[2] - mp.pi) < 1e-10 and abs(R[3] - 2 * mp.pi / mp.sqrt(3)) < 1e-7
for m in (2, 3, 4):   # a negative value just beyond r_m, none below (random spectra)
    h = hroots(m)
    neg = 0
    for _ in range(300):
        x = sorted(random.random() for _ in range(m))
        lam = [mp.mpf(v) for v in x]
        scale = (R[m] * mp.mpf("0.98")) / (lam[-1] - lam[0])
        assert phi(h, [v * scale for v in lam]) > -mp.mpf("1e-25")
    for _ in range(3000):
        x = [0.0] + sorted(random.random() for _ in range(m - 2)) + [1.0]
        lam = [mp.mpf(v) * R[m] * mp.mpf("1.1") for v in x]
        if phi(h, lam) < 0:
            neg += 1
            break
    assert neg
for i in range(1, 4000):
    u = i * 0.01
    assert math.sin(u) / u >= 0.5 - u * u / (2 * math.pi**2) - 1e-12
print("2. r_m for m = 2..7:", {m: mp.nstr(v, 8) for m, v in R.items()}, "; bounds hold")

# 3
mp.mp.dps = 30


def jstar(zs, a, nmax):
    """zs: positive zeros with multiplicity of an even polynomial H_0; first N with a nonreal zero of J_{N,a}"""
    P = np.poly1d([1.0])
    H = sp.Integer(1)
    for x in zs:
        H *= 1 - z**2 / sp.Rational(x) ** 2
    H = sp.Poly(sp.expand(H), z)
    cur, out, k = H, sp.Poly(0, z), 0
    while not cur.is_zero:
        out = out + cur * (sp.Rational(a) ** k / sp.factorial(k))
        cur = cur.diff(z).diff(z)
        k += 1
    w = sp.symbols("w")
    d = len(zs)
    cf = [out.coeff_monomial(z ** (2 * k)) * (-1) ** k for k in range(d + 1)]   # F_a(w) with z^2 = -w
    cf = [c / cf[0] for c in cf]
    lo, hi = d, nmax

    def bad(N):
        pol = [cf[k] * sp.ff(N, k) for k in range(d + 1)]
        # real-rootedness by Sturm count on exact rationals
        q_ = sp.Poly(list(reversed(pol)), w)
        return sp.count_roots(q_) < len(sp.factor_list(q_)[1]) * 0 + sp.Poly(q_, w).degree() - 0 if sp.gcd(q_, q_.diff(w)).degree() == 0 else True

    if not bad(hi):
        return None
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if bad(mid):
            hi = mid
        else:
            lo = mid
    return hi


rows = []
for zs, xs_ in (((1, 1, 2, 3), 1), ((1, 2, 2, 3), 2), ((1, 1, 1, 2), 1), ((2, 3, 3), 3)):
    for a in (sp.Rational(1, 400), sp.Rational(1, 3000), sp.Rational(1, 20000)):
        j = jstar(zs, a, int(40 * xs_**2 / 8 / float(a)) + 20)
        rows.append((zs, float(a), j, float(a) * j / (xs_**2 / 8)))
last = [r for r in rows if r[1] < 1e-4]
assert all(abs(r[3] - 1) < 0.03 for r in last), rows
print("3. a j_*/(x_*^2/8) at a = 1/20000:", [(r[0], round(r[3], 4)) for r in last])

# 4
mp.mp.dps = 40
xi = lambda s: mp.mpf(1) / 2 * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
p0 = mp.diff(xi, mp.mpf(1) / 2, 2, h=mp.mpf("1e-9")) / (8 * xi(mp.mpf(1) / 2))
c = mp.taylor(xi, mp.mpf(1) / 2, 2)
assert abs(2 * c[2] / (8 * c[0]) - mp.mpf("0.00577624827885474269723345260758")) < mp.mpf("1e-25")
mp.mp.dps = 25
H0 = lambda zz: xi(mp.mpf(1) / 2 + 1j * zz / 2) / 8
H0r = lambda x: mp.re(H0(mp.mpf(x)))
for T, lim, cnt in ((20, mp.mpf("1e-6"), 1), (45, mp.mpf("1e-14"), 8)):
    mn = mp.inf
    for i in range(0, 40 * T + 1):
        x = mp.mpf(i) * 2 * T / (40 * T)
        mn = min(mn, abs(H0(x + 1j * mp.mpf("0.25"))))
    for i in range(-25, 26):
        for x in (0, 2 * T):
            mn = min(mn, abs(H0(mp.mpf(x) + 1j * mp.mpf(i) / 100)))
    assert mn > lim, (T, mn)
    pts = [(28, 29), (42, 43), (50, 51), (60, 61), (65, 66), (75, 76), (81, 82), (86, 87)]
    assert sum(1 for a_, b_ in pts if b_ <= 2 * T and H0r(a_) * H0r(b_) < 0) == cnt
    print("4. T=%d: boundary minimum on a grid %s > %s; sign changes %d" % (T, mp.nstr(mn, 5), mp.nstr(lim, 2), cnt))

# 5
assert -mp.zeta(2, derivative=1) / mp.zeta(2) < mp.mpf(3) / 5
assert sum(mp.mpf(1) / j for j in range(1, 7)) - mp.log(7) > 0.5 and mp.log(2 * mp.pi) > mp.mpf(9) / 5
for g in range(10, 400):
    assert mp.mpf(1) / 2 * mp.log(g) + mp.mpf(4) / g**2 - mp.mpf(1) / 20 < mp.log(g) / 2
assert mp.mpf("97.632") * mp.pi / mp.sqrt(2) > mp.mpf("216.88") and mp.mpf("97.632") ** 2 / 2 == mp.mpf("4766.003712") or abs(mp.mpf("97.632") ** 2 / 2 - mp.mpf("4766.003712")) < 1e-12
assert mp.pi / 4 * mp.sqrt(mp.mpf(10) / 3) * mp.exp(mp.mpf(16) / 3) > 297
H = mp.mpf(3) * 10**12
assert 2 * mp.sqrt(2) * mp.pi / 3 * H / mp.sqrt(mp.log(H)) > mp.mpf("1.65e12") and H**2 / 2 == mp.mpf("4.5e24") and mp.log(H) < mp.mpf("28.8")
for L in (10, 1000, 1e8):
    gs = mp.sqrt(2 * L)
    assert abs(2 * mp.sqrt(2) * mp.pi / 3 * gs / mp.sqrt(mp.log(gs)) - 4 * mp.pi / 3 * mp.sqrt(L / mp.log(gs))) < 1e-8
    assert abs(mp.pi * mp.sqrt(mp.mpf(3) / 8) * gs * mp.sqrt(mp.log(gs)) - mp.sqrt(3) * mp.pi / 2 * mp.sqrt(L * mp.log(gs))) < 1e-6
print("5. Lemma 8.1 and Corollary 8.2: constants and comparisons hold")
print("ALL CHECKS PASS")
