"""L(C_D,1)/Omega and the analytic order of Sha for x^3 + y^3 = D, squarefree D prime to 3 in [D0, D1] with root number +1 (periods of the global minimal model, Tamagawa numbers by Tate's algorithm).
Statement: WB-0018.002 (Remark 2.3).
Run: python -I -B o55_cubic_lvalues.py 300 900
Expected output: o55_cubic_lvalues_out.txt and o55_cubic_lvalues_300_900.json
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import collections
import json
import math
import os
import sys

import mpmath
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o55_cubic_family as C  # noqa: E402
import o55_ec as E  # noqa: E402

D0, D1 = int(sys.argv[1]), int(sys.argv[2])
I1 = float(mpmath.quad(lambda X: 1 / mpmath.sqrt(X ** 3 - 1), [1, 2, mpmath.inf]))
fam = [D for D in range(D0, D1 + 1) if D % 3 and all(D % (q * q) for q in range(2, int(D ** 0.5) + 1)) and D % 9 in (1, 2, 5)]
out = []
for D in fam:
    a = (0, 0, 0, 0, -432 * D * D)
    disc = E.b_invariants(a)[6]
    N, loc, models = C.conductor_and_local(D, True)
    u = 1
    for p in loc:
        dm = E.b_invariants(models[p])[6]
        k = (E.val(disc, p) - E.val(dm, p))
        assert k % 12 == 0
        u *= p ** (k // 12)
    Om = u * (432 * D * D) ** (-1.0 / 6) * I1
    nmax = E.nterms_needed(N, y=1.0, eps=1e-13)
    primes = E.primes_upto(nmax)
    P1 = primes[(primes % 3 == 1) & ((6 * D) % primes != 0)]
    ap, _, _, _ = C.traces(D, P1)
    apv = dict(zip(P1.tolist(), ap.tolist()))
    for p in loc:
        if loc[p][1] == 0:
            apv[p] = E.ap_brute(models[p], p)
    badp = {p: 0 for p in loc if loc[p][1] >= 2}
    A = E.an_list(lambda p: apv.get(p, 0), badp, nmax, primes)
    n = np.arange(len(A), dtype=np.float64)
    L = 2.0 * float((A[1:] / n[1:] * np.exp(-2 * math.pi * n[1:] / math.sqrt(N))).sum())
    cprod = 1
    for p in loc:
        cprod *= loc[p][2]
    R = L / Om
    out.append({"D": D, "N": N, "L": L, "Omega": Om, "L_over_Omega": R, "prod_c": cprod,
                "sha_an": R / cprod, "local": {str(p): loc[p] for p in loc}})
sq = collections.Counter()
dev = 0.0
for o in out:
    s = o["sha_an"]
    k = round(math.sqrt(max(s, 0)))
    if abs(s) < 1e-6:
        sq["0 (analytic rank >= 2)"] += 1
    else:
        sq[k * k] += 1
        dev = max(dev, abs(s - k * k))
print("x^3 + y^3 = D, squarefree D prime to 3, %d <= D <= %d, root number +1: %d curves" % (D0, D1, len(out)))
print("analytic |Sha| = (L/Omega)/prod c_p: largest distance from a perfect square (nonzero values): %.2e" % dev)
print("values:", dict(sorted(sq.items(), key=lambda kv: str(kv[0]))))
print("first rows (D, N, L/Omega, prod c_p, Sha_an):")
for o in out[:12]:
    print("   %4d  %9d  %12.6f  %3d  %10.6f  %s" % (o["D"], o["N"], o["L_over_Omega"], o["prod_c"], o["sha_an"], o["local"]))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "o55_cubic_lvalues_%d_%d.json" % (D0, D1)), "w",
                    encoding="utf-8"), indent=0)
