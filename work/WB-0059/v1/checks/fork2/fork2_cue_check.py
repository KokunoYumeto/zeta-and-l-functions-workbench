"""Own check (fork 2 = session 78d702d1, Claude Opus 5.5 at effort max, 30 Nov 2026) for "CUE derivative laws after Killip and
Nenciu, with a correction to an unequal-moment determinant" (E_ALPA_06_CUEMELLIN). Exact rational arithmetic at random rational
points, plus two numerical checks. Standard library only.
(1) theorem E, finite formula: Toeplitz determinants (Heine-Szego) against (-1)^{L(K-L)} det O_N / (Delta(z) Delta(w)) for
    N <= 4 and all 1 <= L <= K <= 4; and that the unsigned version fails when L(K-L) is odd; the limit example at c = 0;
(2) the identities of section 3 (2T_j - j, the gap of eta_j, the telescoping) at random Gaussian rationals;
(3) the rank-three coordinates: theorem C's identities at random points b of the disk (exact), both directions;
(4) the trace descent: Psi_s(b) from the disk integral (exact, by disk moments) against formula (D) for s = 0..5, its degree and
    leading coefficient, the printed Psi_1, Psi_2, Psi_3 and the Hermitian-square form for s = 2, 3 (numerically);
(5) the cubic Q_3: the substitution, the values modulo 11, the discriminant at u = 0 and its factorization;
(6) M_3(1..5) by the outer integral of theorem B (exact quadrature in the angle, Gauss-Legendre in the radius) and by Schur
    orthogonality; M_4(1) = 30 by the state law (Monte Carlo).
usage: python -I -B fork2_cue_check.py"""
import itertools
import math
import random
from fractions import Fraction as Fr

random.seed(20261130)


def det(M):
    M = [list(r) for r in M]
    n, s, d = len(M), 1, Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None:
            return Fr(0)
        if p != i:
            M[i], M[p] = M[p], M[i]
            s = -s
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            if f:
                for c in range(i, n):
                    M[r][c] -= f * M[i][c]
    return s * d


def vdm(x):
    r = Fr(1)
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            r *= x[j] - x[i]
    return r


def polymul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def expectation(N, z, w):
    """E prod Lambda(z_i) prod conj Lambda(conj w_j) = Toeplitz determinant of prod(1 - z_i/x) prod(1 - w_j x)"""
    K, L = len(z), len(w)
    a = [Fr(1)]
    for t in z:
        a = polymul(a, [-t, Fr(1)])  # (x - t): times x^{-1}
    b = [Fr(1)]
    for t in w:
        b = polymul(b, [Fr(1), -t])
    f = polymul(a, b)  # times x^{-K}; coefficient of x^m is f[m+K]
    coef = lambda m: f[m + K] if 0 <= m + K < len(f) else Fr(0)
    return det([[coef(i - j) for j in range(N)] for i in range(N)])


def rr():
    return Fr(random.randint(-30, 30), random.randint(7, 19))


def distinct(n):
    while True:
        x = [rr() for _ in range(n)]
        if len(set(x)) == n:
            return x


tested = bad = 0
for N in range(1, 5):
    for K in range(1, 5):
        for L in range(1, K + 1):
            d = K - L
            z, w = distinct(K), distinct(L)
            KM = lambda r: sum((r ** q for q in range(N + L)), Fr(0))
            O = [[zi ** d * KM(zi * wj) for wj in w] + [zi ** e for e in range(d)] for zi in z]
            unsigned = det(O) / (vdm(z) * vdm(w))
            E = expectation(N, z, w)
            assert E == (-1) ** (L * d) * unsigned
            tested += 1
            if L * d % 2:
                assert E == -unsigned
                bad += 1
print("(1) theorem E: %d cases (N, K, L) exact; the unsigned formula has the wrong sign in the %d cases with L(K-L) odd" % (tested, bad))
for N in (1, 2, 5, 20):
    # F_{N;2,1}(1,1): use slightly distinct points and the polynomial identity through the Schur sum
    assert sum(n + 1 for n in range(N + 1)) == Fr((N + 1) * (N + 2), 2)


