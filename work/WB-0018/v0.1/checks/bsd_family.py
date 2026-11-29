"""Frobenius traces of y^2 = x^3 - Dx from the quartic residue symbol, with the sign convention fixed by point counts (mode validate).
Statement: WB-0018.001.
Run: python -I -B bsd_family.py validate
Expected output: printed agreement counts
Written by Claude Fable 5.2 (Anthropic) at effort max, 28-29 November 2026."""
import json
import math
import sys
import time

import numpy as np

SMALL_T = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103,
           107, 109, 113, 127, 131, 137, 139, 149, 151]
import os
BPO = int(os.environ.get('BPO', '2'))   # bins per octave of p/N
LO = -9            # lowest octave: p/N >= 2^LO
HI = 1.5           # p/N < 2^HI
NB = int(round((HI - LO) * BPO))
OFF = -LO * BPO
S1 = None          # sign of the k = 1 value, set by validate / passed to run
G = {}


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    s[4::2] = False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if s[i]:
            s[i * i::2 * i] = False
    return np.nonzero(s)[0].astype(np.int64)


def modpow(base, exp, mod):
    """base^exp mod mod, elementwise; int64 arrays, mod < 2^31."""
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


def two_squares(P):
    """For primes P = 1 mod 4: a (odd, signed so that a + b = 1 mod 4), b (even, > 0), iota = -a/b mod p."""
    n = len(P)
    r = np.zeros(n, dtype=np.int64)
    todo = np.ones(n, dtype=bool)
    e4 = (P - 1) // 4
    for t in SMALL_T:
        idx = np.nonzero(todo)[0]
        if len(idx) == 0:
            break
        p = P[idx]
        x = modpow(np.full(len(idx), t, dtype=np.int64), e4[idx], p)
        ok = (x * x % p) == p - 1
        r[idx[ok]] = x[ok]
        todo[idx[ok]] = False
    assert not todo.any(), "no non-residue found for some prime"
    u, v = P.copy(), r.copy()
    act = v * v > P
    while act.any():
        i = np.nonzero(act)[0]
        uu, vv = u[i], v[i]
        u[i], v[i] = vv, uu % vv
        act[i] = v[i] * v[i] > P[i]
    x = v
    y = np.rint(np.sqrt((P - x * x).astype(np.float64))).astype(np.int64)
    assert np.all(x * x + y * y == P)
    oddx = (x & 1) == 1
    a = np.where(oddx, x, y)
    b = np.where(oddx, y, x)
    a = np.where((a + b) % 4 == 3, -a, a)
    assert np.all((a + b) % 4 == 1)
    iota = np.where((a + b * r) % P == 0, r, P - r)
    assert np.all((a + b * iota) % P == 0)
    return a, b, iota


def quartic_k(l, P, e4, iota):
    """k in {0,1,2,3} with l^((p-1)/4) = iota^k mod p; 255 where p divides l."""
    T = modpow(np.full(len(P), l, dtype=np.int64), e4, P)
    k = np.full(len(P), 255, dtype=np.uint8)
    k[T == 1] = 0
    k[T == iota] = 1
    k[T == P - 1] = 2
    k[T == P - iota] = 3
    assert np.all((k != 255) | (l % P == 0))
    return k


