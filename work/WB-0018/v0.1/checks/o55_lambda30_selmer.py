"""The psi-Selmer group of x^3 + y^3 = D by exact local solubility of the plane cubics t U^3 - t^2 V^3 + 8D W^3 = 0, and the image of the 3-isogenous curve's points.
Statement: WB-0018.013, WB-0018.014.
Run: python -I -B o55_lambda30_selmer.py 870
Expected output: o55_lambda30_selmer_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import itertools
import json
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_lambda_rule as LR  # noqa: E402


def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def cube_free(n):
    s = -1 if n < 0 else 1
    n = abs(n)
    out = 1
    for p in LR.factor_set(n):
        v, _ = vp(n, p)
        out *= p ** (v % 3)
    return s * out


def is_cube_mod(x, p):
    x %= p
    if x == 0:
        return True
    if p % 3 == 2:
        return True
    return pow(x, (p - 1) // 3, p) == 1


def soluble_p(a, b, c, p):
    if p == 3:
        return soluble_3(a, b, c)
    co = [a, b, c]
    vs = [vp(x, p)[0] for x in co]
    mn = min(vs)
    vs = [v - mn for v in vs]
    us = [vp(x, p)[1] for x in co]          # p-free parts
    vs = [v % 3 for v in vs]                 # cube factors removable by scaling variables
    # re-normalize so that min is 0 after the mod-3 reduction
    mn = min(vs)
    vs = [v - mn for v in vs]
    srt = sorted(vs)
    if srt == [0, 0, 0]:
        return True
    if srt == [0, 1, 2]:
        return False
    if srt in ([0, 0, 1], [0, 0, 2]):
        units = [u for u, v in zip(us, vs) if v == 0]
        return is_cube_mod(-units[1] * pow(units[0], -1, p), p)
    if srt in ([0, 1, 1], [0, 2, 2]):
        pk = [u for u, v in zip(us, vs) if v > 0]
        return is_cube_mod(-pk[1] * pow(pk[0], -1, p), p)
    raise ValueError(srt)


def _v3(arr, cap):
    import numpy as np
    v = np.zeros(arr.shape, dtype=np.int64)
    x = arr.copy()
    zero = x == 0
    for _ in range(cap):
        m = (x % 3 == 0) & ~zero
        v[m] += 1
        x[m] //= 3
    v[zero] = 10 ** 6
    return v


def soluble_3(a, b, c, Kmax=7):
    """3-adic solubility of a U^3 + b V^3 + c W^3 = 0 by affine charts (W = 1; V = 1, 3 | W; U = 1, 3 | V, W), points mod 3^K,
    Hensel certificate v(F) >= 2 m + 1 (m = min valuation of the two free partials); insolubility certificate: no chart point
    with v(F) >= L for L = K - 1 (then no primitive solution mod 3^L)."""
    import numpy as np
    def va(x):
        return vp(x, 3)[0]
    for K in (3, 4, 5, 6, Kmax):
        mod = 3 ** K
        best_vF = 0
        charts = (((a, b, c), (1, 1, 1)),)
        # chart 1: W = 1, (U, V) free.  chart 2: V = 1, W = 3w.  chart 3: U = 1, V = 3v, W = 3w.
        X = np.arange(mod, dtype=np.int64)
        for chart in (1, 2, 3):
            for x0 in range(mod):
                if chart == 1:
                    U = np.full(mod, x0, dtype=np.int64); V = X; W = np.ones(mod, dtype=np.int64)
                    free = ((a, U), (b, V))
                elif chart == 2:
                    if x0 % 3:
                        continue
                    W = np.full(mod, x0, dtype=np.int64); U = X; V = np.ones(mod, dtype=np.int64)
                    free = ((a, U), (c, W))
                else:
                    if x0 % 3:
                        continue
                    V = np.full(mod, x0, dtype=np.int64); W = 3 * X % mod; U = np.ones(mod, dtype=np.int64)
                    free = ((b, V), (c, W))
                F = a * U ** 3 + b * V ** 3 + c * W ** 3
                vF = _v3(F, 3 * K + 6)
                parts = [1 + va(co) + 2 * _v3(z, 3 * K + 6) for co, z in free]
                mm = np.minimum(parts[0], parts[1])
                if np.any(vF >= 2 * mm + 1):
                    return True
                best_vF = max(best_vF, int(vF[vF < 10 ** 6].max()) if np.any(vF < 10 ** 6) else 10 ** 6)
        if best_vF < K - 1:
            return False
    return None


def main():
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 870
    ps = LR.factor_set(3 * D)
    m = 4 * D
    sel = []
    undecided = []
    for ex in itertools.product(range(3), repeat=len(ps)):
        t = 1
        for p, e in zip(ps, ex):
            t *= p ** e
        a, b, c = cube_free(t), cube_free(-t * t), cube_free(8 * D)
        ok = True
        for p in ps:
            r = soluble_p(a, b, c, p)
            if r is None:
                undecided.append((t, p))
                ok = False
                break
            if not r:
                ok = False
                break
        if ok:
            sel.append(ex)
    # Kummer images of the known points of E'(Q)
    comp = json.load(open(os.path.join(HERE, "o55_lambda_companion.json"), encoding="utf-8"))
    lam = None
    gen = None
    for r in comp:
        if r["D"] == D:
            lam = r["lambda"]
            gen = (Fr(r["generator"][0]), Fr(r["generator"][1]))
    imgs = {"-T'": -2 * m}
    if gen is not None:
        assert gen[1] ** 2 == gen[0] ** 3 + m * m
        imgs["Q'"] = gen[1] - m
    def vec(q):
        q = Fr(q)
        return tuple((vp(abs(q.numerator), p)[0] - vp(q.denominator, p)[0]) % 3 for p in ps)
    ivec = {k: vec(v) for k, v in imgs.items()}
    span = set()
    gens = list(ivec.values())
    for coeffs in itertools.product(range(3), repeat=len(gens)):
        span.add(tuple(sum(cf * g[i] for cf, g in zip(coeffs, gens)) % 3 for i in range(len(ps))))
    inside = all(s in set(sel) for s in span)
    print("D = %d (lambda = %s), primes %s: |Sel^psi(E)| = %d = 3^%d; undecided at 3: %s" % (
        D, lam, ps, len(sel), round(__import__('math').log(len(sel), 3)), undecided[:5]))
    print("Kummer images (exponent vectors mod 3 at %s): %s; their span has %d elements; inside Sel: %s" % (ps, ivec, len(span), inside))
    print("=> |Sha(E)[psi]| = |Sel^psi| / |kappa(E'(Q))| >= %d / %d = %s" % (len(sel), len(span), Fr(len(sel), len(span))))
    print("Selmer exponent vectors:", sel)


if __name__ == "__main__":
    main()
