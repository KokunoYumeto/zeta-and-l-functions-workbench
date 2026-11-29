"""Frobenius traces of x^3 + y^3 = D from the cubic residue symbol (convention fixed by point counts: mode validate), conductors and root numbers.
Statement: WB-0018.002.
Run: python -I -B o55_cubic_family.py validate
Expected output: o55_cubic_convention.json and the printed counts
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import collections
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o55_ec as E  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CONV = {"s": None, "e": None}
CONV_FILE = os.path.join(HERE, "o55_cubic_convention.json")
if os.path.exists(CONV_FILE):
    CONV.update(json.load(open(CONV_FILE, encoding="utf-8")))


def modpow(base, exp, mod):
    result = np.ones_like(mod)
    b = base % mod
    e = exp.copy()
    while True:
        odd = (e & 1).astype(bool)
        result = np.where(odd, result * b % mod, result)
        e >>= 1
        if not e.any():
            return result
        b = b * b % mod


def eisenstein_primes(P):
    """For primes P = 1 mod 3 (int64 array, P < 2^31): a, b with P = a^2 - ab + b^2, pi = a + b omega = 2 mod 3,
    and w = image of omega mod pi (w = -a/b mod p)."""
    n = len(P)
    w0 = np.zeros(n, dtype=np.int64)
    todo = np.ones(n, dtype=bool)
    e3 = (P - 1) // 3
    for g in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
        idx = np.nonzero(todo)[0]
        if len(idx) == 0:
            break
        h = modpow(np.full(len(idx), g, dtype=np.int64), e3[idx], P[idx])
        ok = h != 1
        w0[idx[ok]] = h[ok]
        todo[idx[ok]] = False
    assert not todo.any()
    r = (2 * w0 + 1) % P               # sqrt(-3) mod p
    best_x = np.zeros(n, dtype=np.int64)
    best_y = np.zeros(n, dtype=np.int64)
    found = np.zeros(n, dtype=bool)
    for start in (r, P - r):
        u, v = P.copy(), start.copy()
        act = v * v > P
        while act.any():
            i = np.nonzero(act)[0]
            uu, vv = u[i], v[i]
            u[i], v[i] = vv, uu % vv
            act[i] = v[i] * v[i] > P[i]
        x = v
        rem = P - x * x
        y = np.rint(np.sqrt(np.maximum(rem, 0) / 3.0)).astype(np.int64)
        good = (x * x + 3 * y * y == P) & ~found
        best_x[good] = x[good]
        best_y[good] = y[good]
        found |= good
    assert found.all(), "Cornacchia failed"
    a = best_x + best_y
    b = 2 * best_y
    # associates: multiply by omega: (a, b) -> (-b, a - b); by -1: (-a, -b)
    for _ in range(3):
        for sgn in (1, -1):
            pass
    A = np.stack([a, b])
    cand = []
    cur = (a.copy(), b.copy())
    for k in range(3):
        cand.append(cur)
        cand.append((-cur[0], -cur[1]))
        cur = (-cur[1], cur[0] - cur[1])
    ra = np.zeros(n, dtype=np.int64)
    rb = np.zeros(n, dtype=np.int64)
    done = np.zeros(n, dtype=bool)
    for ca, cb in cand:
        ok = (ca % 3 == 2) & (cb % 3 == 0) & ~done
        ra[ok], rb[ok] = ca[ok], cb[ok]
        done |= ok
    assert done.all()
    assert np.all(ra * ra - ra * rb + rb * rb == P)
    binv = modpow(rb % P, P - 2, P)
    w = (-ra % P) * binv % P
    assert np.all((w * w + w + 1) % P == 0)
    return ra, rb, w


def cubic_k(D, P, e3, w):
    """k in {0,1,2}: D^((p-1)/3) = w^k mod p; 255 where p | D."""
    T = modpow(np.full(len(P), D % 1, dtype=np.int64) + (np.int64(D) % P), e3, P)
    k = np.full(len(P), 255, dtype=np.uint8)
    k[T == 1] = 0
    k[T == w] = 1
    k[T == w * w % P] = 2
    assert np.all((k != 255) | (D % P == 0))
    return k


def re_unit_times_pi(k, a, b, e):
    """2 Re(omega^(e k) * (a + b omega)), omega = (-1 + sqrt(-3))/2."""
    # omega^j * (a + b omega): j = 0: a + b w; j = 1: -b + (a - b) w; j = 2: (b - a) - a w
    j = (e * k.astype(np.int64)) % 3
    re2 = np.where(j == 0, 2 * a - b, np.where(j == 1, -2 * b - (a - b), 2 * (b - a) + a))
    return re2   # 2 Re(x + y w) = 2x - y


def traces(D, P, s=None, e=None):
    s = CONV["s"] if s is None else s
    e = CONV["e"] if e is None else e
    a, b, w = eisenstein_primes(P)
    k = cubic_k(D, P, (P - 1) // 3, w)
    ap = s * re_unit_times_pi(k, a, b, e)
    ap = np.where(k == 255, 0, ap)
    return ap, k, a, b


def validate():
    P = E.primes_upto(800)
    P = P[P % 3 == 1]
    Ds = [1, 2, 3, 4, 5, 6, 7, 9, 10, 12, 13, 17, 19, 20, 22, 25, 28, 30, 31, 35, 36, 37, 42, 43, 51, 61, 65, 70, 89, 97]
    Ds = Ds + [-d for d in Ds]
    res = {}
    for s in (1, -1):
        for e in (1, -1):
            good = tot = 0
            for D in Ds:
                ap, k, _, _ = traces(D, P, s, e)
                for p, v in zip(P.tolist(), ap.tolist()):
                    if (6 * D) % p == 0:
                        continue
                    tot += 1
                    good += int(E.ap_brute((0, 0, 0, 0, -432 * D * D), p) == v)
            res[(s, e)] = (good, tot)
            print("a_p = %+d * 2 Re(chi^%+d pi): %d of %d point counts agree" % (s, e, good, tot))
    z = [E.ap_brute((0, 0, 0, 0, -432 * D * D), p) for D in (1, 2, 5, -7) for p in (5, 11, 17, 23, 29, 41, 47)]
    print("a_p at p = 2 mod 3 (28 cases), all zero:", all(v == 0 for v in z))
    best = [k for k, v in res.items() if v[0] == v[1]]
    print("convention reproducing every count:", best)
    if len(best) == 1:
        json.dump({"s": best[0][0], "e": best[0][1]}, open(CONV_FILE, "w", encoding="utf-8"))
        print("saved ->", CONV_FILE)


def cube_free(n):
    return all(n % d ** 3 for d in range(2, int(round(abs(n) ** (1 / 3))) + 2))


def factor(n):
    f, d = [], 2
    n = abs(n)
    while d * d <= n:
        while n % d == 0:
            f.append(d)
            n //= d
        d += 1
    if n > 1:
        f.append(n)
    return f


def conductor_and_local(D, want_models=False):
    a = (0, 0, 0, 0, -432 * D * D)
    bad = sorted(set([2, 3] + factor(D)))
    N, loc, models = 1, {}, {}
    for p in bad:
        k, f, c, mm = E.tate(a, p)
        N *= p ** f
        loc[p] = (k, f, c)
        models[p] = mm
    return (N, loc, models) if want_models else (N, loc)


def rootnumbers(DMAX):
    out = []
    for D in range(1, DMAX + 1):
        if not cube_free(D):
            continue
        N, loc, models = conductor_and_local(D, True)
        nmax = E.nterms_needed(N)
        primes = E.primes_upto(nmax)
        P1 = primes[(primes % 3 == 1) & ((6 * D) % primes != 0)]
        ap, _, _, _ = traces(D, P1)
        apv = dict(zip(P1.tolist(), ap.tolist()))
        assert all(loc[p][1] != 1 for p in loc), "multiplicative reduction not expected for a CM curve"
        badp = {p: 0 for p in loc if loc[p][1] >= 2}
        for p in loc:
            if loc[p][1] == 0:     # good reduction at 2 or 3 on the minimal model
                apv[p] = E.ap_brute(models[p], p)
        A = E.an_list(lambda p: apv.get(p, 0), badp, nmax, primes)
        r = E.theta_test(A, N)
        w = int(round(r[0]))
        ok = abs(r[0] - w) < 1e-6 and abs(r[1] - w) < 1e-6 and abs(w) == 1
        out.append({"D": D, "N": N, "local": {str(p): loc[p] for p in loc}, "w": w, "fe_ok": ok, "ratios": r})
    fails = [o["D"] for o in out if not o["fe_ok"]]
    print("cube-free 1 <= D <= %d: %d curves; functional equation (two test points, 1e-6) fails for: %s" % (DMAX, len(out), fails))
    json.dump(out, open(os.path.join(HERE, "o55_cubic_rootnumbers.json"), "w", encoding="utf-8"), indent=0)
    by = collections.defaultdict(collections.Counter)
    for o in out:
        D = o["D"]
        if all(v == 1 for v in collections.Counter(factor(D)).values()) and D % 3 != 0:
            by["squarefree, 3 does not divide D, D mod 9 = %d" % (D % 9)][o["w"]] += 1
    for k in sorted(by):
        print("  ", k, dict(by[k]))
    return out


def special(DMAX, MMAX, BMAX):
    """pi = A + b omega with A = m|D| (and its associates): p = A^2 - A b + b^2 prime, |b| <= BMAX."""
    rows = collections.defaultdict(collections.Counter)
    tot = 0
    for D in range(1, DMAX + 1):
        if not cube_free(D) or D % 3 == 0:
            continue
        for m in range(1, MMAX + 1):
            A = m * D
            bs = [b for b in range(-BMAX, BMAX + 1) if b != 0]
            ps = [A * A - A * b + b * b for b in bs]
            keep = [(b, p) for b, p in zip(bs, ps) if p > 3 and p % 3 == 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))]
            if not keep:
                continue
            P = np.array([p for _, p in keep], dtype=np.int64)
            ap, k, a, bb = traces(D, P)
            for (b, p), v in zip(keep, ap.tolist()):
                tot += 1
                rows[(D % 9, m % 3, b % 3)][round(v / A, 1)] += 1
    print("special primes p = A^2 - A b + b^2, A = m D (D cube-free, 3 not dividing D): %d primes" % tot)
    print("  (D mod 9, m mod 3, b mod 3): values of a_p/(m D) rounded to 0.1, with counts")
    for key in sorted(rows):
        print("   ", key, dict(sorted(rows[key].items())))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "validate":
        validate()
    elif mode == "rootnumbers":
        rootnumbers(int(sys.argv[2]))
    elif mode == "special":
        special(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
