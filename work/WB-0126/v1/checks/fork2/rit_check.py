r"""Own check of the modular rules behind NEG_NIGHT C051 and C052 (fork 2, Claude Opus 5.5 at effort max, 1 December 2026); the run's programs are not read.
C052: for a prime p with gcd(d, p(p-1)) = 1 for every root degree d, real odd roots are simulated by the unique d-th roots in F_p: every true identity must hold mod p.
C051: for flat nonnegative radicals with D = 2^e m, p = 2 mod m, p = -1 mod 2^(e+1): choose D-th roots of the coprime bases in F_(p^2).
Known identities (Ramanujan and others) must give 0 for every such p; perturbed ones must give nonzero for almost all p. usage: python -I -B rit_check.py"""
import random
import sys
from math import gcd

sys.stdout.reconfigure(encoding="utf-8")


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


def odd_primes(m, bits, k, seed):
    rnd, out = random.Random(seed), []
    while len(out) < k:
        p = rnd.getrandbits(bits) | 1
        if gcd(m, p * (p - 1)) == 1 and is_prime(p):
            out.append(p)
    return out


def root(x, d, p):
    """the unique d-th root in F_p, gcd(d, p-1) = 1"""
    return pow(x, pow(d, -1, p - 1), p)


def inv(x, p):
    return pow(x, -1, p)


def tests(p):
    c3, c5 = (lambda x: root(x % p, 3, p)), (lambda x: root(x % p, 5, p))
    q = lambda a, b: a * inv(b, p) % p
    yield "cbrt(cbrt 2 - 1) = cbrt(1/9) - cbrt(2/9) + cbrt(4/9)", c3(c3(2) - 1) - (c3(q(1, 9)) - c3(q(2, 9)) + c3(q(4, 9)))
    yield "9 (cbrt 28 - 3) = (cbrt 98 - cbrt 28 - 1)^2 (Ramanujan, squared)", 9 * (c3(28) - 3) - (c3(98) - c3(28) - 1) ** 2
    yield "cbrt(5th(32/5) - 5th(27/5)) = 5th(1/25) + 5th(3/25) - 5th(9/25) (Ramanujan)", c3(c5(q(32, 5)) - c5(q(27, 5))) - (c5(q(1, 25)) + c5(q(3, 25)) - c5(q(9, 25)))
    yield "cbrt(-8) = -2", c3(-8) + 2
    yield "cbrt(7 + x) with x = cbrt(0): cbrt 7 cbrt 49 = 7", c3(7 + c3(0)) * c3(49) - 7
    yield "15th root of 2 to the 5th = cbrt 2", pow(root(2, 15, p), 5, p) - c3(2)
    yield "cbrt(54) - 3 cbrt 2 = 0", c3(54) - 3 * c3(2)


def false_tests(p):
    c3 = lambda x: root(x % p, 3, p)
    yield "cbrt(cbrt 2 - 1) = cbrt(1/9) - cbrt(2/9) + cbrt(5/9) (false)", c3(c3(2) - 1) - (c3(inv(9, p)) - c3(2 * inv(9, p)) + c3(5 * inv(9, p)))
    yield "cbrt 2 + cbrt 3 = cbrt 18 (false)", c3(2) + c3(3) - c3(18)
    yield "cbrt(cbrt 28 - 3) = (cbrt 98 - cbrt 28 - 1)/3 (false: a square root stands there)", 3 * c3(c3(28) - 3) - (c3(98) - c3(28) - 1)


