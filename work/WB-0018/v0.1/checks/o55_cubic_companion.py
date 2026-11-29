"""The companion lines of Theorem 2(b): primes with 3p = A^2 - Ab + b^2, A = mD, A + b = 0 mod 3; sign(a_p) w(D) and a_p/(mD) by (D mod 9, m mod 3, b mod 9).
Statement: WB-0018.002.
Run: python -I -B o55_cubic_companion.py 100 400 4 30
Expected output: o55_cubic_companion_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import collections
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o55_cubic_family as C  # noqa: E402

DMIN, DMAX, MMAX, BMAX = (int(x) for x in sys.argv[1:5])
W9 = {1: 1, 2: 1, 5: 1, 4: -1, 7: -1, 8: -1}       # root numbers, squarefree D prime to 3 (o55_cubic_rootnumbers.json)
PMAX = ((MMAX * DMAX) ** 2 + MMAX * DMAX * BMAX + BMAX ** 2) // 3 + 10
sieve = np.ones(PMAX + 1, dtype=bool)
sieve[:2] = False
sieve[4::2] = False
for i in range(3, int(PMAX ** 0.5) + 1, 2):
    if sieve[i]:
        sieve[i * i::2 * i] = False
tab = collections.defaultdict(collections.Counter)
for D in range(DMIN, DMAX + 1):
    if D % 3 == 0 or any(D % (q * q) == 0 for q in range(2, int(D ** 0.5) + 1)):
        continue
    for m in range(1, MMAX + 1):
        A = m * D
        rows = []
        for b in range(-BMAX, BMAX + 1):
            if (A + b) % 3:
                continue
            n3 = A * A - A * b + b * b
            if n3 % 3:
                continue
            p = n3 // 3
            if p > 3 and p % 3 == 1 and sieve[p]:
                rows.append((b, p))
        if not rows:
            continue
        ap, _, _, _ = C.traces(D, np.array([r[1] for r in rows], dtype=np.int64))
        for (b, p), a in zip(rows, ap.tolist()):
            tab[(D % 9, m % 3, b % 9)][(round(a / A, 2), (1 if a > 0 else -1) * W9[D % 9])] += 1
print("3p = (mD)^2 - mD b + b^2: (D mod 9, m mod 3, b mod 9) -> {(a_p/(mD) rounded, sign(a_p) w(D)): count}")
for k in sorted(tab):
    vals = collections.Counter()
    for (r, s), c in tab[k].items():
        vals[(round(r), s)] += c
    print("   ", k, dict(vals))
