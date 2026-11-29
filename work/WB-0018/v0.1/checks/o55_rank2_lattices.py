"""The 132 rank-two curves: points by 2-isogeny descent and search, canonical heights by local heights, L''(E,1)/2 by the G_2 series, real periods by the AGM, the Birch-Swinnerton-Dyer quotient.
Statement: WB-0018.004, WB-0018.005.
Run: python -I -B o55_rank2_lattices.py 1200
Expected output: o55_rank2_lattices_out.txt (and the .json it writes)
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import collections
import json
import math
import os
import sys
from fractions import Fraction as Fr

import mpmath
import numpy as np
import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bsd_family as B  # noqa: E402
import o55_ec as E  # noqa: E402
from o55_second_derivative import G2  # noqa: E402

sys.set_int_max_str_digits(0)
mpmath.mp.dps = 30
H = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
MAXC = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
here = os.path.dirname(os.path.abspath(__file__))


def add(a4, P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 + y2 == 0:
        return None
    lam = (3 * x1 * x1 + a4) / (2 * y1) if x1 == x2 else (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, -lam * x3 - (y1 - lam * x1))


def neg(P):
    return None if P is None else (P[0], -P[1])


def height(D, P, k=2):
    """PARI-normalized canonical height of P on y^2 = x^3 - Dx via local heights on kP."""
    a4 = -D
    Q = P
    for _ in range(k - 1):
        Q = add(a4, Q, P)
    if Q is None:
        return mpmath.mpf(0)
    x = Q[0]
    d = math.isqrt(x.denominator)
    assert d * d == x.denominator
    b2, b4, b6, b8 = 0, 2 * a4, 0, -a4 * a4
    roots = sorted(float(z.real) for z in np.roots([4.0, 0.0, 2.0 * b4, 0.0]) if abs(z.imag) < 1e-9)
    r = math.floor(roots[0]) - 1
    # shifted model x = x' + r: b-invariants of y^2 = (x'+r)^3 + a4 (x'+r)
    a_sh = E.change((0, 0, 0, a4, 0), r, 0, 0)
    B2, B4, B6, B8, _, _, _ = E.b_invariants(a_sh)
    xs = mpmath.mpf(x.numerator) / x.denominator - r
    tot = mpmath.log(xs)
    t = 1 / xs
    for n in range(45):
        z = 1 - B4 * t ** 2 - 2 * B6 * t ** 3 - B8 * t ** 4
        tot += mpmath.mpf(4) ** (-n) / 4 * mpmath.log(z)
        t = (4 * t + B2 * t ** 2 + 2 * B4 * t ** 3 + B6 * t ** 4) / z
    return (2 * mpmath.log(d) + tot) / k ** 2


def signed_divisors(n):
    n = abs(n)
    ds = [d for d in range(1, n + 1) if n % d == 0]
    return ds + [-d for d in ds]


def search(D):
    """Points of E_D from both descents; returns a list of points (Fractions) on E_D."""
    pts = []
    Ms = np.arange(1, H + 1, dtype=np.float64)
    M4 = Ms ** 4
    for curve, bb in (("E", -D), ("Ep", 4 * D)):
        for d in signed_divisors(bb):
            if any(d % (q * q) == 0 for q in range(2, int(abs(d) ** 0.5) + 1)):
                continue                      # squarefree d suffice (classes mod squares)
            c = bb // d
            for e in range(1, H + 1):
                v = d * M4 + c * float(e) ** 4
                ok = v >= 0
                s = np.rint(np.sqrt(np.where(ok, v, 0.0)))
                cand = np.nonzero(ok & (np.abs(s * s - v) <= 1e-6 * np.maximum(v, 1.0) + 2))[0]
                for i in cand.tolist():
                    M = i + 1
                    if math.gcd(M, e) != 1:
                        continue
                    vv = d * M ** 4 + c * e ** 4
                    if vv < 0:
                        continue
                    N = math.isqrt(vv)
                    if N * N != vv:
                        continue
                    X, Y = Fr(d * M * M, e * e), Fr(d * M * N, e ** 3)
                    if curve == "E":
                        P = (X, Y)
                    else:
                        if X == 0:
                            continue
                        P = (Y * Y / (4 * X * X), Y * (4 * D - X * X) / (8 * X * X))
                    assert P[1] ** 2 == P[0] ** 3 - D * P[0]
                    if P[1] != 0:
                        pts.append(P)
    uniq = {}
    for P in pts:
        uniq[(P[0], abs(P[1]))] = P
    return list(uniq.values())


def gram_pair(D, P, Q, hP, hQ):
    S = add(-D, P, Q)
    hS = height(D, S) if S is not None else mpmath.mpf(0)
    return (hS - hP - hQ) / 2


def is_double(D, R):
    X = sp.symbols("X")
    xr = sp.Rational(R[0].numerator, R[0].denominator)
    b4, b8 = -2 * D, -D * D
    quart = sp.Poly(X ** 4 - b4 * X ** 2 - b8 - xr * (4 * X ** 3 + 2 * b4 * X), X)
    for r in quart.ground_roots():
        v = r ** 3 - D * r
        if v >= 0 and sp.sqrt(v).is_rational:
            return True
    return False


def reduce_basis(G):
    a, b, c = G
    for _ in range(200):
        if abs(b) > a / 2:
            k = round(b / a)
            b, c = b - k * a, c - 2 * k * b + k * k * a
        if c < a:
            a, c = c, a
        else:
            break
    return a, b, c


rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(here, "lvalues_700_1400.tsv"), encoding="utf-8")][1:]
targets = [int(r[0]) for r in rows if int(r[1]) == 1 and abs(float(r[4])) < 1e-6][:MAXC]
out = []
for D in targets:
    pts = search(D)
    hs = [height(D, P) for P in pts]
    best = None
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            g = gram_pair(D, pts[i], pts[j], hs[i], hs[j])
            det = hs[i] * hs[j] - g * g
            if det > 1e-8 and (best is None or det < best[0]):
                best = (det, i, j, g)
    rec = {"D": D, "npoints": len(pts)}
    if best is None:
        rec["status"] = "fewer than two independent points found"
        out.append(rec)
        print(D, rec["status"], flush=True)
        continue
    det, i, j, g = best
    P, Q = pts[i], pts[j]
    T = (Fr(0), Fr(0))
    sat2 = True
    for (ca, cb) in ((1, 0), (0, 1), (1, 1)):
        for eT in (0, 1):
            R = None
            if ca:
                R = add(-D, R, P)
            if cb:
                R = add(-D, R, Q)
            if eT:
                R = add(-D, R, T)
            if R is not None and is_double(D, R):
                sat2 = False
    a_, b_, c_ = reduce_basis((float(hs[i]), float(g), float(hs[j])))
    tau = complex(b_ / a_, math.sqrt(max(a_ * c_ - b_ * b_, 0)) / a_)
    # L''(E,1)/2
    f = B.factor(abs(D))
    N = 1
    cprod = 1
    for p in sorted(set(f) | {2}):
        k, fp, cp, _ = E.tate((0, 0, 0, -D, 0), p)
        N *= p ** fp
        cprod *= cp
    nmax = E.nterms_needed(N, y=1.0, eps=1e-13)
    primes = E.primes_upto(nmax)
    P1 = primes[(primes % 4 == 1) & (np.abs(D) % primes != 0)]
    ls = sorted(set(f))
    fidx = [np.array([ls.index(l) for l in f], dtype=np.int64)]
    for _, ap, _ in B.traces(P1, 1, ls, [(D, f, 0, 0)], fidx):
        pass
    apv = dict(zip(P1.tolist(), ap.tolist()))
    bad = {p: 0 for p in set(f) | {2}}
    A = E.an_list(lambda p: apv.get(p, 0), bad, nmax, primes)
    n = np.arange(1, len(A), dtype=np.float64)
    x = 2 * math.pi * n / math.sqrt(N)
    L2half = 2.0 * float((A[1:] / n * G2(x)).sum())
    rr = sorted(float(z.real) for z in np.roots([4.0, 0.0, -4.0 * D, 0.0]) if abs(z.imag) < 1e-9)
    if len(rr) == 3:
        Om = 2 * mpmath.pi / mpmath.agm(mpmath.sqrt(rr[2] - rr[0]), mpmath.sqrt(rr[2] - rr[1]))
    else:
        e1 = mpmath.mpf(rr[-1])
        beta = mpmath.sqrt(3 * e1 ** 2 + mpmath.mpf(-2 * D) / 2)
        Om = 2 * mpmath.pi / mpmath.agm(2 * mpmath.sqrt(beta), mpmath.sqrt(2 * beta + 3 * e1))
    sha = L2half * 4 / (float(Om) * cprod * float(det))
    rec.update({"P": [str(P[0]), str(P[1])], "Q": [str(Q[0]), str(Q[1])], "hP": float(hs[i]), "hQ": float(hs[j]),
                "pair": float(g), "reg": float(det), "tau": [tau.real, tau.imag], "sat2": sat2, "N": N, "prod_c": cprod,
                "Omega": float(Om), "L2half": L2half, "sha_an": sha})
    out.append(rec)
    print("%6d pts %3d reg %.6f tau %+.4f%+.4fi sat2 %s  L''/2 %.6f Sha_an %.4f" % (D, len(pts), float(det), tau.real, tau.imag,
                                                                                  sat2, L2half, sha), flush=True)
json.dump(out, open(os.path.join(here, "o55_rank2_lattices.json"), "w"), indent=0)
ok = [r for r in out if "tau" in r]
print("\ncurves %d; two independent points found for %d" % (len(out), len(ok)))
if ok:
    taus = [complex(*r["tau"]) for r in ok]
    rho = complex(0.5, math.sqrt(3) / 2)
    near_hex = sum(1 for t in taus if min(abs(t - rho), abs(t - (rho - 1))) < 0.15)
    near_sq = sum(1 for t in taus if abs(t - 1j) < 0.15)
    print("near the hexagonal point (|tau - rho| < 0.15): %d; near i: %d; Im tau quartiles %s" % (
        near_hex, near_sq, np.percentile([t.imag for t in taus], [0, 25, 50, 75, 100]).round(3).tolist()))
    print("Sha_an values (rounded):", dict(collections.Counter(round(r["sha_an"], 3) for r in ok)))
