"""Own check (fork 2 = session 78d702d1, Claude Opus 5.5 at effort max, 30 Nov 2026) for "Early heat collisions and phase labels in
the circular unitary ensemble, after Ben Arous and Bourgade" (E_ALPA_05_CUE). mpmath and numpy.
(1) E(n) = det(I - K_n) for the sine kernel, n = 1..8, by Gauss-Legendre quadrature (Nystrom) at 60 digits with two node counts;
    A_adj = 1 - 2 sum (-1)^(n+1) E(n) against the printed enclosure;
(2) theorem A on explicit real-rooted polynomials times an exponential (the expansion of the collision time and place);
(3) the two-angle example; the comparison with the Lehmer-pair bound (series);
(4) simulation of Haar U(N): adjacent agreement of the labels for several offsets and r, the sign mean, and 8 A_N / delta_N^2
    for small N by following the roots of the heat-evolved polynomial.
usage: python -I -B fork2_cue_heat_check.py"""
import math

import mpmath as mp
import numpy as np

mp.mp.dps = 60


def gauss_legendre(n):
    xs, ws = [], []
    for i in range(1, n + 1):
        x = mp.cos(mp.pi * (i - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2))
        for _ in range(100):
            p0, p1 = mp.mpf(1), x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < mp.mpf(10) ** (-58):
                break
        xs.append(x)
        ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws


def E(s, rule):
    xs, ws = rule
    n = len(xs)
    t = [(x + 1) / 2 * s for x in xs]
    w = [mp.sqrt(v * s / 2) for v in ws]
    M = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            d = t[i] - t[j]
            k = mp.mpf(1) if d == 0 else mp.sin(mp.pi * d) / (mp.pi * d)
            M[i, j] = (1 if i == j else 0) - w[i] * k * w[j]
    return mp.det(M)


vals = {}
for n in (34, 40):
    rule = gauss_legendre(n)
    vals[n] = [E(s, rule) for s in range(1, 9)]
err = max(abs(a - b) for a, b in zip(vals[34], vals[40]))
E_ = vals[40]
A = 1 - 2 * sum((-1) ** (k) * e for k, e in enumerate(E_))
lo, hi = mp.mpf("0.6665466018372107200719020708703"), mp.mpf("0.6665466018372107200719020748216")
print("(1) E(1..4) =", [mp.nstr(e, 20) for e in E_[:4]], "| change of nodes:", mp.nstr(err, 3))
print("    A_adj =", mp.nstr(A, 34), "in the printed interval:", lo < A < hi)
assert lo < A < hi and err < mp.mpf(10) ** (-30)
S6 = 1 - 2 * sum((-1) ** k * e for k, e in enumerate(E_[:6]))
S7 = 1 - 2 * sum((-1) ** k * e for k, e in enumerate(E_[:7]))
print("    sums through 7 and 6:", mp.nstr(S7, 34), mp.nstr(S6, 34))
assert S7 < A < S6

# (2) theorem A: f(z) = ((z-b)^2 - d^2/4) prod (z - xi) e^{c z}
mp.mp.dps = 40


def heat(coeffs, a):
    """e^{a D^2} of a polynomial (coefficients from constant term)"""
    out = list(coeffs)
    cur, fac = list(coeffs), mp.mpf(1)
    k = 1
    while len(cur) > 2:
        cur = [cur[i + 2] * (i + 1) * (i + 2) for i in range(len(cur) - 2)]
        fac *= a / k
        for i, v in enumerate(cur):
            out[i] += fac * v
        k += 1
    return out


