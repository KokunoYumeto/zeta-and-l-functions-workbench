"""Second pass over lambda = 41..150: reruns the quartic curves where a sum of two candidate points was torsion, saturates at 3 the cubic rank-three bases of index 3, and widens the search at lambda = 59.
Statement: WB-0018.016.
Run: python -I -B o55_lambda_big_fix.py
Expected output: o55_lambda_big_fix_out.txt and o55_lambda_big_41_150_fixed.json
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import itertools
import json
import os
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_lambda_big as B  # noqa: E402
import o55_lambda_rule as LR  # noqa: E402
import o55_lambda_rule_extra as LX  # noqa: E402
import o55_lambda_rule_extra2 as LX2  # noqa: E402


def saturate_basis_3(a, D, basis):
    """Replace the basis by one in which no nonzero combination (coefficients 0..2) is divisible by 3."""
    A, Bc = 0, -432 * D * D
    changed = True
    while changed:
        changed = False
        r = len(basis)
        for coeffs in itertools.product(range(3), repeat=r):
            if not any(coeffs):
                continue
            R = None
            for c, P in zip(coeffs, basis):
                if c:
                    R = LR.add(a, R, LR.mul(a, c, P))
            if R is None:
                continue
            S = LR.divide_point(A, Bc, R, 3)
            if S is not None:
                # replace a basis element with nonzero coefficient by S (index drops by 3)
                j = max(i for i, c in enumerate(coeffs) if c)
                basis = basis[:j] + [S] + basis[j + 1:]
                changed = True
                break
    return basis


def main():
    rows = json.load(open(os.path.join(HERE, "o55_lambda_big_41_150.json"), encoding="utf-8"))
    LR.validate_quartic()
    out = []
    for r in rows:
        fam, lam = r["family"], r["lambda"]
        if "error" in r:
            r = B.one(fam, lam)
            r["note"] = "rerun 03:43 after the torsion fix"
            print("rerun %-7s %3d: r=%s Sha=%s" % (fam, lam, r.get("rank_an"), r.get("sha_an")), flush=True)
        elif fam == "cubic" and r.get("rank_an") == 3 and isinstance(r.get("sha_an"), float) and abs(r["sha_an"] - 1 / 9) < 1e-3:
            D, a, P, T, bad, am, tr = LX.curve_setup(fam, lam)
            basis = [(Fr(x), Fr(y)) for x, y in r["basis"]]
            nb = saturate_basis_3(a, D, basis)
            pm = [LR.map_point(Q, tr) for Q in nb]
            G = LX.gram(am, pm)
            reg = float(np.linalg.det(G))
            r["basis"] = [[str(x), str(y)] for x, y in nb]
            r["Reg"] = reg
            r["sha_an"] = r["Lr"] * T * T / (r["Omega"] * r["prod_c"] * reg)
            r["note"] = "basis 3-saturated 03:43"
            print("3-saturated cubic %3d: Reg %.6f Sha %.6f" % (lam, reg, r["sha_an"]), flush=True)
        elif fam == "cubic" and r.get("rank_an") == 2 and r.get("sha_an") is None:
            D, a, P, T, bad, am, tr = LX.curve_setup(fam, lam)
            k2 = 16 * D * D
            kr, m = LX2.sixth_reduce(k2)
            pts = []
            for Q in LX2.search_short(kr, nmax=400000, dmax=60):
                R = LX2.phi((Q[0] * m * m, Q[1] * m ** 3), k2)
                if R is not None:
                    pts.append(R)
            pts += [LR.cubic_to_W(D, uv) for uv in LX.search_cubic_np(D, A=30000, C=3000)]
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
            G = LX.gram(am, pm)
            best = LX.best_basis(G, 2) if len(pm) >= 2 else None
            r["points_found"] = len(plist)
            if best is not None:
                nb = saturate_basis_3(a, D, [plist[i] for i in best[1]])
                G2 = LX.gram(am, [LR.map_point(Q, tr) for Q in nb])
                reg = float(np.linalg.det(G2))
                r["basis"] = [[str(x), str(y)] for x, y in nb]
                r["Reg"] = reg
                r["sha_an"] = r["Lr"] * T * T / (r["Omega"] * r["prod_c"] * reg)
            r["note"] = "wider search 03:43"
            print("wider search cubic %3d: points %d Sha %s" % (lam, len(plist), r.get("sha_an")), flush=True)
        out.append(r)
    json.dump(out, open(os.path.join(HERE, "o55_lambda_big_41_150_fixed.json"), "w", encoding="utf-8"), indent=1, default=str)
    print("written o55_lambda_big_41_150_fixed.json")


if __name__ == "__main__":
    main()
