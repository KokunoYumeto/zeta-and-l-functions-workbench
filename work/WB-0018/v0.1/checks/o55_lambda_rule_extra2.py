"""Bases of cubic rank-two and rank-three members from points of the 3-isogenous curve Y^2 = X^3 + 16D^2.
Statement: WB-0018.016.
Run: python -I -B o55_lambda_rule_extra2.py OUT.json
Expected output: o55_lambda_rule_extra2_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import json
import math
import os
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_lambda_rule as LR  # noqa: E402
import o55_lambda_rule_extra as LX  # noqa: E402


def sixth_reduce(k):
    m = 1
    for p in LR.factor_set(k):
        while (k // m ** 6) % p ** 6 == 0:
            m *= p
    return k // m ** 6, m


def search_short(k, nmax=200000, dmax=40):
    """Points (n/d^2, s/d^3) on y^2 = x^3 + k."""
    pts = []
    for d in range(1, dmax + 1):
        n = np.arange(-nmax, nmax + 1, dtype=np.int64)
        V = n ** 3 + k * d ** 6
        for i in LX.is_square_vec(V):
            nn = int(n[i])
            if math.gcd(nn, d) != 1:
                continue
            s = math.isqrt(int(V[i]))
            pts.append((Fr(nn, d * d), Fr(s, d ** 3)))
    return pts


def phi(Q, k):
    x, y = Q
    if x == 0:
        return None
    return ((x ** 3 + 4 * k) / (x * x), y * (x ** 3 - 8 * k) / x ** 3)


def main():
    out = sys.argv[1]
    res = {}
    for lam, r in ((12, 2), (23, 2), (31, 2), (34, 3)):
        D, a, P, T, bad, am, tr = LX.curve_setup("cubic", lam)
        k = 16 * D * D
        k2, m = sixth_reduce(k)
        cand = search_short(k2)
        imgs = []
        for Q in cand:
            Qk = (Q[0] * m * m, Q[1] * m ** 3)
            R = phi(Qk, k)
            if R is not None:
                assert LR.on_curve(a, R)
                imgs.append(R)
        seen, plist = set(), []
        for Q in [P] + imgs:
            if Q[0] in seen or any(LR.mul(a, kk, Q) is None for kk in range(1, 13)):
                continue
            seen.add(Q[0])
            plist.append(Q)
            if len(plist) >= 12:
                break
        # try to divide each point by 3 (it may lie in 3 E(Q) + ...): replace by the third if found
        div = []
        for Q in plist:
            G, kk = LR.saturate_23(0, -432 * D * D, Q, [])
            div.append((G, kk))
        plist2 = [G for G, kk in div]
        pm = [LR.map_point(Q, tr) for Q in plist2]
        G = LX.gram(am, pm)
        best = LX.best_basis(G, r) if len(pm) >= r else None
        ls = LX.lseries("cubic", D, am, bad)
        Om = float(LR.period(am))
        Lr = ls["L2h"] if r == 2 else ls["L3s"]
        rec = {"lambda": lam, "D": D, "k_companion_reduced": k2, "candidates": len(cand), "images": len(imgs),
               "points": [[str(Q[0]), str(Q[1])] for Q in plist2], "divided": [kk for _, kk in div],
               "N": ls["N"], "theta": ls["theta"], "Lr": Lr, "Omega": Om, "prod_c": ls["prod_c"]}
        if best is not None:
            rec["Reg"] = best[0]
            rec["basis_idx"] = list(best[1])
            rec["sha_an"] = Lr * T * T / (Om * ls["prod_c"] * best[0])
        res[str(lam)] = rec
        print("cubic l=%2d D=%5d companion y^2 = x^3 + %d: %d candidates, %d images; points %d (divided by %s); Lr=%.9f Reg=%s Sha=%s" % (
            lam, D, k2, len(cand), len(imgs), len(plist2), rec["divided"], Lr,
            ("%.9f" % rec["Reg"]) if "Reg" in rec else None, ("%.6f" % rec["sha_an"]) if "sha_an" in rec else None),
            flush=True)
    json.dump(res, open(out, "w", encoding="utf-8"), indent=1, default=str)
    print("written", out)


if __name__ == "__main__":
    main()
