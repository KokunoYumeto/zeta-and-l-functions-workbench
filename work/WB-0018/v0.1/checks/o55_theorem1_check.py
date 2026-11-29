"""Checks Theorem 1 at every prime p = (m|D|)^2 + t^2 (resp. 2p) for the given ranges of D, m.
Statement: WB-0018.001.
Run: python -I -B o55_theorem1_check.py 200 9 300
Expected output: o55_theorem1_check_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import collections
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bsd_family as B  # noqa: E402

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200
MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 9
T = int(sys.argv[3]) if len(sys.argv) > 3 else 300


def v(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def jac(a, n):
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def S(D):
    return (1 if D < 0 else -1) * (-1 if D % 16 in (1, 3, 11, 13) else 1)


def kap(D):
    return 1 if D % 16 in (1, 5) else -1


def fpf(n):
    return all(n % d ** 4 for d in range(2, int(round(abs(n) ** 0.25)) + 2))


PMAX = (MMAX * DMAX) ** 2 + T * T + 10
sieve = np.ones(PMAX + 1, dtype=bool)
sieve[:2] = False
sieve[4::2] = False
for i in range(3, int(PMAX ** 0.5) + 1, 2):
    if sieve[i]:
        sieve[i * i::2 * i] = False

tally = collections.Counter()
fails = []
cells = collections.defaultdict(set)
for D in range(-DMAX, DMAX + 1):
    if D == 0 or not fpf(D):
        continue
    n = abs(D)
    e2 = v(n, 2)
    f = B.factor(n)
    ls = sorted(set(f))
    fidx = [np.array([ls.index(l) for l in f], dtype=np.int64)]
    for m in range(1, MMAX + 1):
        A = m * n
        jobs = []
        for t in range(0, T + 1):
            p = A * A + t * t
            if sieve[p] and p % 4 == 1 and (2 * D) % p != 0:
                jobs.append(("p", t, p))
            if A % 2 == 1 and t % 2 == 1:
                q = (A * A + t * t) // 2
                if sieve[q] and q % 4 == 1 and (2 * D) % q != 0:
                    jobs.append(("2p", t, q))
        if not jobs:
            continue
        P = np.array([j[2] for j in jobs], dtype=np.int64)
        for _, ap, _ in B.traces(P, 1, ls, [(D, f, 0, 0)], fidx):
            pass
        for (form, t, p), a in zip(jobs, ap.tolist()):
            sg = (-1) ** ((m - 1) // 2) if m % 2 else None
            if form == "p":
                if m % 2 == 0 or e2 >= 2:
                    key, ok = "(d)", abs(a) == 2 * t
                elif D % 4 in (2, 3):
                    key, ok = "(a)", a == S(D) * sg * 2 * A
                else:
                    key, ok = "(c)", a == S(D) * kap(D) * sg * (-1) ** (t // 2) * 2 * A
                    cells["(c)"].add((n % 16, m % 4, t % 4))
            else:
                if D % 4 != 1:
                    continue
                key, ok = "(b)", a == S(D) * sg * A + kap(D) * (-1) ** ((t - 1) // 2) * t
                cells["(b)"].add((n % 16, m % 4, t % 4))
            tally[(key, ok)] += 1
            if not ok and len(fails) < 20:
                fails.append((key, D, m, t, p, a))
print("fourth-power-free D, 0 < |D| <= %d; m <= %d; t <= %d" % (DMAX, MMAX, T))
for k in sorted(tally):
    print("  %s %s: %d primes" % (k[0], "holds" if k[1] else "FAILS", tally[k]))
print("  failures:", fails)
print("  residue cells (|D| mod 16, m mod 4, t mod 4) covered: (b) %d of 32, (c) %d of 32" % (len(cells["(b)"]), len(cells["(c)"])))

# (e) root numbers
here = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(here, "o55_rootnumbers_D60.json"), encoding="utf-8"))
ok_e = bad_e = 0
for o in rows:
    D = o["D"]
    if v(abs(D), 2) > 1:
        continue
    corr = 1
    for l, k in collections.Counter(B.factor(abs(D))).items():
        if l != 2 and k == 2:
            corr *= 1 if l % 4 == 1 else -1
    if o["w"] == S(D) * corr:
        ok_e += 1
    else:
        bad_e += 1
print("(e) w(E_D) = S(D) prod_{v_l(D) = 2} (-1/l), fourth-power-free |D| <= 60 with v2 <= 1: %d hold, %d fail" % (ok_e, bad_e))


def W2_VA(alpha):
    v2 = v(alpha, 2)
    a2 = alpha // 2 ** v2
    if v2 % 4 in (1, 3) and a2 % 8 in (1, 3):
        return -1
    if v2 % 4 == 0 and a2 % 16 in (1, 5, 9, 11, 13, 15):
        return -1
    if v2 % 4 == 2 and a2 % 16 in (1, 3, 5, 7, 11, 15):
        return -1
    return 1


cls_ok = cls_bad = 0
for D in range(-64, 65):
    if D == 0 or v(abs(D), 2) > 1:
        continue
    nodd = abs(D) >> v(abs(D), 2)
    lhs = -W2_VA(-D) * jac(-2 % nodd, nodd) if nodd > 1 else -W2_VA(-D)
    if lhs == S(D):
        cls_ok += 1
    else:
        cls_bad += 1
print("class identity -W2(-D)(-2/|D|_odd) = S(D) for 0 < |D| <= 64, v2 <= 1: %d hold, %d fail" % (cls_ok, cls_bad))