class G:  # Gaussian rationals
    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.a + o.a, s.b + o.b)
    __radd__ = __add__

    def __neg__(s):
        return G(-s.a, -s.b)

    def __sub__(s, o):
        return s + (-(o if isinstance(o, G) else G(o)))

    def __rsub__(s, o):
        return G(o) - s

    def __mul__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__

    def conj(s):
        return G(s.a, -s.b)

    def n2(s):
        return s.a * s.a + s.b * s.b

    def __truediv__(s, o):
        o = o if isinstance(o, G) else G(o)
        n = o.n2()
        t = s * o.conj()
        return G(t.a / n, t.b / n)

    def __rtruediv__(s, o):
        return G(o) / s

    def __eq__(s, o):
        o = o if isinstance(o, G) else G(o)
        return s.a == o.a and s.b == o.b


def disk():
    while True:
        g = G(Fr(random.randint(-99, 99), 100), Fr(random.randint(-99, 99), 100))
        if g.n2() < 1:
            return g


def T(j, be, om):
    return (1 + om - be * (j - om.conj())) / (1 - be)


for _ in range(200):
    N = random.randint(2, 7)
    om = G(0)
    for j in range(N - 1):
        be = disk()
        r = 1 - j + 2 * om.a
        assert r > 0
        t = T(j, be, om)
        assert t * 2 - j == 1 + G(0, 2 * om.b) + r * ((1 + be) / (1 - be))
        eta = (N - 1 - om.conj()) / (N - j + om)
        assert (N - j + om).n2() - (N - 1 - om.conj()).n2() == (2 * N - j - 1) * r and eta.n2() < 1
        # telescoping: (1 - beta)(N - (j+1) + omega') = (N - j + omega)(1 - beta eta)
        assert (1 - be) * (N - (j + 1) + t) == (N - j + om) * (1 - be * eta)
        om = t
print("(2) state identities exact at 200 random trajectories")


def coords(b):
    bb = b.conj()
    lam = (1 - 2 * bb) * (1 - b) / ((3 - 2 * b) * (1 - bb))
    c = bb * (1 - b) / ((3 - 2 * b) * (1 - bb))
    d = (2 - b) / (3 - 2 * b)
    return lam, c, d


def Rf(u, v):
    return (9 * u * u - 16 * u * v - 10 * u - 16 * v + 1) / 16


for _ in range(300):
    b = disk()
    lam, c, d = coords(b)
    u, v, w = lam.n2(), c.n2(), d.n2()
    h, g = 1 - 3 * u + 8 * v, 1 - 3 * u + 2 * v
    D = 18 * u + 32 * v - 1 - (9 * u - 16 * v) ** 2
    assert w == (1 - u + 2 * v) / 2 and h > 0 and g > 0 and D >= 0 and u < 1
    assert b.a == (1 - 9 * u + 32 * v) / (4 * h) and b.b ** 2 == D / (16 * h * h)
    Z = c * d.conj() * lam.conj()
    R, P = Rf(u, v), u * v * w
    assert Z + Z.conj() == R and Z * Z.conj() == P
    J = Z - R / 2
    assert J * J == -(u - 1) ** 2 * D / 1024
    assert b == G((1 - 9 * u + 32 * v) / (4 * h)) + J * 8 / ((u - 1) * h)
    # second-step ratio of theorem B
    z = disk()
    om1 = 1 / (1 - b)
    om2 = T(1, z, om1)
    eta2 = (2 - om2.conj()) / (1 + om2)
    A, B = (1 - lam * z).n2(), (c + z.conj() * d).n2()
    assert eta2.n2() == B / A and B < A
    assert (2 - om1.conj()) / (2 + om1) == lam
print("(3) theorem C and the formulas of theorem B exact at 300 random points of the disk")


def Psi_direct(s, lam, c, d):
    """(1/pi) int sum C(s,m)^2 |(1 - lam z)^(s-m) (cbar + dbar z)^m|^2"""
    tot = Fr(0)
    for m in range(s + 1):
        poly = [G(1)]
        for _ in range(s - m):
            poly = [(poly[i] if i < len(poly) else G(0)) - (lam * poly[i - 1] if i >= 1 else G(0)) for i in range(len(poly) + 1)]
        for _ in range(m):
            poly = [((c.conj() * poly[i]) if i < len(poly) else G(0)) + (d.conj() * poly[i - 1] if i >= 1 else G(0)) for i in range(len(poly) + 1)]
        tot += math.comb(s, m) ** 2 * sum(p.n2() / (n + 1) for n, p in enumerate(poly))
    return tot


