"""The Heisenberg-three cover at base point lambda: the symbolic identities, and the two lambda-families for lambda = 2..40 (ranks, L-values, heights, generators, analytic Sha).
Statement: WB-0018.010, WB-0018.011, WB-0018.016.
Run: python -I -B o55_lambda_rule.py 2 40 OUT.json
Expected output: o55_lambda_rule_2_40_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import json
import math
import os
import sys
from fractions import Fraction as Fr

import mpmath
import numpy as np
import sympy as sp
from scipy.special import exp1, roots_laguerre

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_ec as E  # noqa: E402
import bsd_family as BF  # noqa: E402  (pure functions only; its main is guarded)
import o55_cubic_family as CF  # noqa: E402  (main guarded; reads o55_cubic_convention.json)

sys.set_int_max_str_digits(0)
mpmath.mp.dps = 40
EULER = 0.57721566490153286061
SL, WL = roots_laguerre(80)


# ---------------------------------------------------------------- part 1: the rule, symbolically
def part1():
    l, u, v = sp.symbols("l u v")
    X = l ** 3 + 3 * l ** 2 - 6 * l + 1
    Y = -l ** 3 + 6 * l ** 2 - 3 * l - 1
    Z = 3 * (l ** 2 - l + 1)
    D = l * (l - 1)
    out = {}
    out["sylvester"] = sp.expand(X ** 3 + Y ** 3 - D * Z ** 3) == 0
    j = 256 * (l ** 2 - l + 1) ** 3 / (l ** 2 * (l - 1) ** 2)
    out["2j/(l(1-l)) = (-8(l^2-l+1)/(l(l-1)))^3"] = sp.simplify(2 * j / (l * (1 - l)) - (-8 * (l ** 2 - l + 1) / (l * (l - 1))) ** 3) == 0
    out["(l, l) on y^2 = x^3 - D x"] = sp.expand(l ** 3 - D * l - l ** 2) == 0
    out["(1, 1) on C_l"] = sp.expand(l * 1 - (l - 1) * 1 - 1) == 0
    # projective point counts: C_l: l U^3 - (l-1) V^3 - W^3 = 0 against U^3 + V^3 - D W^3 = 0 over F_p
    agree = tot = 0
    for lam in (2, 3, 4, 5, 7, 10, 13, 22, 40, Fr(1, 2), Fr(-2, 3), Fr(5, 7)):
        lam = Fr(lam)
        Dq = lam * (lam - 1)
        for p in [q for q in E.primes_upto(150).tolist() if q > 3]:
            if any(x.numerator % p == 0 or x.denominator % p == 0 for x in (lam, lam - 1)):
                continue
            def cnt(c1, c2, c3):
                n = 0
                for U in range(p):
                    for V in range(p):
                        for W in range(p):
                            if (U, V, W) == (0, 0, 0):
                                continue
                            if (c1 * U ** 3 + c2 * V ** 3 + c3 * W ** 3) % p == 0:
                                n += 1
                return n // (p - 1)
            li = lam.numerator * pow(lam.denominator, -1, p) % p
            Di = Dq.numerator * pow(Dq.denominator, -1, p) % p
            a = cnt(li, -(li - 1) % p, -1 % p)
            b = cnt(1, 1, -Di % p)
            tot += 1
            agree += int(a == b)
            if p > 40:
                break
    out["#C_l(F_p) = #C_D(F_p)"] = "%d of %d (12 lambda, primes 5..41)" % (agree, tot)
    # companion: Y^2 = X^3 + j^2 and Y^2 = X^3 - 27 j^2 have equal a_p (3-isogenous); integer lambda only
    agree = tot = 0
    for lam in (2, 3, 4, 5, 6, 9, 11):
        jj = Fr(256 * (lam * lam - lam + 1) ** 3, lam * lam * (lam - 1) ** 2)
        k1 = jj * jj
        num, den = k1.numerator, k1.denominator
        # scale to integers: k -> k * den^6 / den^... use k * den^6 (a sixth power multiple) / keep integral
        kk1 = num * den ** 5
        kk2 = -27 * num * den ** 5
        for p in [q for q in E.primes_upto(400).tolist() if q > 3 and (6 * lam * (lam - 1) * den * num) % q != 0]:
            tot += 1
            agree += int(E.ap_brute((0, 0, 0, 0, kk1 % p), p) == E.ap_brute((0, 0, 0, 0, kk2 % p), p))
    out["a_p(X^3 + j^2) = a_p(X^3 - 27 j^2)"] = "%d of %d" % (agree, tot)
    # lambda = 3: X^3 + j(3)^2 is y^2 = x^3 + 9 up to sixth powers; X^3 - 27 j(3)^2 is y^2 = x^3 - 243
    j3 = Fr(256 * 7 ** 3, 9 * 4)
    q1 = j3 * j3 / 9
    out["j(3)^2 / 9 is a sixth power"] = round(float(q1) ** (1 / 6)) ** 6 == q1 or Fr(round(q1.numerator ** (1 / 6)) ** 6, round(q1.denominator ** (1 / 6)) ** 6) == q1
    return out


# ---------------------------------------------------------------- curve arithmetic over Q and F_q
def add(a, P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 + y2 + a[0] * x2 + a[2] == 0:
        return None
    if x1 == x2:
        lam = (3 * x1 * x1 + 2 * a[1] * x1 + a[3] - a[0] * y1) / (2 * y1 + a[0] * x1 + a[2])
    else:
        lam = (y2 - y1) / (x2 - x1)
    nu = y1 - lam * x1
    x3 = lam * lam + a[0] * lam - a[1] - x1 - x2
    return (x3, -(lam + a[0]) * x3 - nu - a[2])


def mul(a, k, P):
    R, Q = None, P
    neg = k < 0
    k = abs(k)
    while k:
        if k & 1:
            R = add(a, R, Q)
        Q = add(a, Q, Q)
        k >>= 1
    if neg and R is not None:
        R = (R[0], -R[1] - a[0] * R[0] - a[2])
    return R


def add_q(A, B, P, Q, q):
    """short model y^2 = x^3 + A x + B over F_q; points (x, y) or None."""
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1 + y2) % q == 0:
        return None
    if x1 == x2:
        lam = (3 * x1 * x1 + A) * pow(2 * y1, -1, q) % q
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, q) % q
    x3 = (lam * lam - x1 - x2) % q
    return (x3, (lam * (x1 - x3) - y1) % q)


def mul_q(A, B, k, P, q):
    R, Q = None, P
    while k:
        if k & 1:
            R = add_q(A, B, R, Q, q)
        Q = add_q(A, B, Q, Q, q)
        k >>= 1
    return R


def disc(a):
    return E.b_invariants(a)[6]


def iroot(n, k):
    r = int(round(n ** (1.0 / k))) if n < 2 ** 1000 else int(round(math.exp(math.log(n) / k)))
    for c in (r - 1, r, r + 1):
        if c > 0 and c ** k == n:
            return c
    raise ValueError("not a perfect power")


def minimal_with_transform(a, primes):
    am = tuple(a)
    for p in primes:
        am = E.tate(am, p)[3]
    q = Fr(disc(tuple(a)), disc(am))
    assert q.denominator == 1 and q > 0
    u = iroot(q.numerator, 12)
    a1, a2, a3, a4, a6 = a
    b1, b2, b3, b4, b6 = am
    s = Fr(u * b1 - a1, 2)
    r = Fr(u * u * b2 - a2 + s * a1 + s * s, 3)
    t = Fr(u ** 3 * b3 - a3 - r * a1, 2)
    return am, (u, r, s, t)


def map_point(P, tr):
    u, r, s, t = tr
    x, y = Fr(P[0]), Fr(P[1])
    return ((x - r) / u ** 2, (y - s * (x - r) - t) / u ** 3)


def on_curve(a, P):
    x, y = P
    return y * y + a[0] * x * y + a[2] * y == x ** 3 + a[1] * x * x + a[3] * x + a[4]


# ---------------------------------------------------------------- period, heights, L-series
def period(a):
    b2, b4, b6, b8, c4, c6, _ = E.b_invariants(a)
    roots = mpmath.polyroots([4, b2, 2 * b4, b6], maxsteps=200, extraprec=200)
    real = sorted([mpmath.re(z) for z in roots if abs(mpmath.im(z)) < mpmath.mpf(10) ** (-25) * (1 + abs(z))])
    if len(real) == 3:
        e3, e2, e1 = real
        return 2 * mpmath.pi / mpmath.agm(mpmath.sqrt(e1 - e3), mpmath.sqrt(e1 - e2))
    e1 = real[-1]
    beta = mpmath.sqrt(3 * e1 ** 2 + mpmath.mpf(b2) * e1 / 2 + mpmath.mpf(b4) / 2)
    alpha = 3 * e1 + mpmath.mpf(b2) / 4
    return 2 * mpmath.pi / mpmath.agm(2 * mpmath.sqrt(beta), mpmath.sqrt(2 * beta + alpha))


def height_local(a, P, k=12):
    """PARI normalization; a must be the minimal model and kP in the identity component everywhere (c_p | k)."""
    Q = mul(a, k, (Fr(P[0]), Fr(P[1])))
    if Q is None:            # P is torsion (sums of basis candidates can be torsion)
        return mpmath.mpf(0)
    x = Q[0]
    d = math.isqrt(x.denominator)
    assert d * d == x.denominator
    b2, b4, b6, b8, _, _, _ = E.b_invariants(a)
    roots = np.roots([4.0, float(b2), 2.0 * float(b4), float(b6)])
    rr = sorted(float(z.real) for z in roots if abs(z.imag) < 1e-9 * max(1.0, abs(z)))
    r = math.floor(rr[0]) - 1
    a_sh = E.change(tuple(a), r, 0, 0)
    B2, B4, B6, B8, _, _, _ = E.b_invariants(a_sh)
    xs = mpmath.mpf(x.numerator) / x.denominator - r
    assert xs > 0
    tot = mpmath.log(xs)
    t = 1 / xs
    for n in range(60):
        z = 1 - B4 * t ** 2 - 2 * B6 * t ** 3 - B8 * t ** 4
        tot += mpmath.mpf(4) ** (-n) / 4 * mpmath.log(z)
        t = (4 * t + B2 * t ** 2 + 2 * B4 * t ** 3 + B6 * t ** 4) / z
    return (2 * mpmath.log(d) + tot) / k ** 2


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


# ---------------------------------------------------------------- traces
S1 = None


def quartic_ap(D, P):
    a, b, iota = BF.two_squares(P)
    k = BF.quartic_k(D, P, (P - 1) // 4, iota).astype(np.int64)
    VA = np.stack([2 * a, S1 * 2 * b, -2 * a, -S1 * 2 * b])
    ap = np.where(k == 255, 0, VA[np.minimum(k, 3), np.arange(len(P))])
    return ap


def validate_quartic():
    global S1
    P = E.primes_upto(600)
    P = P[P % 4 == 1]
    res = {}
    for s1 in (1, -1):
        S1 = s1
        good = tot = 0
        for D in (2, 6, 12, 20, 30, 42, 56, 72, 90, 240, 1056):
            ap = quartic_ap(D, P)
            for p, v in zip(P.tolist(), ap.tolist()):
                if (2 * D) % p == 0:
                    continue
                tot += 1
                good += int(E.ap_brute((0, 0, 0, -D, 0), p) == v)
        res[s1] = (good, tot)
    best = [s for s, (g, t) in res.items() if g == t]
    assert len(best) == 1, res
    S1 = best[0]
    return res


def validate_cubic():
    P = E.primes_upto(600)
    P = P[P % 3 == 1]
    good = tot = 0
    for D in (2, 6, 12, 20, 30, 42, 56, 72, 90, 702):
        ap, _, _, _ = CF.traces(D, P)
        for p, v in zip(P.tolist(), ap.tolist()):
            if (6 * D) % p == 0:
                continue
            tot += 1
            good += int(E.ap_brute((0, 0, 0, 0, -432 * D * D), p) == v)
    assert good == tot
    return (good, tot)


def factor_set(n):
    f, d = set(), 2
    n = abs(n)
    while d * d <= n:
        while n % d == 0:
            f.add(d)
            n //= d
        d += 1
    if n > 1:
        f.add(n)
    return sorted(f)


# ---------------------------------------------------------------- saturation
def halving_rational(A, B, R):
    """Is R = 2S for some S in E(Q), E: y^2 = x^3 + A x + B?"""
    X = sp.symbols("X")
    xr = sp.Rational(R[0].numerator, R[0].denominator)
    b4, b6, b8 = 2 * A, 4 * B, -A * A
    quart = sp.Poly(X ** 4 - b4 * X ** 2 - 2 * b6 * X - b8 - xr * (4 * X ** 3 + 2 * b4 * X + b6), X)
    for r in quart.ground_roots().keys():
        v = r ** 3 + A * r + B
        if v >= 0 and sp.sqrt(v).is_rational:
            return True
    return False


def divide_point(A, B, R, ell):
    """A rational S with ell S = R on y^2 = x^3 + A x + B (ell = 2: halving quartic; ell = 3: x(3S) = x - psi2 psi4/psi3^2),
    or None."""
    X = sp.symbols("X")
    xr = sp.Rational(R[0].numerator, R[0].denominator)
    if ell == 2:
        poly = X ** 4 - 2 * A * X ** 2 - 8 * B * X + A * A - xr * (4 * X ** 3 + 4 * A * X + 4 * B)
    else:
        psi3 = 3 * X ** 4 + 6 * A * X ** 2 + 12 * B * X - A * A
        f4 = 2 * X ** 6 + 10 * A * X ** 4 + 40 * B * X ** 3 - 10 * A * A * X ** 2 - 8 * A * B * X - 2 * A ** 3 - 16 * B * B
        poly = (X - xr) * psi3 ** 2 - (4 * X ** 3 + 4 * A * X + 4 * B) * f4
    a = (0, 0, 0, A, B)
    for r in sp.Poly(sp.expand(poly), X).ground_roots().keys():
        v = r ** 3 + A * r + B
        if v < 0:
            continue
        s = sp.sqrt(v)
        if not s.is_rational:
            continue
        for yy in (s, -s):
            S = (Fr(int(r.p), int(r.q)), Fr(int(sp.Rational(yy).p), int(sp.Rational(yy).q)))
            if mul(a, ell, S) == (Fr(R[0]), Fr(R[1])):
                return S
    return None


def saturate_23(A, B, P, tors_pts):
    """Divide P (modulo torsion) by 2 and 3 as long as possible; returns (G, k) with P = k G + t."""
    a = (0, 0, 0, A, B)
    G, k = (Fr(P[0]), Fr(P[1])), 1
    changed = True
    while changed:
        changed = False
        for ell in (2, 3):
            for t in [None] + tors_pts:
                R = add(a, G, t) if t is not None else G
                S = divide_point(A, B, R, ell)
                if S is not None:
                    G, k, changed = S, k * ell, True
                    break
            if changed:
                break
    return G, k


def sieve_odd(A, B, P, ell, nq):
    """The first prime q showing P not in ell E(Q) (q good, ell | #E(F_q) = nq[q], (#E/ell) Pbar != O), or None."""
    x, y = Fr(P[0]), Fr(P[1])
    for q, n in nq.items():
        if (x.denominator % q == 0) or (y.denominator % q == 0):
            continue
        if n % ell:
            continue
        Pb = (x.numerator * pow(x.denominator, -1, q) % q, y.numerator * pow(y.denominator, -1, q) % q)
        if mul_q(A % q, B % q, n // ell, Pb, q) is not None:
            return q
    return None


# ---------------------------------------------------------------- point search (rank 2)
def search_quartic(D, bound=1500, dmax=12):
    pts = []
    for d in range(1, dmax + 1):
        d2, d4 = d * d, d ** 4
        for n in range(-bound, bound + 1):
            if n == 0 or math.gcd(n, d) != 1:
                continue
            val = n ** 3 - D * n * d4
            if val < 0:
                continue
            s = math.isqrt(val)
            if s * s == val:
                pts.append((Fr(n, d2), Fr(s, d ** 3)))
    return pts


def search_cubic(D, bound=400):
    pts = []
    for a in range(-bound, bound + 1):
        for b in range(a, bound + 1):
            s = a ** 3 + b ** 3
            if s <= 0 or s % D:
                continue
            c3 = s // D
            c = round(c3 ** (1 / 3))
            for cc in (c - 1, c, c + 1):
                if cc > 0 and cc ** 3 == c3 and math.gcd(math.gcd(a, b), cc) == 1:
                    pts.append((Fr(a, cc), Fr(b, cc)))
    return pts


def cubic_to_W(D, uv):
    u, v = uv
    if u + v == 0:
        return None
    return (Fr(12 * D) / (u + v), Fr(36 * D) * (u - v) / (u + v))


# ---------------------------------------------------------------- one curve
def curve_data(fam, lam, apcache):
    D = lam * (lam - 1)
    if fam == "quartic":
        a = (0, 0, 0, -D, 0)
        A, B = -D, 0
        P = (Fr(lam), Fr(lam))
        tors_pts = [(Fr(0), Fr(0))]
    else:
        a = (0, 0, 0, 0, -432 * D * D)
        A, B = 0, -432 * D * D
        X = lam ** 3 + 3 * lam ** 2 - 6 * lam + 1
        Y = -lam ** 3 + 6 * lam ** 2 - 3 * lam - 1
        Z = 3 * (lam * lam - lam + 1)
        P = cubic_to_W(D, (Fr(X, Z), Fr(Y, Z)))
        tors_pts = []
        # 2-torsion iff -432 D^2 = -c^3 (D = 2 mod cubes); 3-torsion iff D is a cube (never for lambda >= 2)
        c = round((432 * D * D) ** (1 / 3))
        for cc in (c - 1, c, c + 1):
            if cc ** 3 == 432 * D * D:
                tors_pts = [(Fr(cc), Fr(0))]
    assert on_curve(a, P)
    bad = factor_set(6 * D)
    am, tr = minimal_with_transform(a, bad)
    Pm = map_point(P, tr)
    assert on_curve(am, Pm), (fam, lam)
    loc, N, cprod = {}, 1, 1
    for p in bad:
        k, f, c, _ = E.tate(am, p)
        loc[p] = (k, f, c)
        N *= p ** f
        cprod *= c
    T = 1 + len(tors_pts)
    # is the marked point torsion?
    is_tors = any(mul(a, k, P) is None for k in range(1, 13))
    nmax = E.nterms_needed(N)
    primes = E.primes_upto(nmax)
    AP = np.zeros(nmax + 1, dtype=np.int64)
    good = np.array([p for p in primes.tolist() if (6 * D) % p != 0], dtype=np.int64)
    if fam == "quartic":
        P1 = good[good % 4 == 1]
        AP[P1] = quartic_ap(D, P1)
    else:
        P1 = good[good % 3 == 1]
        ap, _, _, _ = CF.traces(D, P1)
        AP[P1] = ap
    badap = {}
    for p in bad:
        k, f, c, _ = E.tate(am, p)
        if f == 0:
            AP[p] = E.ap_brute(am, p)
        elif f == 1:
            badap[p] = E.ap_brute(am, p)
        else:
            badap[p] = 0
    # spot check against point counts on the minimal model
    for p in [q for q in primes.tolist()[:80] if (6 * D) % q != 0]:
        assert AP[p] == E.ap_brute(am, p), (fam, lam, p)
    An = E.an_list(lambda p: int(AP[p]), badap, nmax, primes=primes)
    th = E.theta_test(An, N)
    w = int(round(th[0]))
    n = np.arange(1, nmax + 1, dtype=np.float64)
    xa = 2 * math.pi * n / math.sqrt(N)
    c = An[1:] / n
    L0 = 2 * float((c * np.exp(-xa)).sum()) if w == 1 else 0.0
    L1 = 2 * float((c * exp1(xa)).sum()) if w == -1 else 0.0
    L2h = 2 * float((c * G2(xa)).sum()) if w == 1 else 0.0    # L''/2
    Om = period(am)
    rec = {"family": fam, "lambda": lam, "D": D, "model": list(a), "minimal_model": [int(v) for v in am],
           "N": N, "local": {str(p): list(v) for p, v in loc.items()}, "prod_c": cprod, "torsion": T,
           "point": [str(P[0]), str(P[1])], "point_minimal": [str(Pm[0]), str(Pm[1])], "point_torsion": is_tors,
           "theta": th, "w": w, "Omega": float(Om)}
    if is_tors:
        rec["h"] = 0.0
    else:
        rec["h"] = float(height_local(am, Pm))
    if w == 1 and abs(L0) > 1e-6:
        rec["rank_an"] = 0
        rec["Lr"] = L0
        rec["sha_an"] = L0 * T * T / (float(Om) * cprod)
    elif w == -1:
        rec["rank_an"] = 1 if abs(L1) > 1e-6 else ">=3"
        rec["Lr"] = L1
        if not is_tors:
            rec["sha_an_with_P"] = L1 * T * T / (float(Om) * cprod * rec["h"])
    else:
        rec["rank_an"] = 2 if abs(L2h) > 1e-6 else ">=4"
        rec["L0"] = L0
        rec["Lr"] = L2h
    # saturation of the marked point (short model; heights are model-free, divisibility is intrinsic)
    if not is_tors:
        sat = {}
        G, kidx = saturate_23(A, B, P, tors_pts)      # P = kidx G + t; G not divisible by 2 or 3 (mod torsion)
        rec["divided_by"] = kidx
        rec["generator_candidate"] = [str(G[0]), str(G[1])]
        sat[2] = sat[3] = True
        nq = {q: q + 1 - E.ap_brute((0, 0, 0, A % q, B % q), q)
              for q in E.primes_upto(6000).tolist() if (6 * D) % q != 0 and (4 * A ** 3 + 27 * B * B) % q != 0}
        for ell in (5, 7, 11, 13, 17, 19, 23):
            sat[ell] = sieve_odd(A, B, G, ell, nq) is not None
        rec["saturated_at"] = [l for l, v in sat.items() if v]
        rec["not_shown_saturated_at"] = [l for l, v in sat.items() if not v]
        if "sha_an_with_P" in rec:
            rec["sha_an_with_G"] = rec["sha_an_with_P"] * kidx * kidx
    if rec.get("rank_an") == 2:
        pts = search_quartic(D) if fam == "quartic" else [cubic_to_W(D, uv) for uv in search_cubic(D)]
        pts = [Q for Q in pts if Q is not None]
        hs = []
        seen = set()
        for Q in pts:
            if Q[0] in seen:
                continue
            seen.add(Q[0])
            Qm = map_point(Q, tr)
            if any(mul(a, k, Q) is None for k in range(1, 13)):
                continue
            hs.append((Q, Qm, float(height_local(am, Qm))))
            if len(hs) >= 40:
                break
        best = None
        Pmm = Pm
        hP = rec["h"]
        for Q, Qm, hQ in hs:
            S = add(am, Pmm, Qm)
            hS = float(height_local(am, S)) if S is not None else 0.0
            pair = (hS - hP - hQ) / 2
            det = hP * hQ - pair * pair
            if det > 1e-6 and (best is None or det < best[0]):
                best = (det, Q, hQ, pair)
        if best is not None:
            rec["second_point"] = [str(best[1][0]), str(best[1][1])]
            rec["Reg_P_Q"] = best[0]
            rec["sha_an_with_P_Q"] = L2h * T * T / (float(Om) * cprod * best[0])
        rec["points_found"] = len(hs)
    return rec


def main():
    l0, l1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    res = {"part1": part1()}
    print("part 1:", json.dumps(res["part1"], indent=1))
    res["validate_quartic"] = {str(k): v for k, v in validate_quartic().items()}
    res["S1"] = S1
    res["validate_cubic"] = validate_cubic()
    print("quartic sign validation:", res["validate_quartic"], "S1 =", S1, " cubic:", res["validate_cubic"])
    rows = []
    for lam in range(l0, l1 + 1):
        for fam in ("quartic", "cubic"):
            rec = curve_data(fam, lam, None)
            rows.append(rec)
            sha = rec.get("sha_an_with_G", rec.get("sha_an_with_P_Q", rec.get("sha_an")))
            print("%-7s l=%2d D=%5d N=%-12d w=%+d r=%s Lr=%.9f Om=%.9f c=%-3d T=%d h(P)=%.9f P=%sG Sha=%s sat=%s miss=%s %s" % (
                fam, lam, rec["D"], rec["N"], rec["w"], rec["rank_an"], rec["Lr"], rec["Omega"], rec["prod_c"],
                rec["torsion"], rec["h"], rec.get("divided_by", "-"), ("%.6f" % sha) if isinstance(sha, float) else sha,
                rec.get("saturated_at"), rec.get("not_shown_saturated_at"),
                ("second point %s, Reg %.6f" % (rec.get("second_point"), rec.get("Reg_P_Q", float("nan")))) if rec.get("rank_an") == 2 else ""),
                flush=True)
    res["rows"] = rows
    json.dump(res, open(out, "w", encoding="utf-8"), indent=1, default=str)
    print("written", out)


if __name__ == "__main__":
    main()
