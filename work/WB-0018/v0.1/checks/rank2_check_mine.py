"""Second check of the 132 rank-two curves, taking only the two points per curve from o55_rank2_lattices.json: the points lie on the curves; canonical heights by exact x-only duplication; L''(E,1)/2 from the values on the critical line (critical_line_sign.py); the period in closed form; the Birch-Swinnerton-Dyer quotient; saturation at 3, 5, 7 by reduction; the lattice shapes against the invariant measure on the whole fundamental domain. In its printout 'the first computation's' values are those of o55_rank2_lattices.py.
Statement: WB-0018.004, WB-0018.005.
Run: python -I -B rank2_check_mine.py 7
Expected output: rank2_check_mine_out.txt and rank2_check_mine.tsv
Written by Claude Fable 5.2 (Anthropic) at effort max, 28-29 November 2026."""
import contextlib
import io
import json
import math
import os
import runpy
import sys
from fractions import Fraction as F

import gmpy2
import numpy as np
from gmpy2 import mpz

sys.set_int_max_str_digits(0)
here = os.path.dirname(os.path.abspath(__file__))
ND = int(sys.argv[1]) if len(sys.argv) > 1 else 7
LOG2 = math.log(2)


def add(D, P, Q):
    """Addition on y^2 = x^3 - Dx over Q; None is the origin."""
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2:
        if y1 + y2 == 0:
            return None
        lam = (3 * x1 * x1 - D) / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, -lam * x3 - (y1 - lam * x1))


def biglog(m):
    bl = int(m.bit_length())
    if bl <= 1000:
        return math.log(int(m))
    return math.log(int(m >> (bl - 1000))) + (bl - 1000) * LOG2


def heights(D, x, nd):
    """4^(-n) log H(x(2^n P)) for n = nd-1 and nd; x(2P) = (x^2 + D)^2 / (4 x (x^2 - D))."""
    p, q = mpz(x.numerator), mpz(x.denominator)
    out = []
    for n in range(1, nd + 1):
        p2, q2 = p * p, q * q
        s = p2 + D * q2
        num = s * s
        den = 4 * p * q * (p2 - D * q2)
        g = gmpy2.gcd(num, den)
        p, q = num // g, den // g
        if q < 0:
            p, q = -p, -q
        if n >= nd - 1:
            out.append(biglog(max(abs(p), q)) / 4.0 ** n)
    return out


def reduce_form(a, b, c):
    """Gauss reduction of a x^2 + 2 b x y + c y^2; returns tau = (-b + i sqrt(ac - b^2))/a in the fundamental domain."""
    for _ in range(500):
        if a > c:
            a, c, b = c, a, -b
        k = round(b / a)
        if k == 0:
            break
        c = c - 2 * k * b + k * k * a
        b = b - k * a
    return complex(-b / a, math.sqrt(a * c - b * b) / a), a, c


# ---------- arithmetic modulo a prime l, for the saturation sieve ----------
def madd(D, l, P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2:
        if (y1 + y2) % l == 0:
            return None
        lam = (3 * x1 * x1 - D) * pow(2 * y1, -1, l) % l
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, l) % l
    x3 = (lam * lam - x1 - x2) % l
    return (x3, (-lam * x3 - (y1 - lam * x1)) % l)


def mmul(D, l, k, P):
    R = None
    while k:
        if k & 1:
            R = madd(D, l, R, P)
        P = madd(D, l, P, P)
        k >>= 1
    return R


def count(D, l):
    n = l + 1
    h = (l - 1) // 2
    for x in range(l):
        v = (x * x * x - D * x) % l
        if v:
            n += 1 if pow(v, h, l) == 1 else -1
    return n


