"""Rank-two and rank-three members of the lambda-families: wider point searches, L'''(E,1)/6 by the G_3 series, regulators.
Statement: WB-0018.016.
Run: python -I -B o55_lambda_rule_extra.py OUT.json
Expected output: o55_lambda_rule_extra_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import itertools
import json
import math
import os
import sys
from fractions import Fraction as Fr

import mpmath
import numpy as np
from scipy.special import roots_laguerre

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_ec as E  # noqa: E402
import o55_lambda_rule as LR  # noqa: E402  (main guarded)

EULER = 0.57721566490153286061
Z2, Z3 = math.pi ** 2 / 6, 1.2020569031595942854
SL, WL = roots_laguerre(120)


def G3(x):
    x = np.asarray(x, dtype=np.float64)
    out = np.empty_like(x)
    small = x <= 2.0
    xs = x[small]
    t = -np.log(xs) - EULER
    s = t ** 3 / 6 + Z2 * t / 2 - Z3 / 3
    term = np.ones_like(xs)
    for k in range(1, 70):
        term = term * (-xs) / k
        s = s - term / k ** 3
    out[small] = s
    xl = x[~small]
    if len(xl):
        u = 1 + SL[None, :] / xl[:, None]
        f = np.log(u) ** 2 / u
        out[~small] = np.exp(-xl) / (2 * xl) * (f * WL[None, :]).sum(axis=1)
    return out


for xv in (0.003, 0.5, 1.9, 2.1, 7.0, 25.0):
    ref = float(mpmath.quad(lambda y: mpmath.e ** (-xv * y) * mpmath.log(y) ** 2 / (2 * y), [1, 2, 10, mpmath.inf]))
    got = float(G3(np.array([xv]))[0])
    assert abs(got - ref) <= 1e-10 * max(1.0, abs(ref)) + 1e-14, (xv, got, ref)


def search_cubic_np(D, A=30000, C=3000):
    pts = set()
    a = np.arange(-A, A + 1, dtype=np.int64)
    a3 = a ** 3
    for c in range(1, C + 1):
        s = D * c ** 3 - a3
        b = np.rint(np.cbrt(s.astype(np.float64))).astype(np.int64)
        ok = np.nonzero(b ** 3 == s)[0]
        for i in ok.tolist():
            aa, bb = int(a[i]), int(b[i])
            if math.gcd(math.gcd(aa, bb), c) == 1 and aa <= bb:
                pts.add((Fr(aa, c), Fr(bb, c)))
    return sorted(pts)


def sqfree_divisors(n):
    ps = LR.factor_set(n)
    out = []
    for k in range(len(ps) + 1):
        for comb in itertools.combinations(ps, k):
            d = 1
            for q in comb:
                d *= q
            out += [d, -d]
    return out


def is_square_vec(V):
    Vf = V.astype(np.float64)
    r = np.rint(np.sqrt(np.maximum(Vf, 0)))
    cand = np.nonzero((V >= 0) & (np.abs(np.sqrt(np.maximum(Vf, 0)) - r) < 1e-3))[0]
    return [int(i) for i in cand if math.isqrt(int(V[i])) ** 2 == int(V[i])]


def search_quartic_descent(D, M=1200):
    """Points on E: y^2 = x^3 - D x (x = d m^2/e^2, d m^4 - (D/d) e^4 = n^2) and on E': y^2 = x^3 + 4 D x mapped back."""
    pts = set()
    e = np.arange(1, M + 1, dtype=np.int64)
    e4 = e ** 4
    for (bcoef, target) in ((-D, "E"), (4 * D, "Ep")):
        for d in sqfree_divisors(bcoef):
            if bcoef % d:
                continue
            q = bcoef // d
            for m in range(1, M + 1):
                V = d * m ** 4 + q * e4
                for i in is_square_vec(V):
                    ee = int(e[i])
                    if math.gcd(m, ee) != 1:
                        continue
                    n = math.isqrt(int(V[i]))
                    x = Fr(d * m * m, ee * ee)
                    y = x * Fr(n, ee * ee) / Fr(1)   # y^2 = x^3 + b x = x (x^2 + b) ; x^2 + b = d n^2... check below
                    # exact y from the curve equation
                    val = x ** 3 + bcoef * x
                    num, den = val.numerator, val.denominator
                    rn, rd = math.isqrt(num) if num >= 0 else -1, math.isqrt(den)
                    if num < 0 or rn * rn != num or rd * rd != den:
                        continue
                    y = Fr(rn, rd)
                    if target == "E":
                        pts.add((x, y))
                    else:
                        # E': y^2 = x^3 + 4D x -> E'': y^2 = x^3 - 16 D x, (x, y) -> (y^2/x^2, y (4D - x^2)/x^2) -> E_D: /4, /8
                        if x == 0:
                            continue
                        X2, Y2 = y * y / (x * x), y * (4 * D - x * x) / (x * x)
                        pts.add((X2 / 4, Y2 / 8))
    return sorted(pts)


def gram(am, pts_m):
    hs = [float(LR.height_local(am, Q)) for Q in pts_m]
    n = len(pts_m)
    G = np.zeros((n, n))
    for i in range(n):
        G[i, i] = hs[i]
        for j in range(i + 1, n):
            S = LR.add(am, pts_m[i], pts_m[j])
            hS = float(LR.height_local(am, S)) if S is not None else 0.0
            G[i, j] = G[j, i] = (hS - hs[i] - hs[j]) / 2
    return G


