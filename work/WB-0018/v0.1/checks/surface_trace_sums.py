"""The point-count identity of Proposition 9.1 on the four surfaces of Proposition 11.1 and on the universal curve
with a point of order 6 (Remark 9.2).

For a rational elliptic surface over F_p, the sum over t in P^1(F_p) of a_t is -p times the trace of Frobenius on the
Mordell-Weil lattice. This program sums over t in F_p only, so the fibre at infinity is apart: a_infinity = (6/p) for
the S6 surface (type I_1), 0 for the other three (additive), and +1 or -1 for the surface with a point of order 6
(type I_2). Expected sums over t in F_p:
  S6 family   y^2 = x^3 - (3/4)t^3(t-1)x + (1/4)t^4(t-1)^2   lattice Z R            : -p - (6/p)
  cubic row   Y^2 = X^3 + 16 t^2(t-1)^2                      lattice Z[omega]P      : -2p if p = 1 mod 3, 0 if p = 2 mod 3
  quartic row y^2 = x^3 - t(t-1)x                            lattice Z[i]Q          : -2p if p = 1 mod 4, 0 if p = 3 mod 4
  j-line row  Y^2 = X^3 - 1728 j^2 (j-1728)^3                lattice Z[omega]U      : -2p if p = 1 mod 3, 0 if p = 2 mod 3
  order 6     y^2 + (1-c)xy - (c+c^2)y = x^3 - (c+c^2)x^2    rank 0                 : -a_infinity = +1 or -1
Statement: WB-0018.023.
Run: python -I -B surface_trace_sums.py
Expected output: surface_trace_sums_out.txt
Written by Claude Fable 5.2 (Anthropic) at effort max, 29 November 2026."""
import numpy as np


def primes(lo, hi):
    return [p for p in range(lo, hi) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def chi_table(p):
    t = -np.ones(p, dtype=np.int64)
    t[(np.arange(p, dtype=np.int64) ** 2) % p] = 1
    t[0] = 0
    return t


def trace_sum(p, cubic_of):
    """sum over t in F_p of -sum_x chi(f_t(x)), f_t the right side y^2 = f_t(x) (or the discriminant in y)."""
    chi = chi_table(p)
    x = np.arange(p, dtype=np.int64)
    tot = 0
    for t in range(p):
        tot -= int(chi[cubic_of(t, x, p)].sum())
    return tot


inv = lambda a, p: pow(a, -1, p)


def s6(t, x, p):
    A = (-3 * inv(4, p) * pow(t, 3, p) * (t - 1)) % p
    B = (inv(4, p) * pow(t, 4, p) * (t - 1) ** 2) % p
    return (x * x % p * x + A * x + B) % p


def cubic(t, x, p):
    return (x * x % p * x + 16 * t * t * (t - 1) ** 2) % p


def quartic(t, x, p):
    return (x * x % p * x - t * (t - 1) * x) % p


def jline(t, x, p):
    return (x * x % p * x - 1728 * t * t % p * pow(t - 1728, 3, p)) % p


def level6(c, x, p):
    b = (c + c * c) % p
    # y^2 + ((1-c)x - b) y = x^3 - b x^2 : discriminant in y
    lin = ((1 - c) * x - b) % p
    return (lin * lin + 4 * (x * x % p * x - b * x % p * x)) % p


leg = lambda a, p: 0 if a % p == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)

print("p   | S6: sum, predicted -p-(6/p) | cubic: sum, pred | quartic: sum, pred | j-line: sum, pred | level 6: sum")
ok = {"S6": 0, "cubic": 0, "quartic": 0, "jline": 0}
n = 0
lvl6 = []
for p in primes(7, 200):
    n += 1
    a = trace_sum(p, s6)
    pa = -p - leg(6, p)
    b = trace_sum(p, cubic)
    pb = -2 * p if p % 3 == 1 else 0
    c = trace_sum(p, quartic)
    pc = -2 * p if p % 4 == 1 else 0
    d = trace_sum(p, jline)
    pd = -2 * p if p % 3 == 1 else 0
    e = trace_sum(p, level6)
    lvl6.append(e)
    ok["S6"] += a == pa
    ok["cubic"] += b == pb
    ok["quartic"] += c == pc
    ok["jline"] += d == pd
    print("%3d | %5d %5d %s | %5d %5d %s | %5d %5d %s | %5d %5d %s | %3d" % (
        p, a, pa, "ok" if a == pa else "NO", b, pb, "ok" if b == pb else "NO", c, pc, "ok" if c == pc else "NO",
        d, pd, "ok" if d == pd else "NO", e))
print("primes tested:", n, "| agreements:", ok)
print("level 6 sums (rank 0: bounded, no term in p):", sorted(set(lvl6)))
