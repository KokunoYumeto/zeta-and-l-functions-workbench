"""The rank-two quartic member lambda = 137, and searches for rational points on every twin (none must exist).
Statement: WB-0018.015.
Run: python -I -B o55_twins_extra.py (after o55_twins.py, which writes o55_twins.json)
Expected output: o55_twins_extra_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import itertools
import json
import math
import os
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")
import o55_lambda_rule as LR  # noqa: E402
import o55_twins as TW  # noqa: E402
import o55_b12_selmer as S2  # noqa: E402


def quartic_rank2(lam, basis):
    D = lam * (lam - 1)
    u = 1
    for p in LR.factor_set(D):
        while (D // u ** 4) % p ** 4 == 0:
            u *= p
    D //= u ** 4
    pts = [(Fr(x) / u ** 2, Fr(y) / u ** 3) for x, y in basis]
    b, bp = -D, 4 * D
    ps = LR.factor_set(2 * D)
    key = lambda d: TW.alpha_sq(d, ps)
    Sel, Selp = S2.selmer(b), S2.selmer(bp)
    gens = [key(b)] + [key(P[0]) if P[0] != 0 else key(b) for P in pts]
    img = set()
    for cs in itertools.product(range(2), repeat=len(gens)):
        img.add(tuple(sum(c * g[i] for c, g in zip(cs, gens)) % 2 for i in range(len(ps) + 1)))
    print("quartic lambda=%d (D reduced %d): |Sel phi|=%d |Sel phi'|=%d |alpha(E(Q)) from the basis|=%d => |alpha'(E'(Q))| = 16/%d = %d" % (
        lam, D, len(Sel), len(Selp), len(img), len(img), 16 // len(img)))
    return D, Sel, Selp, img


def search_cubic(a, b, c, B=1500):
    W = np.arange(-B, B + 1, dtype=np.int64)
    hits = []
    for V in range(-B, B + 1):
        s = -(b * V ** 3 + c * W ** 3)
        if a == 0:
            continue
        ok = (s % a == 0)
        q = np.where(ok, s // a, 0)
        U = np.rint(np.cbrt(q.astype(np.float64))).astype(np.int64)
        good = np.nonzero(ok & (U ** 3 == q))[0]
        for i in good.tolist():
            if not (V == 0 and W[i] == 0):
                hits.append((int(U[i]), V, int(W[i])))
    return hits


def search_quartic(d, c, B=2000):
    e = np.arange(1, B + 1, dtype=np.int64)
    hits = []
    for M in range(0, B + 1):
        V = d * M ** 4 + c * e ** 4
        for i in TW.__dict__.get("is_square_idx", lambda V: [])(V):
            pass
        Vf = V.astype(np.float64)
        r = np.rint(np.sqrt(np.maximum(Vf, 0)))
        cand = np.nonzero((V >= 0) & (np.abs(np.sqrt(np.maximum(Vf, 0)) - r) < 1e-3))[0]
        for i in cand.tolist():
            if math.isqrt(int(V[i])) ** 2 == int(V[i]) and math.gcd(M, int(e[i])) == 1:
                hits.append((M, int(e[i])))
    return hits


def main():
    rows = json.load(open(os.path.join(HERE, "o55_lambda_big_41_150_fixed.json"), encoding="utf-8"))
    r137 = [r for r in rows if r["family"] == "quartic" and r["lambda"] == 137][0]
    quartic_rank2(137, r137["basis"])
    tw = json.load(open(os.path.join(HERE, "o55_twins.json"), encoding="utf-8"))
    for c in tw["cubic"]:
        if c["twin"]:
            a, b, cc = c["twin"][1]
            h = search_cubic(a, b, cc, B=1200)
            print("cubic twin lambda=%d: %dU^3 + %dV^3 + %dW^3 = 0; points with |V|,|W| <= 1200: %s" % (c["lambda"], a, b, cc, h[:3]), flush=True)
    for q in tw["quartic"]:
        for lab in ("twin_of_E", "twin_of_Ep"):
            if q[lab]:
                d, cc = q[lab]
                h = search_quartic(d, cc, B=1500)
                print("quartic %s lambda=%d: N^2 = %d M^4 + %d e^4; primitive points with M, e <= 1500: %s" % (lab, q["lambda"], d, cc, h[:3]), flush=True)


if __name__ == "__main__":
    main()
