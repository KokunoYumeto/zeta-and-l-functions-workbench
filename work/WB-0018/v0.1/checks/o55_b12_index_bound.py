"""Index of the found pair in E(Q)/tors for the 132 curves from the Voutier-Yabuta height bound and Hermite's bound; saturation at 3, 5, 7 and at every prime up to the index bound.
Statement: WB-0018.004.
Run: python -I -B o55_b12_index_bound.py
Expected output: o55_b12_index_bound_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import json
import math
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_ec as E  # noqa: E402
import o55_lambda_rule as LR  # noqa: E402

L2 = math.log(2)


def c_of(a):
    r16, r64 = a % 16, a % 64
    odd = r16 in (1, 5, 7, 9, 13, 15)
    mid = r64 in (20, 36) or r16 in (2, 3, 6, 8, 10, 11, 12, 14)
    low = r64 in (4, 52)
    if a > 0:
        return 0.5 * L2 if odd else (0.25 * L2 if mid else (-0.125 * L2 if low else None))
    return 9 / 16 * L2 if odd else (5 / 16 * L2 if mid else (-1 / 16 * L2 if low else None))


def functional(A, P, Q, q, ell, n):
    """(alpha, beta) for (n/ell) P, (n/ell) Q in the cyclic E(F_q)[ell], or None if not cyclic-usable."""
    Pb = (P[0].numerator * pow(P[0].denominator, -1, q) % q, P[1].numerator * pow(P[1].denominator, -1, q) % q)
    Qb = (Q[0].numerator * pow(Q[0].denominator, -1, q) % q, Q[1].numerator * pow(Q[1].denominator, -1, q) % q)
    a1 = LR.mul_q(A % q, 0, n // ell, Pb, q)
    b1 = LR.mul_q(A % q, 0, n // ell, Qb, q)
    G = a1 if a1 is not None else b1
    if G is None:
        return (0, 0)
    def dlog(R):
        if R is None:
            return 0
        X = None
        for j in range(ell):
            if X == R:
                return j
            X = LR.add_q(A % q, 0, X, G, q)
        raise ValueError("not in <G>")
    return (dlog(a1), dlog(b1))


def rank_mod(vs, ell):
    rows = [list(v) for v in vs if any(x % ell for x in v)]
    if not rows:
        return 0
    r0 = rows[0]
    for v in rows[1:]:
        if (r0[0] * v[1] - r0[1] * v[0]) % ell:
            return 2
    return 1


def main():
    data = json.load(open(os.path.join(HERE, "o55_rank2_lattices.json"), encoding="utf-8"))
    out = []
    need = 0
    worst = (0, None)
    for rec in data:
        D = rec["D"]
        a = -D
        c = c_of(a)
        assert c is not None
        m0 = 2 * (math.log(abs(a)) / 16 + c)
        k2 = 4 * rec["reg"] / (3 * m0 * m0)
        kmax = math.isqrt(int(math.floor(k2)))
        row = {"D": D, "reg": rec["reg"], "m0": m0, "kmax2": k2, "kmax": kmax, "sat": {}}
        if k2 > worst[0]:
            worst = (k2, D)
        P = (Fr(rec["P"][0]), Fr(rec["P"][1]))
        Q = (Fr(rec["Q"][0]), Fr(rec["Q"][1]))
        assert P[1] ** 2 == P[0] ** 3 - D * P[0] and Q[1] ** 2 == Q[0] ** 3 - D * Q[0]
        ells = [3, 5, 7] + [l for l in E.primes_upto(max(kmax, 2)).tolist() if l >= 11]   # 3, 5, 7 as well
        if [l for l in ells if l >= 11]:
            need += 1
        for ell in ells:
            vs = []
            for q in E.primes_upto(200000).tolist():
                if q < 5 or (2 * D) % q == 0 or any(z.denominator % q == 0 for z in (P[0], P[1], Q[0], Q[1])):
                    continue
                n = q + 1 - E.ap_brute((0, 0, 0, -D % q, 0), q) if q < 30000 else None
                if n is None or n % ell or (n // ell) % ell == 0:
                    continue
                vs.append(functional(-D, P, Q, q, ell, n))
                if rank_mod(vs, ell) == 2:
                    break
            row["sat"][ell] = rank_mod(vs, ell) == 2
        out.append(row)
    json.dump(out, open(os.path.join(HERE, "o55_b12_index_bound.json"), "w", encoding="utf-8"), indent=1)
    ks = sorted(r["kmax"] for r in out)
    print("132 curves: k_max^2 = 4 Reg/(3 m0^2): max %.2f (D = %d); k_max distribution:" % worst, {k: ks.count(k) for k in sorted(set(ks))})
    print("curves needing saturation at a prime 11 <= l <= k_max: %d" % need)
    bad = [(r["D"], r["sat"]) for r in out if not all(r["sat"].values())]
    print("all of them saturated:", not bad, bad[:10])
    print("m0 range: %.4f .. %.4f" % (min(r["m0"] for r in out), max(r["m0"] for r in out)))


if __name__ == "__main__":
    main()