def factor(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0:
            f.append(d)
            n //= d
        d += 1
    if n > 1:
        f.append(n)
    return f


def family(D0, D1):
    out = []
    for m in range(D0, D1 + 1):
        f = factor(m)
        if len(set(f)) != len(f):
            continue
        for D in (m, -m):
            c = 32 if D % 4 == 1 else 64      # N = 2^5 D^2 (D = 1 mod 4), 2^6 D^2 (D = 3 mod 4), 2^8 (D/2)^2 = 2^6 D^2 (D even)
            eps2 = -1 if D % 16 in (1, 3, 11, 13) else 1
            w = (1 if D < 0 else -1) * eps2          # Birch-Stephens, from memory: sgn(-D) * eps2(D)
            out.append((D, f, c, w))
    return out


def init(D0, D1, s1):
    fam = family(D0, D1)
    ls = sorted({l for _, f, _, _ in fam for l in f})
    pos = {l: j for j, l in enumerate(ls)}
    G["fam"] = fam
    G["ls"] = ls
    G["fidx"] = [np.array([pos[l] for l in f], dtype=np.int64) for _, f, _, _ in fam]
    G["log2N"] = np.array([math.log2(c * D * D) for D, _, c, _ in fam])
    G["s1"] = s1


def traces(P, s1, ls, fam, fidx):
    """Generator of (i, ap, bad) for each curve i of fam over the primes P."""
    a, b, iota = two_squares(P)
    e4 = (P - 1) // 4
    n = len(P)
    K = np.empty((len(ls), n), dtype=np.uint8)
    for j, l in enumerate(ls):
        K[j] = quartic_k(l, P, e4, iota)
    km1 = np.where(P % 8 == 1, 0, 2).astype(np.int64)
    VA = np.concatenate([2 * a, s1 * 2 * b, -2 * a, -s1 * 2 * b])
    ar = np.arange(n)
    for i, (D, _, _, _) in enumerate(fam):
        kk = K[fidx[i]]
        bad = (kk == 255).any(axis=0)
        kD = kk.sum(axis=0, dtype=np.int64)
        if D < 0:
            kD = kD + km1
        kD &= 3
        ap = VA[kD * n + ar]
        ap[bad] = 0
        yield i, ap, bad


def work(P):
    fam, ls, fidx, log2N, s1 = G["fam"], G["ls"], G["fidx"], G["log2N"], G["s1"]
    nD = len(fam)
    lw = np.log(P) / P
    l2 = np.log2(P)
    mn = np.zeros(nD)
    S = np.zeros((nD, NB))
    C = np.zeros((nD, NB))
    for i, ap, bad in traces(P, s1, ls, fam, fidx):
        mn[i] = float((ap * lw).sum())
        e = np.floor((l2 - log2N[i]) * BPO).astype(np.int64) + OFF
        ok = (e >= 0) & (e < NB) & ~bad
        e = e[ok]
        S[i] = np.bincount(e, weights=ap[ok].astype(np.float64), minlength=NB)
        C[i] = np.bincount(e, minlength=NB)
    return mn, S, C


def brute_ap(D, p):
    x = np.arange(p, dtype=np.int64)
    v = (x * x % p * x - D * x) % p
    leg = modpow(v, np.full(p, (p - 1) // 2, dtype=np.int64), np.full(p, p, dtype=np.int64))
    leg = np.where(leg == p - 1, -1, leg)
    return -int(leg.sum())


def validate():
    P = primes_upto(700)
    P = P[P % 4 == 1]
    Ds = [1, -1, 2, -2, 3, -3, 5, -5, 6, -6, 7, -7, 10, -10, 13, -14, 15, -15, 21, 33, -35, 101, -210]
    fam = [(D, factor(abs(D)), 0, 0) for D in Ds]
    ls = sorted({l for _, f, _, _ in fam for l in f})
    pos = {l: j for j, l in enumerate(ls)}
    fidx = [np.array([pos[l] for l in f], dtype=np.int64) for _, f, _, _ in fam]
    res = {}
    for s1 in (1, -1):
        good = tot = 0
        for i, ap, bad in traces(P, s1, ls, fam, fidx):
            D = Ds[i]
            for j, p in enumerate(P):
                want = brute_ap(D, int(p))
                tot += 1
                good += int(want == int(ap[j]))
        res[s1] = (good, tot)
        print("sign of the k = 1 value %+d: %d of %d traces agree with the point count" % (s1, good, tot))
    # p = 3 mod 4: a_p = 0
    z = [brute_ap(D, p) for D in (1, -2, 3, 5) for p in (3, 7, 11, 19, 23, 31, 43)]
    print("a_p at p = 3 mod 4 (28 cases), all zero:", all(v == 0 for v in z))
    best = [s for s in res if res[s][0] == res[s][1]]
    print("convention that reproduces every count:", best)


def run(D0, D1, workers, out):
    from multiprocessing import Pool
    t0 = time.time()
    B = int(2 ** HI * 64 * D1 * D1) + 1
    P = primes_upto(B)
    P = P[P % 4 == 1]
    print("squarefree |D| in [%d, %d]; primes = 1 mod 4 up to %d: %d (%.0f s)" % (D0, D1, B, len(P), time.time() - t0),
          flush=True)
    chunks = [P[i:i + 100000] for i in range(0, len(P), 100000)]
    fam = family(D0, D1)
    nD = len(fam)
    mn = np.zeros(nD)
    S = np.zeros((nD, NB))
    C = np.zeros((nD, NB))
    with Pool(workers, initializer=init, initargs=(D0, D1, S1)) as pool:
        for n, (m, s, c) in enumerate(pool.imap_unordered(work, chunks), 1):
            mn += m
            S += s
            C += c
            if n % 10 == 0 or n == len(chunks):
                print("  chunk %d of %d (%.0f s)" % (n, len(chunks), time.time() - t0), flush=True)
    res = {"D0": D0, "D1": D1, "B": B, "BPO": BPO, "LO": LO, "HI": HI, "s1": S1,
           "curves": [{"D": D, "c": c, "w": w, "mn": mn[i] / math.log(B), "S": S[i].tolist(), "C": C[i].tolist()}
                      for i, (D, _, c, w) in enumerate(fam)]}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh)
    print("curves: %d -> %s (%.0f s)" % (nD, out, time.time() - t0))


def analyze(path):
    r = json.load(open(path, encoding="utf-8"))
    cur = r["curves"]
    print("family: squarefree |D| in [%d, %d], %d curves; primes = 1 mod 4 up to %d" % (r["D0"], r["D1"], len(cur), r["B"]))
    print("\n1. Mestre-Nagao sum (1/log B) sum a_p log p / p by class of D; heuristic value -rank + 1/2")
    print("   sign  D mod 16   curves   mean    s.e.   predicted root number")
    for sg in (1, -1):
        for res in (1, 3, 5, 7, 9, 11, 13, 15, 2, 6, 10, 14):
            g = [c for c in cur if (c["D"] > 0) == (sg > 0) and c["D"] % 16 == res]
            if not g:
                continue
            v = np.array([c["mn"] for c in g])
            print("    %s     %2d      %4d    %+.3f   %.3f      %+d" % ("+" if sg > 0 else "-", res, len(g), v.mean(),
                                                                       v.std(ddof=1) / math.sqrt(len(g)), g[0]["w"]))
    for w in (1, -1):
        v = np.array([c["mn"] for c in cur if c["w"] == w])
        print("   predicted root number %+d: %d curves, mean %+.3f (s.e. %.3f)" % (w, len(v), v.mean(),
                                                                                    v.std(ddof=1) / math.sqrt(len(v))))
    S = np.array([c["S"] for c in cur])
    C = np.array([c["C"] for c in cur])
    w = np.array([c["w"] for c in cur], dtype=float)
    print("\n2. Mean of a_p over the split primes in a bin of p/N, over the family")
    print("   p/N from      curves   primes/curve   root-number-weighted   s.e.     even (w=+1)   odd (w=-1)   unweighted")
    for b in range(NB):
        use = C[:, b] > 0
        if use.sum() < 50:
            continue
        s, c, ww = S[use, b], C[use, b], w[use]
        tot = c.sum()
        rw = (ww * s).sum() / tot
        se = math.sqrt((((ww * s) - rw * c) ** 2).sum()) / tot
        ev = s[ww > 0].sum() / max(c[ww > 0].sum(), 1)
        od = s[ww < 0].sum() / max(c[ww < 0].sum(), 1)
        un = s.sum() / tot
        print("   %8.4f      %5d     %9.0f        %+8.3f          %.3f     %+8.3f     %+8.3f     %+8.3f" % (
            2.0 ** (r["LO"] + b / r["BPO"]), int(use.sum()), tot / use.sum(), rw, se, ev, od, un))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "validate":
        validate()
    elif mode == "run":
        S1 = int(sys.argv[6]) if len(sys.argv) > 6 else 1
        run(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif mode == "analyze":
        analyze(sys.argv[2])
