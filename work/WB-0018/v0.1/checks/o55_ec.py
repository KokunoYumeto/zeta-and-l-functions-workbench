"""Library: Tate's algorithm (Kodaira symbol, conductor exponent, Tamagawa number, minimal model), point counts a_p, the Dirichlet coefficients a_n, and the functional-equation (theta) test for the root number.
Statement: all.
Run: imported by the other programs
Expected output: -
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def val(n, p):
    if n == 0:
        return 10 ** 9
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def b_invariants(a):
    a1, a2, a3, a4, a6 = a
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -b2 ** 3 + 36 * b2 * b4 - 216 * b6
    disc = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    return b2, b4, b6, b8, c4, c6, disc


def change(a, r, s, t, u=1):
    """[r, s, t, u]: x = u^2 x' + r, y = u^3 y' + u^2 s x' + t (Silverman III.1); returns a' (exact division by u^i)."""
    a1, a2, a3, a4, a6 = a
    a1n = a1 + 2 * s
    a2n = a2 - s * a1 + 3 * r - s * s
    a3n = a3 + r * a1 + 2 * t
    a4n = a4 - s * a3 + 2 * r * a2 - (t + r * s) * a1 + 3 * r * r - 2 * s * t
    a6n = a6 + r * a4 + r * r * a2 + r ** 3 - t * a3 - t * t - r * t * a1
    res = [a1n, a2n, a3n, a4n, a6n]
    for i, k in enumerate((1, 2, 3, 4, 6)):
        q, rem = divmod(res[i], u ** k)
        assert rem == 0
        res[i] = q
    return tuple(res)


def roots_mod(coeffs, p):
    """Roots in F_p of the polynomial with integer coefficients (highest degree first)."""
    out = []
    for x in range(p):
        v = 0
        for c in coeffs:
            v = (v * x + c) % p
        if v == 0:
            out.append(x)
    return out


def tate(a, p):
    """Returns (kodaira, f, c, minimal_model) at the prime p for the integral model a."""
    a = tuple(int(x) for x in a)
    while True:
        b2, b4, b6, b8, c4, c6, disc = b_invariants(a)
        n = val(disc, p)
        if n == 0:
            return "I0", 0, 1, a
        # step 1': move the singular point to (0, 0)
        if p == 2:
            if b2 % 2 == 0:
                r = a[3] % 2
                t = (r * (1 + a[1] + a[3]) + a[4]) % 2
            else:
                r = a[2] % 2
                t = (r + a[3]) % 2
        elif p == 3:
            if b2 % 3 == 0:
                r = (-b6) % 3
            else:
                r = (-b2 * b4) % 3
            t = (a[0] * r + a[2]) % 3
        else:
            if c4 % p == 0:
                r = (-b2 * pow(12, -1, p)) % p
            else:
                r = (-(c6 + b2 * c4) * pow(12 * c4, -1, p)) % p
            t = (-(a[0] * r + a[2]) * pow(2, -1, p)) % p
        a = change(a, r, 0, t)
        b2, b4, b6, b8, c4, c6, disc = b_invariants(a)
        assert a[2] % p == 0 and a[3] % p == 0 and a[4] % p == 0, (a, p)
        if b2 % p != 0:  # multiplicative
            split = len(roots_mod([1, a[0], -a[1]], p)) > 0 if p != 2 else (a[1] % 2 == 0)
            if p == 2:
                # T^2 + a1 T - a2 mod 2 with a1 odd: splits iff a2 even
                split = a[1] % 2 == 0
            c = n if split else (2 if n % 2 == 0 else 1)
            return "I%d" % n, 1, c, a
        if a[4] % (p * p) != 0:
            return "II", n, 1, a
        if b8 % (p ** 3) != 0:
            return "III", n - 1, 2, a
        if b6 % (p ** 3) != 0:
            # T^2 + a3/p T - a6/p^2
            q = [1, (a[2] // p) % p, (-(a[4] // (p * p))) % p]
            c = 3 if len(roots_mod(q, p)) > 0 else 1
            return "IV", n - 2, c, a
        # step 6: p | a1, a2; p^2 | a3, a4; p^3 | a6
        if p == 2:
            s = a[1] % 2
            t = 2 * ((a[4] // 4) % 2)
        else:
            s = (-a[0] * pow(2, -1, p)) % p
            t = (-a[2] * pow(2, -1, p * p)) % (p * p)
        a = change(a, 0, s, t)
        assert a[0] % p == 0 and a[1] % p == 0 and a[2] % (p * p) == 0 and a[3] % (p * p) == 0 and a[4] % (p ** 3) == 0, (a, p)
        P = [1, (a[1] // p) % p, (a[3] // (p * p)) % p, (a[4] // p ** 3) % p]
        rts = roots_mod(P, p)
        # multiplicity structure of the cubic mod p
        def mult(x):
            m = 0
            # derivatives
            c0 = (x ** 3 + P[1] * x * x + P[2] * x + P[3]) % p
            c1 = (3 * x * x + 2 * P[1] * x + P[2]) % p
            c2 = (6 * x + 2 * P[1]) % p
            if c0 == 0:
                m = 1
                if c1 == 0:
                    m = 2
                    if c2 == 0 or p == 2 or p == 3:
                        # check triple root by factoring: (T - x)^3 expansion
                        if (P[1] + 3 * x) % p == 0 and (P[2] - 3 * x * x) % p == 0 and (P[3] + x ** 3) % p == 0:
                            m = 3
            return m
        ms = {x: mult(x) for x in rts}
        if all(v == 1 for v in ms.values()) and _distinct_cubic(P, p):
            return "I0*", n - 4, 1 + len(rts), a
        trip = [x for x in ms if ms[x] == 3]
        if not trip:
            # double root x0: move it to 0 (r = p x0), then the I_m^* loop
            x0 = [x for x in ms if ms[x] == 2][0]
            a = change(a, p * x0, 0, 0)
            m = 1
            mx, my = p * p, p * p
            cc = None
            while True:
                xa2 = a[1] // p
                xa3 = a[2] // my
                xa4 = a[3] // (p * mx)
                xa6 = a[4] // (mx * my)
                # Y^2 + xa3 Y - xa6
                if (xa3 * xa3 + 4 * xa6) % p != 0 if p != 2 else xa3 % 2 != 0:
                    cc = 4 if len(roots_mod([1, xa3 % p, (-xa6) % p], p)) > 0 else 2
                    break
                yr = ((-xa3 * pow(2, -1, p)) % p) if p != 2 else (xa6 % 2)
                a = change(a, 0, 0, my * yr)
                my *= p
                m += 1
                xa2 = a[1] // p
                xa3 = a[2] // my
                xa4 = a[3] // (p * mx)
                xa6 = a[4] // (mx * my)
                # xa2 X^2 + xa4 X + xa6
                if (xa4 * xa4 - 4 * xa2 * xa6) % p != 0 if p != 2 else xa4 % 2 != 0:
                    cc = 4 if len(roots_mod([xa2 % p, xa4 % p, xa6 % p], p)) > 0 else 2
                    break
                xr = ((-xa4 * pow(2 * xa2, -1, p)) % p) if p != 2 else (xa6 % 2)
                a = change(a, mx * xr, 0, 0)
                mx *= p
                m += 1
            return "I%d*" % m, n - m - 4, cc, a
        x0 = trip[0]
        a = change(a, p * x0, 0, 0)
        # Y^2 + a3/p^2 Y - a6/p^4
        y3, y6 = a[2] // (p * p), a[4] // p ** 4
        if (y3 * y3 + 4 * y6) % p != 0 if p != 2 else y3 % 2 != 0:
            c = 3 if len(roots_mod([1, y3 % p, (-y6) % p], p)) > 0 else 1
            return "IV*", n - 6, c, a
        yr = ((-y3 * pow(2, -1, p)) % p) if p != 2 else (y6 % 2)
        a = change(a, 0, 0, p * p * yr)
        if a[3] % p ** 4 != 0:
            return "III*", n - 7, 2, a
        if a[4] % p ** 6 != 0:
            return "II*", n - 8, 1, a
        a = change(a, 0, 0, 0, p)   # non-minimal: scale and restart


def _distinct_cubic(P, p):
    """True if the monic cubic P mod p has three distinct roots in an algebraic closure (discriminant nonzero mod p);
    for p = 2, 3 test squarefreeness by gcd with the derivative over F_p."""
    a, b, c = P[1], P[2], P[3]
    if p > 3:
        d = (a * a * b * b - 4 * b ** 3 - 4 * a ** 3 * c - 27 * c * c + 18 * a * b * c) % p
        return d != 0
    # gcd over F_p of f and f'
    f = [1, a % p, b % p, c % p]
    g = [3 % p, (2 * a) % p, b % p]
    return _poly_gcd_deg(f, g, p) == 0


def _poly_trim(f):
    while f and f[0] == 0:
        f = f[1:]
    return f


def _poly_gcd_deg(f, g, p):
    f, g = _poly_trim(list(f)), _poly_trim(list(g))
    if not g:
        return len(f) - 1
    while g:
        # f mod g
        f = list(f)
        while len(f) >= len(g) and f:
            coef = f[0] * pow(g[0], -1, p) % p
            for i in range(len(g)):
                f[i] = (f[i] - coef * g[i]) % p
            f = _poly_trim(f)
        f, g = g, f
    return len(f) - 1


def minimal_data(a, primes):
    """Conductor exponents, Tamagawa numbers and Kodaira symbols at the given primes."""
    out = {}
    for p in primes:
        k, f, c, _ = tate(a, p)
        out[p] = (k, f, c)
    return out


def ap_brute(a, p):
    a1, a2, a3, a4, a6 = a
    x = np.arange(p, dtype=np.int64)
    # y^2 + (a1 x + a3) y - (x^3 + a2 x^2 + a4 x + a6) = 0: count solutions in y for each x
    if p == 2:
        cnt = 1
        for xx in range(2):
            for yy in range(2):
                if (yy * yy + a1 * xx * yy + a3 * yy - xx ** 3 - a2 * xx * xx - a4 * xx - a6) % 2 == 0:
                    cnt += 1
        return p + 1 - cnt
    B = (a1 * x + a3) % p
    C = (x * x % p * x + a2 * x % p * x + a4 * x + a6) % p
    disc = (B * B + 4 * C) % p
    e = np.full(p, (p - 1) // 2, dtype=np.int64)
    leg = np.ones(p, dtype=np.int64)
    base = disc.copy()
    ee = e.copy()
    res = np.ones(p, dtype=np.int64)
    while ee.any():
        odd = (ee & 1).astype(bool)
        res = np.where(odd, res * base % p, res)
        ee >>= 1
        base = base * base % p
    leg = np.where(disc == 0, 0, np.where(res == 1, 1, -1))
    cnt = 1 + int((1 + leg).sum())
    return p + 1 - cnt


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    s[4::2] = False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if s[i]:
            s[i * i::2 * i] = False
    return np.nonzero(s)[0].astype(np.int64)


def an_list(apfun, bad, nmax, primes=None):
    """a_n for n <= nmax. apfun(p) -> a_p for good p; bad: dict p -> a_p for bad p (0, 1 or -1)."""
    if primes is None:
        primes = primes_upto(nmax)
    A = np.zeros(nmax + 1, dtype=np.float64)
    A[1] = 1.0
    spf = np.zeros(nmax + 1, dtype=np.int64)
    for p in primes.tolist():
        sl = spf[p::p]
        sl[sl == 0] = p
    pp = {}
    for p in primes.tolist():
        if p in bad:
            ap = bad[p]
            v, pk = 1, p
            while pk <= nmax:
                v = v * ap
                pp[pk] = v
                pk *= p
        else:
            ap = apfun(p)
            prev, cur, pk = 1, ap, p
            while pk <= nmax:
                pp[pk] = cur
                prev, cur = cur, ap * cur - p * prev
                pk *= p
    for n in range(2, nmax + 1):
        p = int(spf[n])
        pk = p
        while n % (pk * p) == 0:
            pk *= p
        A[n] = pp[pk] * A[n // pk]
    return A


def theta_test(A, N, ys=(1.13, 1.27)):
    n = np.arange(len(A), dtype=np.float64)
    out = []
    sq = math.sqrt(N)
    for y in ys:
        F = lambda yy: float((A[1:] * np.exp(-2 * math.pi * n[1:] * yy / sq)).sum())
        out.append(F(1.0 / y) / (y * y * F(y)))
    return out


def nterms_needed(N, y=1.27, eps=1e-12):
    """Smallest n with exp(-2 pi n / (y sqrt N)) < eps (the slowest series is F(1/y))."""
    return int(math.log(1 / eps) * y * math.sqrt(N) / (2 * math.pi)) + 10