def polymul(p, q):
    r = [mp.mpf(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def ev(p, z):
    r = mp.mpf(0)
    for c in reversed(p):
        r = r * z + c
    return r


xi = [mp.mpf(x) for x in ("-7.3", "-4.1", "-2.2", "3.7", "5.9", "9.4")]
for delta in (mp.mpf("0.4"), mp.mpf("0.1"), mp.mpf("0.025")):
    b = mp.mpf("0.3")
    p = [(b * b - delta ** 2 / 4), -2 * b, mp.mpf(1)]
    for x in xi:
        p = polymul(p, [-x, mp.mpf(1)])
    L = sum(1 / (b - x) for x in xi)
    S = sum(1 / (b - x) ** 2 for x in xi)
    kap = delta ** 2 * S
    # double root of heat(p, a): solve p=0, p'=0 by Newton in (a, z)
    a, z = delta ** 2 / 8, b - delta ** 2 / 4 * L
    for _ in range(60):
        q = heat(p, a)
        d1 = [i * c for i, c in enumerate(q)][1:]
        d2 = [i * c for i, c in enumerate(d1)][1:]
        d3 = [i * c for i, c in enumerate(d2)][1:]
        F1, F2 = ev(q, z), ev(d1, z)
        # dF1/da = q'', dF1/dz = q'; dF2/da = q''', dF2/dz = q''
        J = mp.matrix([[ev(d2, z), F2], [ev(d3, z), ev(d2, z)]])
        st = mp.lu_solve(J, mp.matrix([-F1, -F2]))
        a, z = a + st[0], z + st[1]
    r1 = (a / delta ** 2 - mp.mpf(1) / 8 - kap / 32) / kap ** 2
    r2 = (z - (b - 2 * a * L)) / (delta * kap ** mp.mpf("1.5"))
    print("(2) delta = %s: kappa = %s, (a_c/delta^2 - 1/8 - kappa/32)/kappa^2 = %s, (z_c - b + 2 a_c L)/(delta kappa^1.5) = %s" % (
        mp.nstr(delta, 4), mp.nstr(kap, 4), mp.nstr(r1, 6), mp.nstr(r2, 6)))
    assert abs(r1) < 1 and abs(r2) < 1
for d in (mp.mpf("0.2"), mp.mpf("0.02")):
    ac = -mp.log(mp.cos(d / 2))
    assert abs(ac - d ** 2 / 8 - d ** 4 / 192) < d ** 6
    S = 1 / (2 * mp.sin(d / 4) ** 2) - 8 / d ** 2
    assert abs(S - mp.mpf(1) / 6) < d ** 2
g, d2 = mp.mpf("0.37"), mp.mpf("1e-6")
csv = ((1 - 5 * d2 * g / 4) ** (mp.mpf(4) / 5) - 1) / (8 * g)
assert abs(csv + d2 / 8 + d2 ** 2 * g / 64) < d2 ** 3
print("(3) two-angle example and the Lehmer-pair series agree")

# (4) simulation
rng = np.random.default_rng(20261130)


def haar_angles(N):
    z = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))) / math.sqrt(2)
    q, r = np.linalg.qr(z)
    q = q * (np.diag(r) / np.abs(np.diag(r)))
    return np.sort(np.angle(np.linalg.eigvals(q)) % (2 * math.pi))


for N, alpha, r, n in ((40, 0.0, 0.0, 3000), (40, 0.37, 0.6, 3000)):
    agree = tot = plus = 0
    for _ in range(n):
        th = haar_angles(N)
        ph = np.array([np.sum(np.angle(1 - r * np.exp(1j * (x - th)))) for x in th])
        W = np.arange(1, N + 1) - N * th / (2 * math.pi) - alpha - ph / math.pi
        eta = np.sign(np.sin(math.pi * W))
        # next label along the unwrapped angles: W_{i+N} = W_i + N - N = W_i, so eta is periodic in the index
        agree += np.sum(eta == np.roll(eta, -1))
        plus += np.sum(eta == 1)
        tot += N
    print("(4) N = %d, alpha = %.2f, r = %.1f: adjacent agreement %.4f (limit 0.66655), fraction of +1 %.4f" % (N, alpha, r, agree / tot, plus / tot))
    assert abs(agree / tot - 0.66655) < 0.02

mp.mp.dps = 15
ratios = []
for _ in range(60):
    N = 24
    th = haar_angles(N)
    gaps = np.diff(np.concatenate([th, [th[0] + 2 * math.pi]]))
    i = int(np.argmin(gaps))
    delta = gaps[i]
    c = np.poly(np.exp(1j * th))  # coefficients of prod (w - e^{i theta}), highest first
    k = np.arange(N, -1, -1) - N / 2

    def real_count(a):
        w = np.roots(c * np.exp(-a * k * k))
        return int(np.sum(np.abs(np.abs(w) - 1) > 1e-7))
    lo_, hi_ = 0.9 * delta ** 2 / 8, 1.5 * delta ** 2 / 8
    if real_count(hi_) == 0:
        continue
    for _ in range(40):
        mid = (lo_ + hi_) / 2
        if real_count(mid):
            hi_ = mid
        else:
            lo_ = mid
    ratios.append(8 * hi_ / delta ** 2)
print("(4) N = 24: 8 A_N / delta_N^2 over %d samples: min %.4f, median %.4f, max %.4f (lower bound 1)" % (len(ratios), min(ratios), float(np.median(ratios)), max(ratios)))
assert min(ratios) > 0.999
print("all checks passed")
