"""Root numbers of y^2 = x^3 - Dx by the theta test with conductors from Tate's algorithm, against the formula of Theorem 1(e).
Statement: WB-0018.001.
Run: python -I -B o55_identity_check.py 120 7 200
Expected output: o55_identity_check_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import collections
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bsd_family as B  # noqa: E402
import o55_ec as E  # noqa: E402

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 120
MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 7
T = int(sys.argv[3]) if len(sys.argv) > 3 else 200


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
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


def fourth_power_free(n):
    for d in range(2, int(round(abs(n) ** 0.25)) + 2):
        if n % d ** 4 == 0:
            return False
    return True


def factor_list(n):
    return B.factor(abs(n))


Ds = [D for D in range(-DMAX, DMAX + 1) if D != 0 and fourth_power_free(D)]
PMAX = (MMAX * DMAX) ** 2 + T * T + 10
sieve = np.ones(PMAX + 1, dtype=bool)
sieve[:2] = False
sieve[4::2] = False
for i in range(3, int(PMAX ** 0.5) + 1, 2):
    if sieve[i]:
        sieve[i * i::2 * i] = False


def ap_quartic(D, P):
    f = factor_list(D)
    ls = sorted(set(f))
    fidx = [np.array([ls.index(l) for l in f], dtype=np.int64)]
    out = None
    for _, ap, bad in B.traces(np.array(P, dtype=np.int64), 1, ls, [(D, f, 0, 0)], fidx):
        out = ap
    return out


res = collections.defaultdict(collections.Counter)
examples = {}
brute_checked = brute_bad = 0
rng = np.random.default_rng(7)
for D in Ds:
    A0 = abs(D)
    for m in range(1, MMAX + 1):
        A = m * A0
        for form in ("p", "2p"):
            if form == "p":
                ts = [t for t in range(0, T + 1) if A * A + t * t <= PMAX and sieve[A * A + t * t]]
                P = [A * A + t * t for t in ts]
            else:
                ts = [t for t in range(1, T + 1, 2) if A % 2 == 1 and (A * A + t * t) // 2 <= PMAX
                      and sieve[(A * A + t * t) // 2]]
                P = [(A * A + t * t) // 2 for t in ts]
            keep = [(t, p) for t, p in zip(ts, P) if p % 4 == 1 and (2 * D) % p != 0]
            if not keep:
                continue
            ts = [t for t, _ in keep]
            P = [p for _, p in keep]
            ap = ap_quartic(D, P)
            for t, p, a in zip(ts, P, ap.tolist()):
                if p < 3000 and rng.random() < 0.05:
                    brute_checked += 1
                    if E.ap_brute((0, 0, 0, -D, 0), p) != a:
                        brute_bad += 1
                e2 = E.val(D, 2)
                odd = A0 >> e2
                key_cls = ("D odd, D=%d mod 4" % (D % 4)) if e2 == 0 else ("v2(D)=%d" % e2)
                if form == "p":
                    r = a / (2.0 * A)
                    if m % 2 == 1 and e2 == 0:
                        pred = jacobi(-2 % odd if odd > 1 else 1, odd) * (-1) ** ((m - 1) // 2) * 2 * A
                        if D % 4 == 1:
                            pred *= (-1) ** (t // 2)
                        res[("p", key_cls, "m odd")]["agree" if a == pred else "DISAGREE"] += 1
                    elif m % 2 == 1 and e2 == 1:
                        pred = (1 if D < 0 else -1) * (-1) ** ((m - 1) // 2) * 2 * A
                        res[("p", key_cls, "m odd")]["agree" if a == pred else "DISAGREE"] += 1
                    else:
                        lab = "|a_p| = 2m|D|" if abs(a) == 2 * A else ("|a_p| = 2t" if abs(a) == 2 * t else "|a_p| other")
                        res[("p", key_cls, "m %s" % ("odd" if m % 2 else "even"))][lab] += 1
                else:
                    # 2p = A^2 + t^2, D odd
                    if abs(a) == A + t:
                        d = 1
                    elif abs(a) == abs(A - t):
                        d = -1
                    else:
                        d = 0
                    if d == 0:
                        res[("2p", key_cls, "m %d mod 4" % (m % 4))]["|a_p| not m|D| +- t"] += 1
                        continue
                    s = (a > 0) - (a < 0)
                    sgn_core = s if d == 1 else s * (1 if A > t else -1)   # sign of a_p / (A + d t)
                    res[("2p", key_cls, "m %d mod 4" % (m % 4))]["d=%+d" % d] += 1
                    examples.setdefault(("2p", D % 16, m % 4, t % 8), set()).add((sgn_core, d))
print("brute-force point counts on a sample: %d checked, %d disagree" % (brute_checked, brute_bad))
print("\nPredictions (P1)-(P3) and the tabulated cases:")
for k in sorted(res):
    print("  ", k, dict(res[k]))
# 2p form: is (sign, d) a function of (D mod 16, m mod 4, t mod 8)?
tab = collections.defaultdict(dict)
amb = 0
for (form, r16, m4, t8), v in sorted(examples.items()):
    if len(v) > 1:
        amb += 1
    tab[(r16, m4)][t8] = sorted(v)
print("\n2p = (m|D|)^2 + t^2, D = 1 mod 4: (sign of a_p/(m|D| + d t), d) by D mod 16, m mod 4, t mod 8; ambiguous cells:", amb)
for k in sorted(tab):
    print("   D mod 16 = %2d, m mod 4 = %d:" % k, " ".join("t=%d:%s" % (t8, tab[k][t8]) for t8 in sorted(tab[k])))

# root numbers by the functional equation
print("\nRoot numbers from the functional equation (theta test), conductor from Tate's algorithm:")
out = []
mism = 0
for D in Ds:
    if abs(D) > 60:
        continue
    a = (0, 0, 0, -D, 0)
    bad = sorted(set([2] + factor_list(D)))
    N = 1
    loc = {}
    for p in bad:
        k, f, c, _ = E.tate(a, p)
        N *= p ** f
        loc[p] = (k, f, c)
    nmax = E.nterms_needed(N)
    primes = E.primes_upto(nmax)
    Pq = primes[(primes % 4 == 1)]
    Pq = Pq[(2 * D) % Pq != 0]
    apv = dict(zip(Pq.tolist(), ap_quartic(D, Pq.tolist()).tolist()))
    A = E.an_list(lambda p: apv.get(p, 0), {p: 0 for p in bad}, nmax, primes)
    r = E.theta_test(A, N)
    w = int(round(r[0]))
    ok = abs(r[0] - w) < 1e-6 and abs(r[1] - w) < 1e-6 and abs(w) == 1
    sqf = all(v == 1 for v in collections.Counter(factor_list(D)).values())
    rec = None
    if sqf:
        eps2 = -1 if D % 16 in (1, 3, 11, 13) else 1
        rec = (1 if D < 0 else -1) * eps2
        if rec != w:
            mism += 1
    out.append({"D": D, "N": N, "local": {str(p): loc[p] for p in loc}, "w": w, "fe_ok": ok,
                "ratios": r, "squarefree": sqf, "w_recorded_formula": rec})
bad_fe = [o["D"] for o in out if not o["fe_ok"]]
print("  curves: %d; functional equation satisfied (both test points, 1e-6): %d; failures: %s" % (
    len(out), len(out) - len(bad_fe), bad_fe[:20]))
print("  squarefree D: recorded formula sgn(-D) eps2(D) disagrees with the functional equation in %d cases" % mism)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "o55_rootnumbers_D60.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=0)
print("  table -> o55_rootnumbers_D60.json")
