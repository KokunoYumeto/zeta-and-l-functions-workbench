r"""Test of Proposition 'deterministic evaluation' of E_CXB_08_RIT: circuits in D-th roots of coprime non-perfect powers whose value is a known small integer,
evaluated in (W(F_{p^f})[pi]/(pi^D - p)) / p^(w+2), p the least prime not dividing D, f the order of p modulo D(p-1), with random choices of the roots.
Instances: P(h) + c, P the characteristic polynomial of a random element h of Z[b_j^(1/D)], c a random integer (value c); and (h^k-scaled) near misses P(h)+c with
intermediate values of thousands of digits. Control: radicands 2 and 8 treated as independent (the normalization left out) must give wrong answers for some choices.
fork 2, dd887cb0, Claude Opus 5.5 at effort max, 1 Dec 2026."""
import itertools
import random

rnd = random.Random(20261201)


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


class Ring:
    """(Z/p^k)[t]/(h(t)) [pi]/(pi^D - p): elements are lists of D polynomials in t (lists of length f)"""

    def __init__(s, D, w):
        s.D = D
        p = 2
        while D % p == 0 or not is_prime(p):
            p += 1
        s.p = p
        M, f, x = D * (p - 1), 1, p % max(1, D * (p - 1)) if D * (p - 1) > 1 else 0
        while M > 1 and x != 1:
            x, f = x * p % M, f + 1
        s.f, s.k = f, w + 2
        s.mod = p ** s.k
        s.h = s.irreducible()

    def irreducible(s):
        p, f = s.p, s.f
        if f == 1:
            return [0, 1]
        while True:                                        # random search; the proposition quotes a deterministic algorithm
            h = [rnd.randrange(p) for _ in range(f)] + [1]
            if h[0] and s.irred(h):
                return h

    def irred(s, h):
        p, f = s.p, s.f
        x = [0, 1] + [0] * (f - 2) if f > 1 else [0]

        def mulm(a, b):
            c = [0] * (2 * f - 1)
            for i, u in enumerate(a):
                if u:
                    for j, v in enumerate(b):
                        c[i + j] += u * v
            for i in range(2 * f - 2, f - 1, -1):
                if c[i] % p:
                    q = c[i] % p
                    for j in range(f + 1):
                        c[i - f + j] -= q * h[j]
            return [v % p for v in c[:f]]

        def pw(a, e):
            r = [1] + [0] * (f - 1)
            while e:
                if e & 1:
                    r = mulm(r, a)
                a = mulm(a, a)
                e >>= 1
            return r

        def gcd1(a):                                       # gcd(a, h) = 1 ?
            A, B = [v % p for v in h], [v % p for v in a]
            while True:
                while B and B[-1] == 0:
                    B.pop()
                if not B:
                    return len([v for v in A if v]) > 0 and len(A) == 1
                inv = pow(B[-1], -1, p)
                while len(A) >= len(B):
                    q = A[-1] * inv % p
                    for i in range(len(B)):
                        A[len(A) - len(B) + i] = (A[len(A) - len(B) + i] - q * B[i]) % p
                    while A and A[-1] == 0:
                        A.pop()
                    if not A:
                        break
                A, B = B, A
                if not B:
                    return len(A) == 1
        y = x[:]
        for i in range(1, f + 1):
            y = pw(y, p)
            d = [(u - v) % p for u, v in zip(y, x)]
            if i < f and f % i == 0 and not gcd1(d):
                return False
        return y == x

    def tmul(s, a, b, m):
        f = s.f
        c = [0] * (2 * f - 1)
        for i, u in enumerate(a):
            if u:
                for j, v in enumerate(b):
                    c[i + j] += u * v
        for i in range(2 * f - 2, f - 1, -1):
            q = c[i]
            if q:
                for j in range(f + 1):
                    c[i - f + j] -= q * s.h[j]
        return [v % m for v in c[:f]]

    def tpow(s, a, e, m):
        r = [1] + [0] * (s.f - 1)
        while e:
            if e & 1:
                r = s.tmul(r, a, m)
            a = s.tmul(a, a, m)
            e >>= 1
        return r

    def tinv(s, a):
        q = s.p ** s.f
        x = s.tpow(a, q - 2, s.p)
        m = s.p
        while m < s.mod:
            m = min(m * m, s.mod)
            y = s.tmul(a, x, m)
            y = [(-v) % m for v in y]
            y[0] = (y[0] + 2) % m
            x = s.tmul(x, y, m)
        return x

    def unit_root(s, u):
        """a random D-th root of the unit u of Z_p in W modulo p^k"""
        q, D, p = s.p ** s.f, s.D, s.p
        target = [u % p] + [0] * (s.f - 1)
        roots = [list(e) for e in itertools.product(range(p), repeat=s.f) if s.tpow(list(e), D, p) == target]
        assert len(roots) == D, (D, p, s.f, len(roots))
        x = rnd.choice(roots)
        m = p
        while m < s.mod:
            m = min(m * m, s.mod)
            fx = s.tpow(x, D, m)
            fx[0] = (fx[0] - u) % m
            der = [D * v % m for v in s.tpow(x, D - 1, m)]
            step = s.tmul(fx, s.tinv(der), m)
            x = [(a - b) % m for a, b in zip(x, step)]
        return x

    def root(s, b):
        v = 0
        while b % s.p == 0:
            b //= s.p
            v += 1
        x = s.unit_root(b)
        e = s.zero()
        c, r = v // s.D, v % s.D
        e[r] = [w * s.p ** c % s.mod for w in x]
        return e

    def zero(s):
        return [[0] * s.f for _ in range(s.D)]

    def const(s, c):
        e = s.zero()
        e[0][0] = c % s.mod
        return e

    def add(s, a, b):
        return [[(x + y) % s.mod for x, y in zip(u, v)] for u, v in zip(a, b)]

    def mul(s, a, b):
        D = s.D
        c = s.zero()
        for i in range(D):
            if any(a[i]):
                for j in range(D):
                    if any(b[j]):
                        t = s.tmul(a[i], b[j], s.mod)
                        if i + j >= D:
                            t = [v * s.p % s.mod for v in t]
                        k = (i + j) % D
                        c[k] = [(x + y) % s.mod for x, y in zip(c[k], t)]
        return c

    def pw(s, a, e):
        r = s.const(1)
        while e:
            if e & 1:
                r = s.mul(r, a)
            a = s.mul(a, a)
            e >>= 1
        return r

    def integer(s, e):
        assert not any(any(u) for u in e[1:]) and not any(e[0][1:]), "not in Z/p^k"
        v = e[0][0]
        return v if v < s.mod / 2 else v - s.mod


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
            w[tuple(k)] = w.get(tuple(k), 0) + c
    return w


