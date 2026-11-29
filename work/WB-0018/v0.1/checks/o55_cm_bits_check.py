"""The quartic residue character of 3 at primes 1 mod 12 against traces of y^2 = x^3 - 3x and y^2 = x^3 - x.
Statement: WB-0018.024.
Run: python -I -B o55_cm_bits_check.py
Expected output: o55_cm_bits_check_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import math
import os
import sys

import mpmath

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o55_ec as E  # noqa: E402

mpmath.mp.dps = 40
r = mpmath.mpf(3) / 4
r = r ** (mpmath.mpf(1) / 4)
a = (1 / r + 2 * r) / 2
b = (1 / r - 2 * r) / (2j)
f = lambda X: 3 * X ** 4 - 6 * X ** 2 - 1
print("(1) |3a^4-6a^2-1| = %s, |3b^4-6b^2-1| = %s" % (mpmath.nstr(abs(f(a)), 5), mpmath.nstr(abs(f(b)), 5)))
print("    a - (1+sqrt3)/(sqrt2*3^(1/4)) = %s" % mpmath.nstr(a - (1 + mpmath.sqrt(3)) / (mpmath.sqrt(2) * mpmath.mpf(3) ** 0.25), 5))

ok_ratio = ok_form = tot = 0
for p in E.primes_upto(20000).tolist():
    if p % 12 != 1:
        continue
    tot += 1
    s = pow(3, (p - 1) // 4, p)
    s = 1 if s == 1 else (-1 if s == p - 1 else None)
    assert s is not None
    a1 = E.ap_brute((0, 0, 0, -1, 0), p) if p < 3000 else None
    if a1 is not None:
        a3 = E.ap_brute((0, 0, 0, -3, 0), p)
        ok_ratio += int(a3 == s * a1)
    # p = A^2 + B^2, B even
    A = next(x for x in range(1, math.isqrt(p) + 1, 2) if math.isqrt(p - x * x) ** 2 == p - x * x)
    B = math.isqrt(p - A * A)
    form = (-1) ** ((p - 1) // 4) * (1 if B % 3 == 0 else -1)
    assert (A % 3 == 0) != (B % 3 == 0)
    ok_form += int(form == s)
n_ratio = sum(1 for p in E.primes_upto(3000).tolist() if p % 12 == 1)
print("(2) p = 1 mod 12, p < 3000: a_p(x^3-3x) = (3/p)_4 a_p(x^3-x) in %d of %d" % (ok_ratio, n_ratio))
print("    p = 1 mod 12, p < 20000: closed form for (3/p)_4 right in %d of %d" % (ok_form, tot))
