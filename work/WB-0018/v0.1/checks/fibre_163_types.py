"""The fibre at discriminant -163: c4, c6, Delta, j, types and Tamagawa numbers at p >= 5.
Statement: WB-0018.026.
Run: python -I -B fibre_163_types.py
Expected output: fibre_163_types_out.txt
Written by Claude Fable 5.2 (Anthropic) at effort max, 28-29 November 2026."""
from fractions import Fraction
import mpmath as mp

A = -75065352465446420
B = 7916029533155605844266842
c4 = -48 * A
c6 = -216 * (1 + 4 * B)
D = -64 * A ** 3 - 27 * (1 + 4 * B) ** 2
assert c4 ** 3 - c6 ** 2 == 1728 * D


def fac(n):
    n = abs(n)
    f = {}
    p = 2
    while p * p <= n and p < 10 ** 6:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def val(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


j = Fraction(c4 ** 3, D)
print("c4 =", c4, " c6 =", c6)
print("Delta =", D, "=", "-" if D < 0 else "+", fac(D))
print("j =", j, " equals -640320^3:", j == -640320 ** 3)
print("j        = -(", fac(640320), ")^3")
print("j - 1728 =", "-" if j - 1728 < 0 else "+", fac(int(j - 1728)))
for p in sorted(fac(D)):
    v4, v6, vD = val(c4, p), val(c6, p), val(D, p)
    if (v4 >= 1, v6 >= 2, vD) == (True, True, 3):
        typ, cp = "III", 2
    elif vD == 6 and v4 >= 2 and v6 >= 3:
        a, b = (-27 * (c4 // p ** 2)) % p, (-54 * (c6 // p ** 3)) % p
        r = sum(1 for T in range(p) if (T ** 3 + a * T + b) % p == 0)
        typ, cp = "I0*", 1 + r
    else:
        typ, cp = "?", None
    print("  p = %3d: v(c4), v(c6), v(Delta) = %d, %d, %d  type %s  Tamagawa number %s   v_p(j - 1728) = %d  v_p(j) = %d" % (
        p, v4, v6, vD, typ, cp, val(int(j - 1728), p), val(int(j), p) if int(j) % p == 0 else 0))
for p in (5, 23, 29):
    print("  p = %3d: v_p(j) = %d, v_p(Delta) = %d (good reduction)" % (p, val(int(j), p), val(D, p) if D % p == 0 else 0))
mp.mp.dps = 60
x = mp.e ** (mp.pi * mp.sqrt(163))
print("exp(pi sqrt 163) =", mp.nstr(x, 40))
print("640320^3 + 744 - exp(pi sqrt 163) =", mp.nstr(640320 ** 3 + 744 - x, 12), "   196884 exp(-pi sqrt 163) =", mp.nstr(196884 / x, 12))
