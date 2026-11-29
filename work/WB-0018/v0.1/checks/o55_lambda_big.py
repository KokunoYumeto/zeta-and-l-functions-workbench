"""The two lambda-families for lambda = L0..L1 (as o55_lambda_rule.py, with the wider searches).
Statement: WB-0018.016.
Run: python -I -B o55_lambda_big.py 41 150 OUT.json
Expected output: o55_lambda_big_41_105_out.txt, o55_lambda_big_106_131_out.txt, o55_lambda_big_132_150_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import json
import math
import os
import sys
import time
from fractions import Fraction as Fr

import numpy as np
from scipy.special import exp1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_ec as E  # noqa: E402
import o55_lambda_rule as LR  # noqa: E402
import o55_lambda_rule_extra as LX  # noqa: E402
import o55_lambda_rule_extra2 as LX2  # noqa: E402


def lvalues(fam, D, am, bad):
    N, cprod, loc = 1, 1, {}
    for p in bad:
        k, f, c, _ = E.tate(am, p)
        N *= p ** f
        cprod *= c
        loc[str(p)] = [k, f, c]
    nmax = E.nterms_needed(N)
    primes = E.primes_upto(nmax)
    AP = np.zeros(nmax + 1, dtype=np.int64)
    good = primes[(6 * D) % primes != 0]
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
    for p in [q for q in primes.tolist()[:60] if (6 * D) % q != 0]:
        assert AP[p] == E.ap_brute(am, p), (fam, D, p)
    An = E.an_list(lambda p: int(AP[p]), badap, nmax, primes=primes)
    th = E.theta_test(An, N)
    n = np.arange(1, nmax + 1, dtype=np.float64)
    x = 2 * math.pi * n / math.sqrt(N)
    c = An[1:] / n
    w = int(round(th[0]))
    if w == 1:
        L0 = 2 * float((c * np.exp(-x)).sum())
        L2 = 2 * float((c * LR.G2(x)).sum())
        L1 = L3 = None
    else:
        L1 = 2 * float((c * exp1(x)).sum())
        L3 = 2 * float((c * LX.G3(x)).sum())
        L0 = L2 = None
    return {"N": N, "prod_c": cprod, "local": loc, "theta": th, "w": w, "L0": L0, "L1": L1, "L2h": L2, "L3s": L3}


def generator(A, B, P, tors, D):
    G, k = LR.saturate_23(A, B, P, tors)
    nq = {q: q + 1 - E.ap_brute((0, 0, 0, A % q, B % q), q)
          for q in E.primes_upto(6000).tolist() if (6 * D) % q != 0 and (4 * A ** 3 + 27 * B * B) % q != 0}
    sat = [l for l in (5, 7, 11, 13, 17, 19, 23) if LR.sieve_odd(A, B, G, l, nq) is not None]
    return G, k, sat


def one(fam, lam):
    t0 = time.time()
    D, a, P, T, bad, am, tr = LX.curve_setup(fam, lam)
    A, B = (a[3], a[4])
    tors = [(Fr(0), Fr(0))] if fam == "quartic" else []
    if fam == "cubic":
        c = round((432 * D * D) ** (1 / 3))
        for cc in (c - 1, c, c + 1):
            if cc ** 3 == 432 * D * D:
                tors = [(Fr(cc), Fr(0))]
        T = 1 + len(tors)
    lv = lvalues(fam, D, am, bad)
    Om = float(LR.period(am))
    rec = {"family": fam, "lambda": lam, "D": D, "minimal_model": [int(v) for v in am], "Omega": Om, "torsion": T}
    rec.update(lv)
    w = lv["w"]
    if w == 1 and abs(lv["L0"]) > 1e-6:
        r, Lr = 0, lv["L0"]
    elif w == -1 and abs(lv["L1"]) > 1e-6:
        r, Lr = 1, lv["L1"]
    elif w == 1:
        r, Lr = (2, lv["L2h"]) if abs(lv["L2h"]) > 1e-6 else (">=4", None)
    else:
        r, Lr = (3, lv["L3s"]) if abs(lv["L3s"]) > 1e-6 else (">=5", None)
    rec["rank_an"], rec["Lr"] = r, Lr
    is_tors = any(LR.mul(a, k, P) is None for k in range(1, 13))
    rec["point_torsion"] = is_tors
    if r == 0:
        rec["sha_an"] = Lr * T * T / (Om * lv["prod_c"])
    elif r == 1:
        G, k, sat = generator(A, B, P, tors, D)
        Gm = LR.map_point(G, tr)
        h = float(LR.height_local(am, Gm))
        rec.update({"divided_by": k, "generator": [str(G[0]), str(G[1])], "h_G": h, "sieve_saturated": sat,
                    "sha_an": Lr * T * T / (Om * lv["prod_c"] * h)})
    elif r in (2, 3):
        if fam == "quartic":
            pts = LX.search_quartic_descent(D, M=900)
        else:
            k2 = 16 * D * D
            kr, m = LX2.sixth_reduce(k2)
            pts = []
            for Q in LX2.search_short(kr, nmax=120000, dmax=30):
                R = LX2.phi((Q[0] * m * m, Q[1] * m ** 3), k2)
                if R is not None:
                    pts.append(R)
            pts += [LR.cubic_to_W(D, uv) for uv in LX.search_cubic_np(D, A=8000, C=800)]
            pts = [Q for Q in pts if Q is not None]
        seen, plist = set(), []
        for Q in [P] + pts:
            if Q[0] in seen or any(LR.mul(a, kk, Q) is None for kk in range(1, 13)):
                continue
            seen.add(Q[0])
            plist.append(Q)
            if len(plist) >= 12:
                break
        pm = [LR.map_point(Q, tr) for Q in plist]
        Gm = LX.gram(am, pm)
        best = LX.best_basis(Gm, r) if len(pm) >= r else None
        rec["points_found"] = len(plist)
        if best is not None:
            rec["Reg"] = best[0]
            rec["basis"] = [[str(plist[i][0]), str(plist[i][1])] for i in best[1]]
            rec["sha_an"] = Lr * T * T / (Om * lv["prod_c"] * best[0])
    # the companion of the cubic member (Ybar_lambda), rank <= 1: where the 3-part sits
    if fam == "cubic" and r in (0, 1):
        k2 = 16 * D * D
        ac = (0, 0, 0, 0, k2)
        amc, trc = LR.minimal_with_transform(ac, bad)
        cprod_c = 1
        for p in bad:
            cprod_c *= E.tate(amc, p)[2]
        Tc = [(Fr(0), Fr(4 * D)), (Fr(0), Fr(-4 * D))]
        cc = round(k2 ** (1 / 3))
        if any(z ** 3 == k2 for z in (cc - 1, cc, cc + 1)):
            Tc.append((Fr(-[z for z in (cc - 1, cc, cc + 1) if z ** 3 == k2][0]), Fr(0)))
        Tn = len(Tc) + 1
        if D == 2:
            Tn = 6
        Omc = float(LR.period(amc))
        rc = {"Omega": Omc, "prod_c": cprod_c, "torsion": Tn}
        if r == 0:
            rc["sha_an"] = Lr * Tn * Tn / (Omc * cprod_c)
        else:
            kr, m = LX2.sixth_reduce(k2)
            best = None
            for Q in LX2.search_short(kr, nmax=60000, dmax=30):
                Qk = (Q[0] * m * m, Q[1] * m ** 3)
                if any(LR.mul(ac, j, Qk) is None for j in range(1, 13)):
                    continue
                G, kidx = LR.saturate_23(0, k2, Qk, Tc)
                h = float(LR.height_local(amc, LR.map_point(G, trc)))
                if best is None or h < best[0]:
                    best = (h, G)
            if best is not None:
                rc.update({"generator": [str(best[1][0]), str(best[1][1])], "h": best[0],
                           "sha_an": Lr * Tn * Tn / (Omc * cprod_c * best[0])})
        rec["companion"] = rc
    rec["seconds"] = round(time.time() - t0, 1)
    return rec


def main():
    l0, l1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    LR.validate_quartic()
    rows = []
    for lam in range(l0, l1 + 1):
        for fam in ("quartic", "cubic"):
            try:
                rec = one(fam, lam)
            except Exception as exc:  # record and go on
                rec = {"family": fam, "lambda": lam, "error": repr(exc)}
            rows.append(rec)
            sha = rec.get("sha_an")
            comp = rec.get("companion", {}).get("sha_an")
            print("%-7s l=%3d D=%6d N=%-14s w=%s r=%s Lr=%s Sha=%s %s %s %ss" % (
                fam, lam, lam * (lam - 1), rec.get("N"), rec.get("w"), rec.get("rank_an"),
                ("%.6f" % rec["Lr"]) if isinstance(rec.get("Lr"), float) else rec.get("Lr"),
                ("%.4f" % sha) if isinstance(sha, float) else sha,
                ("P=%sG" % rec.get("divided_by")) if "divided_by" in rec else "",
                ("Sha(Ybar)=%.4f" % comp) if isinstance(comp, float) else "", rec.get("seconds", rec.get("error"))), flush=True)
            json.dump(rows, open(out, "w", encoding="utf-8"), indent=1, default=str)
    print("written", out)


if __name__ == "__main__":
    main()