def small_primes(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\0\0"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


PR = [l for l in small_primes(1500) if l > 3]


def saturated(D, P, Q, p):
    """True if every class a P + b Q (not both 0 mod p) is certified not to be p times a rational point."""
    classes = [(1, b) for b in range(p)] + [(0, 1)]
    left = set(classes)
    used = 0
    for l in PR:
        if (2 * D) % l == 0:
            continue
        if any(z.denominator % l == 0 for z in (P[0], P[1], Q[0], Q[1])):
            continue
        n = count(D, l)
        if n % p:
            continue
        Pl = tuple(int(z.numerator) * pow(int(z.denominator), -1, l) % l for z in P)
        Ql = tuple(int(z.numerator) * pow(int(z.denominator), -1, l) % l for z in Q)
        WP, WQ = mmul(D, l, n // p, Pl), mmul(D, l, n // p, Ql)
        used += 1
        for (a, b) in list(left):
            R = madd(D, l, mmul(D, l, a, WP) if a else None, mmul(D, l, b, WQ) if b else None)
            if R is not None:
                left.discard((a, b))
        if not left:
            return True, used, []
    return False, used, sorted(left)


# ---------- my L-side: critical_line_sign.py, unchanged ----------
argv0 = sys.argv
sys.argv = ["critical_line_sign.py", "700", "1400"]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(os.path.join(here, "critical_line_sign.py"), run_name="__main__")
sys.argv = argv0
Dv, iz, rich, Om, odd = g["Dv"], g["iz"], g["rich"], g["Om"], g["odd"]
mine = {int(Dv[iz[q]]): (float(rich[q]), float(Om[iz[q]]), int(odd[iz[q]])) for q in range(len(iz))}
print("my list of curves with root number +1 and L(E,1) = 0: %d" % len(mine), flush=True)

recs = json.load(open(os.path.join(here, "o55_rank2_lattices.json")))
print("the first computation's list: %d; same set of D: %s" % (len(recs), sorted(mine) == sorted(r["D"] for r in recs)), flush=True)

rows = []
for r in recs:
    D = r["D"]
    P = (F(r["P"][0]), F(r["P"][1]))
    Q = (F(r["Q"][0]), F(r["Q"][1]))
    assert P[1] ** 2 == P[0] ** 3 - D * P[0] and Q[1] ** 2 == Q[0] ** 3 - D * Q[0], "point not on the curve, D = %d" % D
    S = add(D, P, Q)
    Dm = add(D, P, (Q[0], -Q[1]))
    hP, hQ, hS, hD = (heights(D, X[0], ND) for X in (P, Q, S, Dm))
    a, c = hP[-1], hQ[-1]
    b = (hS[-1] - hD[-1]) / 4
    defect = hS[-1] + hD[-1] - 2 * a - 2 * c
    step = max(abs(h[-1] - h[-2]) for h in (hP, hQ, hS, hD))
    reg = a * c - b * b
    tau, la, lc = reduce_form(a, b, c)
    tau = complex(abs(tau.real), tau.imag)
    L2, om, nodd = mine[D]
    c2 = 1 if D % 4 == 3 else 2
    prodc = c2 * 2 ** nodd
    quo = L2 * 4 / (om * prodc * reg)
    sat = {p: saturated(D, P, Q, p) for p in (3, 5, 7)}
    rows.append(dict(D=D, hP=a, hQ=c, pair=b, reg=reg, defect=defect, step=step, tau=tau, L2=L2, om=om, prodc=prodc,
                     quo=quo, sat=sat, a_reg=r["reg"], a_L2=r["L2half"], a_om=r["Omega"], a_prodc=r["prod_c"],
                     a_tau=complex(abs(r["tau"][0]), r["tau"][1])))
    print("%6d  reg %10.5f (first %10.5f)  L''/2 %9.5f (first %9.5f)  quotient %.5f  defect %+.1e  sat3,5,7 %s" % (
        D, reg, r["reg"], L2, r["L2half"], quo, defect, "".join("Y" if sat[p][0] else "n" for p in (3, 5, 7))), flush=True)

with open(os.path.join(here, "rank2_check_mine.tsv"), "w", encoding="utf-8") as f:
    f.write("D\thP\thQ\tpair\treg_mine\treg_first\tL2half_mine\tL2half_first\tOmega_mine\tOmega_first\tprod_c\tquotient_mine\t"
            "parallelogram_defect\tlast_step\tre_tau\tim_tau\tsat3\tsat5\tsat7\n")
    for w in rows:
        f.write("%d\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.9f\t%.9f\t%d\t%.6f\t%.2e\t%.2e\t%.4f\t%.4f\t%s\t%s\t%s\n" % (
            w["D"], w["hP"], w["hQ"], w["pair"], w["reg"], w["a_reg"], w["L2"], w["a_L2"], w["om"], w["a_om"], w["prodc"],
            w["quo"], w["defect"], w["step"], w["tau"].real, w["tau"].imag, w["sat"][3][0], w["sat"][5][0], w["sat"][7][0]))

n = len(rows)
quo = np.array([w["quo"] for w in rows])
print("\nSUMMARY (%d curves, %d doublings)" % (n, ND))
print("points on the curve: all (exact).  prod c_p equal to the first computation's on %d of %d" % (
    sum(w["prodc"] == w["a_prodc"] for w in rows), n))
print("heights: largest parallelogram defect %.2e; largest change in the last doubling %.2e" % (
    max(abs(w["defect"]) for w in rows), max(w["step"] for w in rows)))
print("regulator mine against the first computation's: largest relative difference %.2e" % max(abs(w["reg"] / w["a_reg"] - 1) for w in rows))
print("L''(E,1)/2 mine against the first computation's: largest relative difference %.2e" % max(abs(w["L2"] / w["a_L2"] - 1) for w in rows))
print("Omega mine against the first computation's: largest relative difference %.2e" % max(abs(w["om"] / w["a_om"] - 1) for w in rows))
print("quotient (L''/2) 4 / (Omega prod c Reg), all inputs mine: min %.6f  median %.6f  max %.6f;  |q - 1| < 1e-3 on %d of %d" % (
    quo.min(), np.median(quo), quo.max(), int((np.abs(quo - 1) < 1e-3).sum()), n))
for p in (3, 5, 7):
    bad = [(w["D"], w["sat"][p][2]) for w in rows if not w["sat"][p][0]]
    print("saturated at %d: %d of %d%s" % (p, n - len(bad), n, ("; NOT certified: %s" % bad[:6]) if bad else ""))
print("tau mine against the first computation's (folded): largest difference %.2e" % max(abs(w["tau"] - w["a_tau"]) for w in rows))

T = np.array([w["tau"] for w in rows])
rho = complex(0.5, math.sqrt(3) / 2)
rng = np.random.default_rng(11)
M = 4_000_000
xs = rng.uniform(0, 0.5, M)
ys = 1 / rng.uniform(0, 2 / math.sqrt(3), M)          # density dy / y^2 on y >= sqrt(3)/2
keep = xs ** 2 + ys ** 2 >= 1
Sm = xs[keep] + 1j * ys[keep]
print("\nshapes against the invariant measure on the whole fundamental domain (%d samples kept):" % len(Sm))
for name, cpt in (("hexagonal point", rho), ("square point i", 1j)):
    for rad in (0.05, 0.1, 0.2, 0.3):
        obs = int((np.abs(T - cpt) < rad).sum())
        ex = float((np.abs(Sm - cpt) < rad).mean()) * n
        # Poisson tail P(X >= obs)
        tail = 1.0 - sum(math.exp(-ex) * ex ** k / math.factorial(k) for k in range(obs))
        print("  within %.2f of the %-16s observed %3d, expected %5.2f   P(at least that many) = %.3f" % (rad, name, obs, ex, tail))
print("  Im tau quartiles observed %s; invariant measure 25/50/75%% = %s" % (
    np.percentile(T.imag, [0, 25, 50, 75, 100]).round(3).tolist(), np.percentile(Sm.imag, [25, 50, 75]).round(3).tolist()))
for cut in (1.5, 2.0, 3.0):
    print("  Im tau > %.1f: observed %d, expected %.1f" % (cut, int((T.imag > cut).sum()), float((Sm.imag > cut).mean()) * n))
