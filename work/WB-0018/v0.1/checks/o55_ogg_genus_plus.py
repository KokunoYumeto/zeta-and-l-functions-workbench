"""Genus of X_0(p)^+ by Riemann-Hurwitz with class numbers, against the vanishing count of o55_ogg_winding.py.
Statement: WB-0018.020.
Run: python -I -B o55_ogg_genus_plus.py
Expected output: o55_ogg_genus_plus_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")


def h(D):
    n = 0
    a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a):
                continue
            c = (b * b - D) // (4 * a)
            if c < a:
                continue
            if c == a and b < 0:
                continue
            if math.gcd(math.gcd(a, abs(b)), c) != 1:
                continue
            n += 1
        a += 1
    return n


def genus_X0p(p):
    r = p % 12
    return {1: (p - 13) // 12, 5: (p - 5) // 12, 7: (p - 7) // 12, 11: (p + 1) // 12}[r]


span = {11: 1, 17: 1, 19: 1, 23: 2, 29: 2, 31: 2, 41: 3, 47: 4, 59: 5, 71: 6,
        37: 1, 43: 2, 53: 3, 61: 3, 67: 3, 73: 3, 79: 5, 83: 6, 89: 6, 97: 4}   # from o55_ogg_winding_out.txt
for p in sorted(span):
    g = genus_X0p(p)
    nu = h(-4 * p) + (h(-p) if p % 4 == 3 else 0)
    gp = (2 * g + 2 - nu) // 4
    assert (2 * g + 2 - nu) % 4 == 0
    print("p = %3d: g = %d, nu = %d, g+ = %d;  g - span(winding) = %d  %s" % (
        p, g, nu, gp, g - span[p], "equal" if gp == g - span[p] else "DIFFERENT"))
