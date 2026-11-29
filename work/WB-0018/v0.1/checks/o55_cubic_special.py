"""The residue table of Theorem 2: traces on the lines pi = m|D| + b omega by (D mod 9, m mod 3, b mod 3).
Statement: WB-0018.002.
Run: python -I -B o55_cubic_special.py 1 150 6 60
Expected output: o55_cubic_special_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import collections
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o55_cubic_family as C  # noqa: E402

DMIN, DMAX, MMAX, BMAX = (int(x) for x in sys.argv[1:5])
HERE = os.path.dirname(os.path.abspath(__file__))


def unit_to_primary(A, b):
    """(eps, j) with eps omega^j (A + b omega) = 2 mod 3, or None if A + b = 0 mod 3."""
    if (A + b) % 3 == 0:
        return None
    x, y = A, b
    for j in range(3):
        for eps in (1, -1):
            xa, ya = eps * x, eps * y
            if xa % 3 == 2 and ya % 3 == 0:
                return eps, j
        x, y = -y, x - y      # multiply by omega
    raise AssertionError


def re2_omega_pow(k, x, y):
    """2 Re(omega^k (x + y omega))."""
    k %= 3
    for _ in range(k):
        x, y = -y, x - y
    return 2 * x - y


PMAX = (MMAX * DMAX) ** 2 + MMAX * DMAX * BMAX + BMAX ** 2 + 10
sieve = np.ones(PMAX + 1, dtype=bool)
sieve[:2] = False
sieve[4::2] = False
for i in range(3, int(PMAX ** 0.5) + 1, 2):
    if sieve[i]:
        sieve[i * i::2 * i] = False

ok = bad = 0
table = collections.defaultdict(collections.Counter)
for D in range(DMIN, DMAX + 1):
    if D % 3 == 0 or not C.cube_free(D):
        continue
    J = ((D * D - 1) // 3) % 3
    for m in range(1, MMAX + 1):
        A = m * D
        rows = []
        for b in range(-BMAX, BMAX + 1):
            p = A * A - A * b + b * b
            if p < 5 or not sieve[p] or p % 3 != 1:
                continue
            uj = unit_to_primary(A, b)
            if uj is None:
                continue
            rows.append((b, p, uj))
        if not rows:
            continue
        P = np.array([r[1] for r in rows], dtype=np.int64)
        ap, _, _, _ = C.traces(D, P)
        for (b, p, (eps, j)), a in zip(rows, ap.tolist()):
            pred = -eps * re2_omega_pow(j - J * (j + 1), A, b)
            if pred == a:
                ok += 1
            else:
                bad += 1
            c = -eps * re2_omega_pow(j - J * (j + 1), 1, 0) / 2.0 * 2   # main coefficient: a_p ~ c A
            table[(D % 9, m % 3, b % 3)][c] += 1
print("exact formula at p = N(mD + b omega), %d <= D <= %d cube-free, 3 not dividing D, m <= %d, |b| <= %d: %d hold, %d fail"
      % (DMIN, DMAX, MMAX, BMAX, ok, bad))
W = {}
rn = json.load(open(os.path.join(HERE, "o55_cubic_rootnumbers.json"), encoding="utf-8"))
for o in rn:
    D = o["D"]
    if D % 3 and all(D % (q * q) for q in range(2, 10)):
        W.setdefault(D % 9, set()).add(o["w"])
print("root numbers of squarefree D prime to 3, by D mod 9 (from the functional equation):", {k: sorted(v) for k, v in sorted(W.items())})
print("main coefficient c (a_p = c * mD + O(b)), by (D mod 9, m mod 3, b mod 3):")
for k in sorted(table):
    print("   ", k, dict(table[k]))
# weighted mean over the six classes, per (m mod 3), equal weight per class and per admissible b class
print("root-number-weighted mean of c over D mod 9 (squarefree classes), per m mod 3 and b mod 3:")
for m3 in range(3):
    line = []
    for b3 in range(3):
        vals = []
        for r9 in (1, 2, 4, 5, 7, 8):
            cs = table.get((r9, m3, b3))
            if not cs:
                continue
            c = list(cs)[0]
            w = list(W[r9])[0]
            vals.append((r9, w, c))
        if vals:
            line.append("b=%d: %s -> sum w c = %+.1f" % (b3, " ".join("%d:%+d*%+.0f" % v for v in vals), sum(w * c for _, w, c in vals)))
    print("   m mod 3 = %d: " % m3 + " | ".join(line))
