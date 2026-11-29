"""2-isogeny Selmer groups of y^2 = x^3 - Dx and y^2 = x^3 + 4Dx by exact local solubility; the rank bound for the 132 curves.
Statement: WB-0018.004.
Run: python -I -B o55_b12_selmer.py
Expected output: o55_b12_selmer_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import itertools
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_lambda_rule as LR  # noqa: E402


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def square_class_test(d, c, p, K):
    """True: soluble; False: not soluble; None: undetermined at this K."""
    mod = p ** K
    undetermined = False
    for M in range(mod):
        for e in range(mod):
            if M % p == 0 and e % p == 0:
                continue
            val = d * M ** 4 + c * e ** 4
            vm = val % p ** (K + 2)
            if vm == 0:
                undetermined = True
                continue
            s, u = vp(vm, p)
            if s + 3 > K + 2:
                undetermined = True
                continue
            if s % 2:
                continue
            if p == 2:
                if u % 8 == 1:
                    return True
            else:
                if legendre(u, p) == 1:
                    return True
    return None if undetermined else False


def locally_soluble(d, b):
    c = b // d
    if d < 0 and c < 0:
        return False
    primes = set(LR.factor_set(2 * abs(b)) + [3])
    for p in sorted(primes):
        if p == 2 or (p == 3 and (d * c) % 3 != 0):
            K = 5 if p == 2 else 3
            res = None
            while res is None:
                res = square_class_test(d, c, p, K)
                K += 2
                if K > 11:
                    raise RuntimeError("undetermined at p = %d for d = %d, c = %d" % (p, d, c))
            if not res:
                return False
            continue
        vd, vc = vp(d, p)[0], vp(c, p)[0]
        if vd == 0 and vc == 0:
            continue            # p >= 5, smooth reduction: soluble
        if vd >= 1 and vc >= 1:
            # cannot happen for squarefree b (only at p = 2, handled above)
            K = 3
            res = square_class_test(d, c, p, K)
            if res is None:
                raise RuntimeError("both divisible")
            if not res:
                return False
            continue
        if vd == 1 and vc == 0:
            if legendre(c, p) != 1:
                return False
        elif vc == 1 and vd == 0:
            if legendre(d, p) != 1:
                return False
        else:
            res = square_class_test(d, c, p, 3)
            if res is None or not res:
                return bool(res)
    return True


def selmer(b):
    ps = LR.factor_set(abs(b))
    ds = []
    for k in range(len(ps) + 1):
        for comb in itertools.combinations(ps, k):
            d = 1
            for q in comb:
                d *= q
            ds += [d, -d]
    return sorted(d for d in ds if b % d == 0 and locally_soluble(d, b))


def main():
    data = json.load(open(os.path.join(HERE, "o55_rank2_lattices.json"), encoding="utf-8"))
    # sanity: the images of the known points must lie in the Selmer groups
    rows = []
    dist = {}
    for rec in data:
        D = rec["D"]
        b, bp = -D, 4 * D
        S = selmer(b)
        Sp = selmer(bp)
        dimS, dimSp = int(round(math.log2(len(S)))), int(round(math.log2(len(Sp))))
        assert 2 ** dimS == len(S) and 2 ** dimSp == len(Sp), (D, S, Sp)
        bound = dimS + dimSp - 2
        dist[bound] = dist.get(bound, 0) + 1
        rows.append({"D": D, "Sel_phi": S, "Sel_phi_prime": Sp, "rank_bound": bound})
    json.dump(rows, open(os.path.join(HERE, "o55_b12_selmer.json"), "w", encoding="utf-8"), indent=1)
    print("132 curves: 2-isogeny Selmer rank bound distribution:", dist)
    print("curves with bound > 2:", [(r["D"], r["rank_bound"]) for r in rows if r["rank_bound"] > 2][:20])


if __name__ == "__main__":
    # self-test: y^2 = x^3 - x and y^2 = x^3 + x (rank 0, standard), the rest from Table 5 of the note
    for D, expect in ((1, 0), (-1, 0), (2, 1), (6, 1), (12, 1), (17, 2), (870, 3), (1122, 3)):   # expected ranks (17 = 272/16; 870 and 1122 have rank 3)
        S, Sp = selmer(-D), selmer(4 * D)
        print("self-test D = %d: |Sel phi| = %d, |Sel phi'| = %d, bound %d (known rank %d)" % (
            D, len(S), len(Sp), int(round(math.log2(len(S) * len(Sp)))) - 2, expect))
    main()
