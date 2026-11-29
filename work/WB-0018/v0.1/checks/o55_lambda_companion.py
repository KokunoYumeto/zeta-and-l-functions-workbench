"""Birch-Swinnerton-Dyer quotient of Y^2 = X^3 + 16D^2 (the Heisenberg cover) along the cubic lambda-family.
Statement: WB-0018.010, WB-0018.016.
Run: python -I -B o55_lambda_companion.py OUT.json
Expected output: o55_lambda_companion_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import json
import math
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_ec as E  # noqa: E402
import o55_lambda_rule as LR  # noqa: E402
import o55_lambda_rule_extra as LX  # noqa: E402
import o55_lambda_rule_extra2 as LX2  # noqa: E402


def main():
    out = sys.argv[1]
    rows = json.load(open(os.path.join(HERE, "o55_lambda_rule_2_40.json"), encoding="utf-8"))["rows"]
    res = []
    for r in rows:
        if r["family"] != "cubic" or r["rank_an"] not in (0, 1):
            continue
        lam, D = r["lambda"], r["D"]
        k = 16 * D * D
        a = (0, 0, 0, 0, k)
        bad = LR.factor_set(6 * D)
        am, tr = LR.minimal_with_transform(a, bad)
        N, cprod, loc = 1, 1, {}
        for p in bad:
            kk, f, c, _ = E.tate(am, p)
            N *= p ** f
            cprod *= c
            loc[p] = (kk, f, c)
        assert N == r["N"]
        # torsion of y^2 = x^3 + k, k = 16 D^2 a square, not a cube times -1 ... : (0, +-4D) of order 3; 2-torsion iff -k a cube
        tors = [(Fr(0), Fr(4 * D)), (Fr(0), Fr(-4 * D))]
        c = round(k ** (1 / 3))
        two = [cc for cc in (c - 1, c, c + 1) if cc ** 3 == k]
        if two:
            tors.append((Fr(-two[0]), Fr(0)))
        T = len(tors) + 1
        Om = float(LR.period(am))
        rec = {"lambda": lam, "D": D, "N": N, "local": {str(p): v for p, v in loc.items()}, "prod_c": cprod, "torsion": T,
               "Omega": Om, "rank_an": r["rank_an"]}
        if r["rank_an"] == 0:
            rec["sha_an"] = r["Lr"] * T * T / (Om * cprod)
        else:
            k2, m = LX2.sixth_reduce(k)
            cand = LX2.search_short(k2, nmax=60000, dmax=30)
            best = None
            for Q in cand:
                Qk = (Q[0] * m * m, Q[1] * m ** 3)
                if any(LR.mul(a, j, Qk) is None for j in range(1, 13)):
                    continue
                G, kidx = LR.saturate_23(0, k, Qk, tors)
                h = float(LR.height_local(am, LR.map_point(G, tr)))
                if best is None or h < best[0]:
                    best = (h, G)
            if best is None:
                rec["note"] = "no point found"
            else:
                h, G = best
                nq = {q: q + 1 - E.ap_brute((0, 0, 0, 0, k % q), q)
                      for q in E.primes_upto(6000).tolist() if (6 * D) % q != 0}
                sat = [ell for ell in (5, 7, 11, 13, 17, 19, 23) if LR.sieve_odd(0, k, G, ell, nq) is not None]
                rec.update({"generator": [str(G[0]), str(G[1])], "h": h, "sieve_saturated": sat,
                            "sha_an": r["Lr"] * T * T / (Om * cprod * h)})
        rec["sha_an_E"] = r.get("sha_an_with_G", r.get("sha_an"))
        res.append(rec)
        print("lambda=%2d D=%5d N=%-9d E': types %s T=%d Om=%.9f c=%d h=%s Sha(E')=%s Sha(E)=%s" % (
            lam, D, N, {p: v[0] for p, v in loc.items()}, T, Om, cprod, ("%.9f" % rec["h"]) if "h" in rec else "-",
            ("%.6f" % rec["sha_an"]) if "sha_an" in rec else rec.get("note"), ("%.6f" % rec["sha_an_E"])), flush=True)
    json.dump(res, open(out, "w", encoding="utf-8"), indent=1, default=str)
    print("written", out)


if __name__ == "__main__":
    main()