def charpoly(h, D, b):
    r = len(b)
    basis = list(itertools.product(range(D), repeat=r))
    n, ix = len(basis), {t: i for i, t in enumerate(basis)}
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
        co.append(-t // k)
    return co


ok = bad = 0
for D, b in [(2, (2, 3)), (2, (2, 3, 5)), (2, (6, 35)), (3, (2, 5)), (4, (3,)), (4, (2, 7)), (6, (2,)), (6, (5,)), (8, (3,)), (12, (5,)), (5, (2, 3)), (1, (7,))]:
    for trial in range(3):
        w = 20
        R = Ring(D, w)
        ys = [R.root(x) for x in b]
        for x, y in zip(b, ys):
            assert R.pw(y, D) == R.const(x)
        h = {tuple(rnd.randrange(D) for _ in b): rnd.randint(1, 9) * rnd.choice((-1, 1)) for _ in range(4)}
        co = charpoly(h, D, b)
        H = R.zero()
        for k, c in h.items():
            t = R.const(c)
            for j, a in enumerate(k):
                t = R.mul(t, R.pw(ys[j], a))
            H = R.add(H, t)
        c = rnd.randint(-10 ** 6, 10 ** 6)
        s = R.zero()
        for q in co:
            s = R.add(R.mul(s, H), R.const(q))
        s = R.mul(s, R.pw(R.add(H, R.const(3)), 5000))         # still zero; intermediate values of thousands of digits
        s = R.add(s, R.const(c))
        if R.integer(s) == c:
            ok += 1
        else:
            bad += 1
            print("WRONG", D, b, c, R.integer(s))
    print(D, b, "p =", R.p, "f =", R.f, "rank", R.f * D, flush=True)
print("known values: right", ok, "wrong", bad)
wrong = 0
for trial in range(40):                                        # control: sqrt(2) sqrt(8) - 4 = 0 with independent choices of the roots of 2 and 8
    R = Ring(2, 20)
    v = R.add(R.mul(R.root(2), R.root(8)), R.const(-4))
    wrong += v != R.zero()
print("control without normalization: wrong in", wrong, "of 40")