def best_basis(G, r, must=None):
    n = G.shape[0]
    best = None
    for comb in itertools.combinations(range(n), r):
        if must is not None and must not in comb:
            continue
        det = float(np.linalg.det(G[np.ix_(comb, comb)]))
        if det > 1e-6 and (best is None or det < best[0]):
            best = (det, comb)
    return best


def curve_setup(fam, lam):
    D = lam * (lam - 1)
    if fam == "quartic":
        a = (0, 0, 0, -D, 0)
        P = (Fr(lam), Fr(lam))
        T = 2
    else:
        a = (0, 0, 0, 0, -432 * D * D)
        X = lam ** 3 + 3 * lam ** 2 - 6 * lam + 1
        Y = -lam ** 3 + 6 * lam ** 2 - 3 * lam - 1
        Z = 3 * (lam * lam - lam + 1)
        P = LR.cubic_to_W(D, (Fr(X, Z), Fr(Y, Z)))
        T = 1
    bad = LR.factor_set(6 * D)
    am, tr = LR.minimal_with_transform(a, bad)
    return D, a, P, T, bad, am, tr


def lseries(fam, D, am, bad):
    N, cprod = 1, 1
    for p in bad:
        k, f, c, _ = E.tate(am, p)
        N *= p ** f
        cprod *= c
    nmax = E.nterms_needed(N)
    primes = E.primes_upto(nmax)
    AP = np.zeros(nmax + 1, dtype=np.int64)
    good = np.array([p for p in primes.tolist() if (6 * D) % p != 0], dtype=np.int64)
    if fam == "quartic":
        P1 = good[good % 4 == 1]
        AP[P1] = LR.quartic_ap(D, P1)
    else:
        P1 = good[good % 3 == 1]
        ap, _, _, _ = LR.CF.traces(D, P1)
        AP[P1] = ap
    badap = {}
    for p in bad:
        k, f, c, _ = E.tate(am, p)
        if f == 0:
            AP[p] = E.ap_brute(am, p)
        else:
            badap[p] = 0 if f >= 2 else E.ap_brute(am, p)
    An = E.an_list(lambda p: int(AP[p]), badap, nmax, primes=primes)
    n = np.arange(1, nmax + 1, dtype=np.float64)
    x = 2 * math.pi * n / math.sqrt(N)
    c = An[1:] / n
    from scipy.special import exp1
    return {"N": N, "prod_c": cprod, "theta": E.theta_test(An, N),
            "L1": 2 * float((c * exp1(x)).sum()), "L2h": 2 * float((c * LR.G2(x)).sum()),
            "L3s": 2 * float((c * G3(x)).sum())}


def main():
    out = sys.argv[1]
    LR.validate_quartic()
    res = {}
    jobs = [("cubic", l, 2) for l in (11, 12, 15, 21, 22, 23, 31, 35)] + \
           [("quartic", 30, 3), ("quartic", 34, 3), ("cubic", 34, 3), ("cubic", 39, 3)]
    for fam, lam, r in jobs:
        D, a, P, T, bad, am, tr = curve_setup(fam, lam)
        ls = lseries(fam, D, am, bad)
        Om = float(LR.period(am))
        if fam == "quartic":
            pts = search_quartic_descent(D)
        else:
            pts = [LR.cubic_to_W(D, uv) for uv in search_cubic_np(D)]
            pts = [Q for Q in pts if Q is not None]
        # distinct x up to sign, non-torsion, P first
        seen, plist = set(), []
        for Q in [P] + pts:
            if Q[0] in seen or any(LR.mul(a, k, Q) is None for k in range(1, 13)):
                continue
            seen.add(Q[0])
            plist.append(Q)
            if len(plist) >= 14:
                break
        pm = [LR.map_point(Q, tr) for Q in plist]
        G = gram(am, pm)
        best = best_basis(G, r) if len(plist) >= r else None
        bestP = best_basis(G, r, must=0) if len(plist) >= r else None
        Lr = ls["L2h"] if r == 2 else ls["L3s"]
        rec = {"family": fam, "lambda": lam, "D": D, "rank_assumed": r, "N": ls["N"], "theta": ls["theta"],
               "L1": ls["L1"], "L2h": ls["L2h"], "L3s": ls["L3s"], "Omega": Om, "prod_c": ls["prod_c"], "torsion": T,
               "points_found": len(plist), "points": [[str(Q[0]), str(Q[1])] for Q in plist]}
        if best is not None:
            rec["Reg"] = best[0]
            rec["basis"] = [[str(plist[i][0]), str(plist[i][1])] for i in best[1]]
            rec["sha_an"] = Lr * T * T / (Om * ls["prod_c"] * best[0])
        if bestP is not None:
            rec["Reg_with_P"] = bestP[0]
            rec["sha_an_with_P"] = Lr * T * T / (Om * ls["prod_c"] * bestP[0])
        res["%s_%d" % (fam, lam)] = rec
        print("%-7s l=%2d D=%5d N=%-10d theta=%s L'=%.3e L''/2=%.9f L'''/6=%.9f Om=%.9f c=%d pts=%d Reg=%s Sha=%s Sha(P in basis)=%s" % (
            fam, lam, D, ls["N"], ["%.9f" % v for v in ls["theta"]], ls["L1"], ls["L2h"], ls["L3s"], Om, ls["prod_c"],
            len(plist), ("%.9f" % rec["Reg"]) if "Reg" in rec else None,
            ("%.6f" % rec["sha_an"]) if "sha_an" in rec else None,
            ("%.6f" % rec["sha_an_with_P"]) if "sha_an_with_P" in rec else None), flush=True)
    json.dump(res, open(out, "w", encoding="utf-8"), indent=1, default=str)
    print("written", out)


if __name__ == "__main__":
    main()
