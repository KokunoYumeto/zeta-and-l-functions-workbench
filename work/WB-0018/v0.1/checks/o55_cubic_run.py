"""Family run for x^3 + y^3 = D, squarefree D prime to 3 in [D0, D1]: per curve the sums of a_p over the split primes in bins of p/N, the Mestre-Nagao sum, and the same bin sums over the primes of the lines of Theorem 2 (the special primes).
Statement: WB-0018.002 (Remark 2.3).
Run: python -I -B o55_cubic_run.py 300 900 o55_cubic_family_300_900.json
Expected output: o55_cubic_family_300_900.json
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o55_cubic_family as C  # noqa: E402
import o55_ec as E  # noqa: E402

D0, D1, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
BPO, LO, HI = 6, -9, 1.5
NB = int(round((HI - LO) * BPO))
OFF = -LO * BPO
S_CONV = C.CONV["s"]
E_CONV = C.CONV["e"]
t0 = time.time()
fam = [D for D in range(D0, D1 + 1) if D % 3 and all(D % (q * q) for q in range(2, int(D ** 0.5) + 1))]
f3 = {D: (2 if D % 9 in (2, 7) else 3) for D in fam}
W = {D: (1 if D % 9 in (1, 2, 5) else -1) for D in fam}
logN = {D: math.log2(3 ** f3[D] * D * D) for D in fam}
B = int(2 ** HI * 27 * D1 * D1) + 1
P = E.primes_upto(B)
P = P[P % 3 == 1]
print("family: %d curves; primes = 1 mod 3 up to %d: %d (%.0f s)" % (len(fam), B, len(P), time.time() - t0), flush=True)
a, b, w = C.eisenstein_primes(P)
e3 = (P - 1) // 3
ls = sorted({q for D in fam for q in C.factor(D)})
K = np.empty((len(ls), len(P)), dtype=np.uint8)
for j, q in enumerate(ls):
    K[j] = C.cubic_k(q, P, e3, w)
print("cubic symbols of %d primes l (%.0f s)" % (len(ls), time.time() - t0), flush=True)
pos = {q: j for j, q in enumerate(ls)}
l2 = np.log2(P)
lw = np.log(P) / P
res = []
for D in fam:
    kk = K[[pos[q] for q in C.factor(D)]]
    badm = (kk == 255).any(axis=0)
    k = (kk.astype(np.int64).sum(axis=0)) % 3
    ap = S_CONV * C.re_unit_times_pi(k, a, b, E_CONV)
    ap[badm] = 0
    mn = float((ap * lw).sum()) / math.log(B)
    e = np.floor((l2 - logN[D]) * BPO).astype(np.int64) + OFF
    ok = (e >= 0) & (e < NB) & ~badm
    S = np.bincount(e[ok], weights=ap[ok].astype(np.float64), minlength=NB)
    Cn = np.bincount(e[ok], minlength=NB)
    # special primes
    Ssp = np.zeros(NB)
    Csp = np.zeros(NB)
    nsp = 0
    m = 1
    while (m * D) ** 2 * 0.75 <= B:
        A = m * D
        bs = np.arange(-(A // 2) + (0 if A % 2 else 1), A // 2 + 1, dtype=np.int64)
        if f3[D] == 3:
            bs = bs[(A + bs) % 3 != 0]
            pp = A * A - A * bs + bs * bs
        else:
            bs = bs[(A + bs) % 3 == 0]
            pp = (A * A - A * bs + bs * bs) // 3
        good = (pp <= B) & (pp > 3)
        bs, pp = bs[good], pp[good]
        idx = np.searchsorted(P, pp)
        isp = (idx < len(P)) & (P[np.minimum(idx, len(P) - 1)] == pp)
        idx = idx[isp]
        if len(idx):
            ee = np.floor((l2[idx] - logN[D]) * BPO).astype(np.int64) + OFF
            okk = (ee >= 0) & (ee < NB) & ~badm[idx]
            Ssp += np.bincount(ee[okk], weights=ap[idx][okk].astype(np.float64), minlength=NB)
            Csp += np.bincount(ee[okk], minlength=NB)
            nsp += int(okk.sum())
        m += 1
    res.append({"D": D, "w": W[D], "f3": f3[D], "mn": mn, "S": S.tolist(), "C": Cn.tolist(), "Ssp": Ssp.tolist(),
                "Csp": Csp.tolist(), "nsp": nsp})
json.dump({"D0": D0, "D1": D1, "B": B, "BPO": BPO, "LO": LO, "HI": HI, "curves": res}, open(OUT, "w", encoding="utf-8"))
print("done: %d curves -> %s (%.0f s)" % (len(res), OUT, time.time() - t0))