# F_(p^2) = F_p[i], p = 3 mod 4
def mul(a, b, p):
    return ((a[0] * b[0] - a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)


def powq(a, n, p):
    r = (1, 0)
    while n:
        if n & 1:
            r = mul(r, a, p)
        a, n = mul(a, a, p), n >> 1
    return r


def sqrtq(a, p, rnd):
    """square root in F_(p^2) (Tonelli-Shanks)"""
    if a == (0, 0):
        return a
    n = p * p - 1
    assert powq(a, n // 2, p) == (1, 0), "not a square"
    s, t = 0, n
    while t % 2 == 0:
        s, t = s + 1, t // 2
    while True:
        z = (rnd.randrange(p), rnd.randrange(p))
        if z != (0, 0) and powq(z, n // 2, p) != (1, 0):
            break
    c, x, b, m = powq(z, t, p), powq(a, (t + 1) // 2, p), powq(a, t, p), s
    while b != (1, 0):
        k, y = 0, b
        while y != (1, 0):
            y, k = mul(y, y, p), k + 1
        d = c
        for _ in range(m - k - 1):
            d = mul(d, d, p)
        x, c = mul(x, d, p), mul(d, d, p)
        b, m = mul(b, c, p), k
    assert mul(x, x, p) == a
    return x


def flat(p, bases, D, rnd):
    """D-th roots of pairwise coprime non-perfect-power bases in F_(p^2): the odd part by exponent, then e square roots with any signs"""
    e, m = 0, D
    while m % 2 == 0:
        e, m = e + 1, m // 2
    out = {}
    for b in bases:
        u = (root(b, m, p), 0) if m > 1 else (b % p, 0)
        for _ in range(e):
            u = sqrtq(u, p, rnd)
            if rnd.random() < 0.5:
                u = ((-u[0]) % p, (-u[1]) % p)
        assert powq(u, D, p) == (b % p, 0)
        out[b] = u
    return out


def main():
    P = odd_primes(15, 200, 40, 1)
    ok = {}
    for p in P:
        for name, v in tests(p):
            ok.setdefault(name, []).append(v % p == 0)
    for name, r in ok.items():
        print("%-75s %s" % (name, "holds for all %d primes" % len(r) if all(r) else "FAILS for %d" % r.count(False)))
    bad = {}
    for p in P:
        for name, v in false_tests(p):
            bad.setdefault(name, []).append(v % p != 0)
    for name, r in bad.items():
        print("%-75s nonzero for %d of %d" % (name, sum(r), len(r)))
    # flat radicals of even degree: D = 24, bases 2, 3, 5; identities among 2^(1/a) 3^(1/b) ...
    D, rnd = 24, random.Random(7)
    cnt, zero, non = 0, 0, 0
    while cnt < 25:
        p = random.Random(1000 + cnt * 17 + zero * 3 + non).getrandbits(160)
        p -= p % (16 * 3)
        p += 47                      # 47 = -1 mod 16, 47 = 2 mod 3
        while not (is_prime(p) and p % 16 == 15 and p % 3 == 2):
            p += 48
        B = flat(p, (2, 3, 5), D, rnd)
        r = lambda b, k: powq(B[b], k, p)      # b^(k/24)
        s2, s3, s5 = r(2, 12), r(3, 12), r(5, 12)          # square roots
        s6 = mul(s2, s3, p)
        a = ((s2[0] + s3[0]) % p, (s2[1] + s3[1]) % p)
        lhs = mul(a, a, p)
        rhs = ((5 + 2 * s6[0]) % p, 2 * s6[1] % p)
        assert lhs == rhs                               # (sqrt 2 + sqrt 3)^2 = 5 + 2 sqrt 6
        t = mul(powq(r(2, 3), 8, p), (1, 0), p)          # (2^(1/8))^8 = 2
        assert t == (2, 0)
        # a nonzero value: sqrt 2 + sqrt 3 - sqrt 5 - 8^(1/24)
        v = [(s2[k] + s3[k] - s5[k] - r(2, 3)[k]) % p for k in (0, 1)]
        non += v != [0, 0]
        cnt += 1
    print("flat radicals of degree 24 over 2, 3, 5 with random signs: identities hold for %d primes; a nonzero expression is nonzero for %d" % (cnt, non))


main()
