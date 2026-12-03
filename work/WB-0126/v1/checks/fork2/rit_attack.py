r"""Attack on 'Radical identity testing is in coRP' (E_CXB_08_RIT): the algorithm of Section 3 run on random instances whose answer is known exactly.
Zero instances: P(h) with P the characteristic polynomial of a random element h of Z[sqrt[D]{b_1},...] (computed exactly), evaluated by Horner's scheme.
Near misses: P with one coefficient changed by 1, and small nonzero numbers (values down to 1e-1900).
Roots in F_(p^2) are chosen at random (any choice must be sound). fork 2, dd887cb0, Claude Opus 5.5 at effort max, 1 Dec 2026."""
import itertools
import random
from math import comb, gcd

rnd = random.Random(20261201)


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prime(m, J, bits):
    while True:
        p = (rnd.getrandbits(bits) >> J << J) - 1
        if p > 2 ** (bits - 2) and gcd(m, p * (p - 1)) == 1 and is_prime(p):
            return p


class F2:  # F_p(i), p = 3 mod 4
    def __init__(s, p):
        s.p = p

    def mul(s, a, b):
        return ((a[0] * b[0] - a[1] * b[1]) % s.p, (a[0] * b[1] + a[1] * b[0]) % s.p)

    def add(s, a, b):
        return ((a[0] + b[0]) % s.p, (a[1] + b[1]) % s.p)

    def pw(s, a, k):
        r = (1, 0)
        while k:
            if k & 1:
                r = s.mul(r, a)
            a = s.mul(a, a)
            k >>= 1
        return r

    def sqrt(s, a):
        """a square root in F_p(i), with a random sign; None if there is none"""
        p = s.p
        x, y = a
        r = None
        if y == 0:
            if pow(x, (p - 1) // 2, p) in (0, 1):
                r = (pow(x, (p + 1) // 4, p), 0)
            else:
                r = (0, pow(-x % p, (p + 1) // 4, p))
        else:
            n = (x * x + y * y) % p
            t = pow(n, (p + 1) // 4, p)
            if t * t % p != n:
                return None
            for tt in (t, -t % p):
                h = (x + tt) * pow(2, -1, p) % p
                if pow(h, (p - 1) // 2, p) == 1:
                    u = pow(h, (p + 1) // 4, p)
                    r = (u, y * pow(2 * u, -1, p) % p)
                    break
            if r is None:
                return None
        if rnd.random() < .5:
            r = (-r[0] % p, -r[1] % p)
        return r


def roots(b, e, m, p, F):
    """a random D-th root of b in F_p(i), D = 2^e m"""
    c = (pow(b % p, pow(m, -1, p - 1), p), 0) if m > 1 else (b % p, 0)
    for _ in range(e):
        c = F.sqrt(c)
        if c is None:
            return None
    return c


def ring_mul(u, v, D, b):
    r, w = len(b), {}
    for x, cx in u.items():
        for y, cy in v.items():
            k, c = [], cx * cy
            for j in range(r):
                t = x[j] + y[j]
                if t >= D:
                    t -= D
                    c *= b[j]
                k.append(t)
            k = tuple(k)
            w[k] = w.get(k, 0) + c
    return w


def charpoly(h, D, b):
    """characteristic polynomial of the multiplication by h on Z[Y]/(Y_j^D - b_j) (Faddeev-LeVerrier, exact)"""
    r = len(b)
    basis = list(itertools.product(range(D), repeat=r))
    n = len(basis)
    ix = {t: i for i, t in enumerate(basis)}
    A = [[0] * n for _ in range(n)]
    for t in basis:
        for k, c in ring_mul(h, {t: 1}, D, b).items():
            A[ix[k]][ix[t]] += c
    M, co, rg = [[0] * n for _ in range(n)], [1], range(n)
    for k in range(1, n + 1):
        M = [[sum(A[i][l] * M[l][j] for l in rg if A[i][l]) for j in rg] for i in rg]
        for i in rg:
            M[i][i] += co[-1]
        t = sum(A[i][l] * M[l][i] for i in rg for l in rg if A[i][l])
        assert t % k == 0
        co.append(-t // k)
    return co


def test(D, b, inst, reps=3, bits=256):
    e, m = 0, D
    while m % 2 == 0:
        m //= 2
        e += 1
    for _ in range(reps):
        p = prime(m, max(e + 2, 3), bits)
        F = F2(p)
        ys = [roots(x, e, m, p, F) for x in b]
        assert None not in ys, "root missing"
        for x, yv in zip(b, ys):
            assert F.pw(yv, D) == (x % p, 0)
        if inst(F, ys) != (0, 0):
            return False
    return True


def evalpoly(F, u, ys):
    s = (0, 0)
    for k, c in u.items():
        t = (c % F.p, 0)
        for j, a in enumerate(k):
            t = F.mul(t, F.pw(ys[j], a))
        s = F.add(s, t)
    return s


def horner(F, co, x):
    s = (0, 0)
    for c in co:
        s = F.add(F.mul(s, x), (c % F.p, 0))
    return s


stat = {"zero ok": 0, "zero WRONG": 0, "nonzero ok": 0, "nonzero WRONG": 0}
CASES = [(2, (2, 3)), (2, (2, 3, 5)), (3, (2, 5)), (4, (3,)), (4, (2, 7)), (6, (2,)), (6, (3,)), (8, (5,)), (12, (2,)), (5, (2, 3)), (16, (3,)), (2, (6, 35, 143)), (3, (2, 3, 5)), (9, (2,)), (15, (2,)), (24, (2,))]
for D, b in CASES:
    for trial in range(4):
        h = {tuple(rnd.randrange(D) for _ in b): rnd.randint(1, 9) * rnd.choice((-1, 1)) for _ in range(4)}
        co = charpoly(h, D, b)
        stat["zero ok" if test(D, b, lambda F, ys: horner(F, co, evalpoly(F, h, ys))) else "zero WRONG"] += 1
        co2 = co[:]
        co2[rnd.randrange(1, len(co2))] += rnd.choice((-1, 1))   # value +-h^j, not zero
        stat["nonzero ok" if not test(D, b, lambda F, ys: horner(F, co2, evalpoly(F, h, ys))) else "nonzero WRONG"] += 1
for N in (50, 200, 1000, 5000):
    stat["nonzero ok" if not test(2, (2,), lambda F, ys: F.pw(F.add(ys[0], (F.p - 1, 0)), N)) else "nonzero WRONG"] += 1
    a, c = 1, 0
    for _ in range(N):
        a, c = a + 2 * c, a + c
    stat["nonzero ok" if not test(2, (2,), lambda F, ys: F.add(F.pw(F.add(ys[0], (1, 0)), N), (-2 * a % F.p, 0))) else "nonzero WRONG"] += 1
    stat["zero ok" if test(2, (2,), lambda F, ys: F.add(F.pw(F.add(ys[0], (1, 0)), N), F.add((-a % F.p, 0), F.mul((-c % F.p, 0), ys[0])))) else "zero WRONG"] += 1


def pf(x):
    o, d = [], 2
    while d * d <= x:
        while x % d == 0:
            o.append(d)
            x //= d
        d += 1
    if x > 1:
        o.append(x)
    return o


for k in (3, 5, 7, 9):     # sum (-1)^i binom(k,i) sqrt(n+i): sums of square roots that nearly cancel (about n^(1/2-k))
    n = 10 ** 6 + 3
    fac = []
    for i in range(k + 1):
        f, s, odd = pf(n + i), 1, []
        for q in sorted(set(f)):
            s *= q ** (f.count(q) // 2)
            if f.count(q) % 2:
                odd.append(q)
        fac.append((s, odd))
    ps = sorted({q for _, o in fac for q in o})

    def inst(F, ys):
        tot = (0, 0)
        for i, (s, o) in enumerate(fac):
            v = ((-1) ** i * comb(k, i) * s % F.p, 0)
            for q in o:
                v = F.mul(v, ys[ps.index(q)])
            tot = F.add(tot, v)
        return tot

    stat["nonzero ok" if not test(2, ps, inst) else "nonzero WRONG"] += 1
print(stat)
