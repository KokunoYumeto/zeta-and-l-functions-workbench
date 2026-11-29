"""Kodaira types at p >= 5 of the eleven rational CM fibres of the S6 family.
Statement: WB-0018.026.
Run: python -I -B cm_fibre_types.py
Expected output: cm_fibre_types_out.txt
Written by Claude Fable 5.2 (Anthropic) at effort max, 28-29 November 2026."""
from fractions import Fraction

CM = {-3: 0, -4: 1728, -7: -3375, -8: 8000, -11: -32768, -12: 54000, -16: 287496, -19: -884736, -27: -12288000,
      -28: 16581375, -43: -884736000, -67: -147197952000, -163: -262537412640768000}


def fac(n):
    n = abs(n)
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def v(q, p):
    q = Fraction(q)
    if q == 0:
        return 10 ** 9
    k, a, b = 0, q.numerator, q.denominator
    while a % p == 0:
        a //= p
        k += 1
    while b % p == 0:
        b //= p
        k -= 1
    return k


TYPES = {(0, 0, 0): "good"}


def kodaira(v4, v6, vD):
    if vD == 0:
        return "good"
    if v4 == 0:
        return "I%d" % vD
    if vD == 6 + (vD - 6) and v4 == 2 and v6 == 3 and vD > 6:
        return "I%d*" % (vD - 6)
    table = {2: "II", 3: "III", 4: "IV", 6: "I0*", 8: "IV*", 9: "III*", 10: "II*"}
    return table.get(vD, "?")


for d, j in CM.items():
    t = Fraction(j, 1728)
    if t in (0, 1):
        print("d = %4d  j = %d: the singular fibre of the family itself (%s)" % (d, j, "IV*, E6" if t == 0 else "III, SU(2)"))
        continue
    c4, c6, D = 36 * t ** 3 * (t - 1), -216 * t ** 4 * (t - 1) ** 2, 27 * t ** 8 * (t - 1) ** 3
    primes = sorted(p for p in set(fac(j)) | set(fac(j - 1728)) if p >= 5)
    out = []
    for p in primes:
        v4, v6, vD = v(c4, p), v(c6, p), v(D, p)
        k = min(v4 // 4, v6 // 6, vD // 12) if min(v4, v6, vD) >= 0 else -((-min(v4 / 4, v6 / 6, vD / 12)).__ceil__())
        v4, v6, vD = v4 - 4 * k, v6 - 6 * k, vD - 12 * k
        meets = "j=0 (x%d)" % v(j, p) if v(j, p) > 0 else "j=1728 (x%d)" % v(j - 1728, p)
        out.append("%d: %s [%s]" % (p, kodaira(v4, v6, vD), meets))
    print("d = %4d  j = %-20d j = %s%s   j-1728 = %s%s" % (d, j, "-" if j < 0 else "", fac(j), "-" if j - 1728 < 0 else "", fac(j - 1728)))
    print("          bad primes >= 5: " + ("; ".join(out) if out else "none"))
