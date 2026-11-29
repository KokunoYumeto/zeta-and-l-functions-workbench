"""For x^3 + y^3 = D: at split primes p = pi conj(pi), c = (D/pi)_3, the number of cube roots of D mod p minus 1 equals c + conj(c) (weight 0, the coefficient of zeta_{Q(D^(1/3))}/zeta) and a_p = -(conj(c) pi + c conj(pi)) (weight 1); at inert primes both are 0; by point counts for 5 <= p < 700 and a list of D.
Statement: WB-0018.024.
Run: python -I -B weight0_weight1_same_character.py
Expected output: weight0_weight1_same_character_out.txt
Written by Claude Fable 5.2 (Anthropic) at effort max, 28-29 November 2026."""
import numpy as np


def primes(lo, hi):
    return [p for p in range(lo, hi) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def mul(u, v):  # (a + b w)(c + d w), w^2 = -1 - w
    a, b = u
    c, d = v
    return (a * c - b * d, a * d + b * c - b * d)


W = (0, 1)
tested = ok0 = ok1 = 0
inert = inert_ok = 0
for p in primes(5, 700):
    x = np.arange(p, dtype=np.int64)
    cubes = x * x % p * x % p
    n3 = np.bincount(cubes, minlength=p)                      # number of cube roots of each residue
    for D in (2, 3, 5, 6, 7, 10, 12, 30, 870):
        if D % p == 0:
            continue
        aff = int((n3 * n3[(D - x) % p]).sum())               # affine points of x^3 + y^3 = D
        inf = 3 if p % 3 == 1 else 1
        ap = p + 1 - (aff + inf)
        roots = int(n3[D % p])
        if p % 3 == 2:
            inert += 1
            inert_ok += (ap == 0 and roots - 1 == 0)
            continue
        pi = None
        for b in range(-60, 61, 3):
            for a in range(-61, 62):
                if a % 3 == 2 and a * a - a * b + b * b == p:
                    pi = (a, b)
                    break
            if pi:
                break
        a, b = pi
        r = (-a * pow(b, -1, p)) % p                           # omega mod pi
        assert (r * r + r + 1) % p == 0
        cval = pow(D, (p - 1) // 3, p)
        k = {1: 0, r: 1, r * r % p: 2}[cval]                   # c = omega^k
        cbar = [(1, 0), mul(W, W), W][k]                       # omega^(-k)
        A, B = mul(cbar, pi)
        tested += 1
        ok0 += (roots - 1 == (2 if k == 0 else -1))
        ok1 += (ap == -(2 * A - B))
print("split primes x D tested:", tested, "| weight 0 agrees:", ok0, "| weight 1 agrees:", ok1)
print("inert primes x D tested:", inert, "| both coefficients 0:", inert_ok)