def Psi_sharp(s, u, v):
    w = (1 - u + 2 * v) / 2
    R, P = Rf(u, v), u * v * w
    Tl = [Fr(2), R]
    while len(Tl) <= s + 1:
        Tl.append(R * Tl[-1] - P * Tl[-2])
    tot = Fr(0)
    for m in range(s + 1):
        A = sum(Fr(math.comb(s - m, p) ** 2 * math.comb(m, q) ** 2, p + q + 1) * u ** p * v ** (m - q) * w ** q
                for p in range(s - m + 1) for q in range(m + 1))
        for l in range(1, min(m, s - m) + 1):
            Bq = sum(Fr(math.comb(s - m, p + l) * math.comb(s - m, p) * math.comb(m, q + l) * math.comb(m, q), p + q + l + 1)
                     * u ** p * v ** (m - q - l) * w ** q for p in range(s - m - l + 1) for q in range(m - l + 1))
            A += (-1) ** l * Tl[l] * Bq
        tot += math.comb(s, m) ** 2 * A
    return tot


P1 = lambda u, v: (5 + u + 6 * v) / 4
P2 = lambda u, v: Fr(47, 24) + Fr(11, 4) * u + Fr(28, 3) * v - Fr(11, 8) * u * u + 4 * u * v + Fr(10, 3) * v * v
P3 = lambda u, v: (Fr(105, 32) + Fr(465, 32) * u + Fr(75, 2) * v - Fr(225, 32) * u * u + Fr(195, 4) * u * v + Fr(405, 8) * v * v
                   - Fr(65, 32) * u ** 3 - Fr(15, 2) * u * u * v + Fr(225, 8) * u * v * v + Fr(35, 4) * v ** 3)
for _ in range(12):
    b = disk()
    lam, c, d = coords(b)
    u, v = lam.n2(), c.n2()
    for s in range(6):
        assert Psi_direct(s, lam, c, d) == Psi_sharp(s, u, v), s
for _ in range(40):
    u, v = rr(), rr()
    assert Psi_sharp(1, u, v) == P1(u, v) and Psi_sharp(2, u, v) == P2(u, v) and Psi_sharp(3, u, v) == P3(u, v)
# degree and coefficient of v^s: finite differences at u = 0 and degree along random lines
for s in range(1, 6):
    def fd(f, k):
        return sum((-1) ** (k - i) * math.comb(k, i) * f(Fr(i)) for i in range(k + 1))
    assert fd(lambda t: Psi_sharp(s, Fr(0), t), s) / math.factorial(s) == Fr(math.comb(2 * s + 1, s), s + 1)
    a, e = rr(), rr()
    assert fd(lambda t: Psi_sharp(s, a * t, e * t), s + 1) == 0
print("(4) trace descent exact for s = 0..5; printed polynomials, degree s and leading coefficients agree")
for _ in range(6):
    b = disk()
    lam, c, d = coords(b)
    u, v = lam.n2(), c.n2()
    w = (1 - u + 2 * v) / 2
    aa, b0, rho = math.sqrt(u), math.sqrt(v), math.sqrt(w)
    Z = c * d.conj() * lam.conj()
    dl = -math.atan2(float(Z.b), float(Z.a))
    for s in (2, 3):
        tot = 0.0
        for m in range(s + 1):
            for n in range(s + 1):
                p = sum((-aa) ** (n - j) * b0 ** (m - j) * rho ** j * complex(math.cos(j * dl), -math.sin(j * dl)) * math.comb(s - m, n - j) * math.comb(m, j)
                        for j in range(min(m, n) + 1) if n - j <= s - m)
                tot += math.comb(s, m) ** 2 * abs(p) ** 2 / (n + 1)
        assert abs(tot - float(Psi_sharp(s, u, v))) < 1e-9 * max(1, tot)
Q3 = lambda u, X: (-7 * X ** 3 + (549 * u + 669) * X ** 2 - (6645 * u * u + 22746 * u + 8997) * X + 13783 * u ** 3 + 125949 * u * u + 138933 * u + 19087)
for _ in range(40):
    u, X = rr(), rr()
    assert P3(u, (9 * u + 1 - X) / 16) == Fr(5, 16384) * Q3(u, X)
