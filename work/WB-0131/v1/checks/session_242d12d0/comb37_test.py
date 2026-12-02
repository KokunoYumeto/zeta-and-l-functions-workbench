"""Degree two without an Euler product: f = f_a + theta f_b, the two newforms of weight 2 and level 37 (37a: sign -1, 37b: sign +1), theta = 0.7, dual f~ = -f_a + theta f_b; N = 37, alpha = 1.
On the line xi_a is i times real and xi_b real, so a zero of xi = xi_a + theta xi_b on the line would be a common zero: the zeros are off the line.  Their window packet is compared with the defect of the cutoff.
Fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026."""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
src = open("dedekind_test.py", encoding="utf-8").read().split("\nif __name__")[0]
exec(compile(src, "ded", "exec"))
TH = 0.7


def ap_curve(coef, M):
    a1, a2, a3, a4, a6 = coef
    sieve = np.ones(M + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, int(M ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    ap = {}
    for p in np.nonzero(sieve)[0]:
        p = int(p)
        x = np.arange(p, dtype=np.int64)
        if p == 2:
            n = 0
            for xx in range(2):
                for yy in range(2):
                    if (yy * yy + a1 * xx * yy + a3 * yy - xx ** 3 - a2 * xx * xx - a4 * xx - a6) % 2 == 0:
                        n += 1
            ap[p] = p - n
            continue
        # y^2 + (a1 x + a3) y = f(x): discriminant D = (a1 x + a3)^2 + 4 f(x)
        fx = ((x * x % p) * x + a2 * (x * x % p) + a4 * x + a6) % p
        D = ((a1 * x + a3) ** 2 + 4 * fx) % p
        qr = np.zeros(p, dtype=np.int8) - 1
        qr[(x * x) % p] = 1
        qr[0] = 0
        ap[p] = -int(qr[D].sum())
    return ap


def an(ap, N, M):
    a = np.zeros(M + 1)
    a[1] = 1
    spf = np.zeros(M + 1, dtype=int)
    for i in range(2, M + 1):
        if spf[i] == 0:
            spf[i::i] = np.where(spf[i::i] == 0, i, spf[i::i])
    for n in range(2, M + 1):
        p = spf[n]
        m, pk = n, 1
        while m % p == 0:
            m //= p
            pk *= p
        if m > 1:
            a[n] = a[pk] * a[m]
        else:
            if pk == p:
                a[n] = ap[p]
            else:
                a[n] = ap[p] * a[pk // p] - (p * a[pk // (p * p)] if N % p else 0)
    return a


def make_xi(a, N):
    """completed function of sum a(n) n^(-s) (normalized, a(n) already divided by sqrt n), times e^{pi |tau|/2}: integral along a ray"""
    q = 2 * np.pi / np.sqrt(N)
    cache = {}

    def grid(lo):
        if lo in cache:
            return cache[lo]
        cphi = min(1.0, 14.0 / (lo + 14))
        phi = np.arccos(cphi)
        x = np.arange(-4.5, 4.5, 0.002)
        y = np.exp(x) * np.exp(1j * phi)
        G = np.zeros(len(x), dtype=complex)
        for n in range(1, len(a)):
            z = q * n * y
            m = z.real < 45
            if not m.any():
                break
            G[m] += a[n] * z[m] ** 0.5 * np.exp(-z[m])
        cache[lo] = (x, phi, G)
        return cache[lo]

    def xi(s):
        # s complex with Im s >= 0
        t = s.imag
        x, phi, G = grid(5.0 * np.floor(max(t, 0) / 5.0))
        return (G * np.exp(s * x)).sum() * 0.002 * np.exp(1j * phi * s.real - phi * t + np.pi * t / 2)
    return xi


M = 24000
A = an(ap_curve((0, 0, 1, -1, 0), M), 37, M) / np.sqrt(np.maximum(np.arange(M + 1), 1))
Bc = an(ap_curve((0, 1, 1, -23, -50), M), 37, M) / np.sqrt(np.maximum(np.arange(M + 1), 1))
print("37a", [round(A[n] * np.sqrt(n)) for n in range(1, 14)], "37b", [round(Bc[n] * np.sqrt(n)) for n in range(1, 14)])
a = A + TH * Bc
xi = make_xi(a, 37)
print("check: xi_a, xi_b at 1/2+5i:", make_xi(A, 37)(0.5 + 5j), make_xi(Bc, 37)(0.5 + 5j))


def newton(s):
    for _ in range(50):
        h = 1e-5
        v = xi(s)
        d = (xi(s + h) - xi(s - h)) / (2 * h)
        st = v / d
        if abs(st) > 0.3:
            st *= 0.3 / abs(st)
        s -= st
        if s.imag < -0.5:
            return None
        if abs(st) < 1e-9:
            return s
    return None


def all_zeros(T):
    found = []
    for t0 in np.arange(0.0, T + 1.0, 0.45):
        for b in (-3.4, -2.6, -1.9, -1.3, -0.8, -0.3, 0.1, 0.5, 0.9, 1.3, 1.8, 2.3, 2.9, 3.6, 4.4):
            s = newton(complex(b, t0))
            if s is not None and -0.2 <= s.imag <= T and abs(s.real - 0.5) < 5 and not any(abs(s - w) < 1e-5 for w in found):
                found.append(s)
    return sorted(found, key=lambda z: z.imag)


def count(T, lo=-5.0, hi=6.0, b=0.01):
    def seg(p, q_):
        n = int(abs(q_ - p) * 25) + 20
        pts = [p + (q_ - p) * k / n for k in range(n + 1)]
        v = np.array([xi(z) for z in pts])
        # xi is normalized by e^{pi t/2}: a positive factor, no effect on the argument
        return np.angle(v[1:] / v[:-1]).sum()
    P = [complex(lo, b), complex(hi, b), complex(hi, T), complex(lo, T), complex(lo, b)]
    return sum(seg(P[k], P[k + 1]) for k in range(4)) / (2 * np.pi)


h = 1 / 1500.0
for Lam in [float(x) for x in sys.argv[1:]] or [20.0]:
    Ts = 2 * np.pi * Lam / np.sqrt(37)
    up = all_zeros(Ts)
    up = [z for z in up if z.imag > 1e-6] + [z for z in up if abs(z.imag) <= 1e-6]
    n_up = sum(1 for z in up if z.imag > 1e-6)
    n_re = len(up) - n_up
    main = Ts / np.pi * np.log(np.sqrt(37) * Ts / (2 * np.pi * np.e))
    print("Lam %g T* %.2f zeros with positive ordinate %d (main term %.2f), real zeros %d; first %s" % (Lam, Ts, n_up, main, n_re, [complex(round(z.real, 4), round(z.imag, 4)) for z in up[:6]]))
    al = [z.real - 0.5 for z in up]
    print("   argument principle, 0.01 < Im < T*: %.3f" % count(Ts))
    print("   |beta - 1/2| from %.4f to %.4f; right %d left %d" % (min(map(abs, al)), max(map(abs, al)), sum(x > 0 for x in al), sum(x < 0 for x in al)))
    zs = []
    for z in up:
        zs.append(complex(z.real - 0.5, z.imag))
        if z.imag > 1e-6:
            zs.append(complex(z.real - 0.5, -z.imag))
    t, E, L, c, lams = cutoff(a, 1, 37, Lam, False, h)
    cen = [up[0].imag, up[2].imag, (up[2].imag + up[3].imag) / 2]
    report("37a + %.1f 37b" % TH, t, E, L, zs, cen, lams, c, h)
    on = [1j * z.imag for z in zs]
    tw = np.arange(-2.0, 20, 0.1)
    d1, d2 = packet(zs, L, tw), packet([complex(1e-6 * (k % 2), z.imag) for k, z in enumerate(zs)], L, tw)
    for g0 in cen:
        gs = np.exp(-(tw - g0) ** 2 / 2)
        print("    at %.3f width 1: packet %.4f, the same ordinates on the line %.4f" % (g0, (gs * d1).sum() * 0.1 / (2 * np.pi), (gs * d2).sum() * 0.1 / (2 * np.pi)))