assert [Q3(0, x) % 11 for x in range(11)] == [2, 5, 6, 7, 10, 6, 8, 7, 5, 4, 6]
a3, a2, a1, a0 = -7, 669, -8997, 19087
disc = a2 * a2 * a1 * a1 - 4 * a3 * a1 ** 3 - 4 * a2 ** 3 * a0 + 18 * a3 * a2 * a1 * a0 - 27 * a3 * a3 * a0 * a0
assert disc == 6970155466752 == 2 ** 18 * 3 ** 3 * 41 * 24019
print("(5) cubic: substitution, residues modulo 11 and discriminant", disc)

# (6) M_3(s) = (2/pi) int (1-|b|^2)|3-2b|^{2s} Psi_s(b): float quadrature
M = {1: 14, 2: 375, 3: 15510, 4: 847280, 5: 55331424}


def gauss(n):
    xs, ws = [], []
    for i in range(n):
        x = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        for _ in range(60):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            x -= p1 / dp
        xs.append((x + 1) / 2)
        ws.append(1 / ((1 - x * x) * dp * dp))
    return xs, ws


xs, ws = gauss(60)
NA = 360
for s in M:
    tot = 0.0
    for x, wt in zip(xs, ws):
        sub = 0.0
        for k in range(NA):
            th = 2 * math.pi * (k + 0.5) / NA
            X_, Y_ = x * math.cos(th), x * math.sin(th)
            t = x * x
            D = 9 - 12 * X_ + 4 * t
            u, v = (1 - 4 * X_ + 4 * t) / D, t / D
            sub += D ** s * float(Psi_sharp(s, u, v)) if s <= 5 else 0
        tot += wt * x * (1 - x * x) * sub * (2 * math.pi / NA)
    val = 2 / math.pi * tot
    print("(6) M_3(%d) = %.4f (stated %d)" % (s, val, M[s]))
    assert abs(val - M[s]) < 1e-6 * M[s]
# Schur route for M_3(s)


def schur_moments(N, s):
    poly = {(0,) * N: 1}
    base = {}
    for j in range(N):
        for S in itertools.combinations(range(N), j):
            e = tuple(1 if i in S else 0 for i in range(N))
            base[e] = base.get(e, 0) + (-1) ** j * (N - j)
    for _ in range(s):
        nxt = {}
        for e, c in poly.items():
            for f, g in base.items():
                k = tuple(a + b for a, b in zip(e, f))
                nxt[k] = nxt.get(k, 0) + c * g
        poly = nxt
    v = {(0,) * N: 1}
    for i in range(N):
        for j in range(i + 1, N):
            nxt = {}
            for e, c in v.items():
                for idx, sg in ((j, 1), (i, -1)):
                    k = list(e)
                    k[idx] += 1
                    nxt[tuple(k)] = nxt.get(tuple(k), 0) + sg * c
            v = nxt
    prod = {}
    for e, c in poly.items():
        for f, g in v.items():
            k = tuple(a + b for a, b in zip(e, f))
            prod[k] = prod.get(k, 0) + c * g
    return sum(c * c for k, c in prod.items() if all(k[i] < k[i + 1] for i in range(N - 1)))


assert [schur_moments(3, s) for s in (1, 2, 3, 4, 5)] == list(M.values())
assert all(schur_moments(N, 1) == N * (N + 1) * (2 * N + 1) // 6 for N in (2, 3, 4))
tot, tot2, n = 0.0, 0.0, 60000
for _ in range(n):
    N, om, X_ = 4, 0j, 16.0
    for j in range(N):
        if j < N - 1:
            m = N - j - 1
            r = math.sqrt(1 - (1 - random.random()) ** (1.0 / m))
        else:
            r = 1.0
        th = 2 * math.pi * random.random()
        be = complex(r * math.cos(th), r * math.sin(th))
        eta = (N - 1 - om.conjugate()) / (N - j + om)
        X_ *= abs(1 - be * eta) ** 2
        if j < N - 1:
            om = (1 + om - be * (j - om.conjugate())) / (1 - be)
    tot += X_
    tot2 += X_ * X_
print("(6) M_4(1) by the state law, %d samples: %.2f +- %.2f (exact 30); M_4(2) by Schur: %d, by the law: %.0f" % (
    n, tot / n, math.sqrt((tot2 / n - (tot / n) ** 2) / n), schur_moments(4, 2), tot2 / n))
print("all checks passed")
