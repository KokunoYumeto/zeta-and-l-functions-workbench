"""Selmer groups, images of the Mordell-Weil groups and explicit twins for every rank-one member with analytic Sha != 1 (both families).
Statement: WB-0018.014, WB-0018.015.
Run: python -I -B o55_twins.py
Expected output: o55_twins_out.txt (cubic part), o55_twins_quartic_out.txt (quartic part)
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import itertools
import json
import math
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")
import o55_lambda_rule as LR  # noqa: E402
import o55_lambda30_selmer as S3  # noqa: E402
import o55_b12_selmer as S2  # noqa: E402

_cache3 = {}


def cls3(x):
    v, u = S3.vp(abs(x), 3)
    u = u % 9
    u = {1: 1, 8: 1, 2: 2, 7: 2, 4: 4, 5: 4}[u]
    return (v % 3, u)


def soluble_at_3(a, b, c):
    key = tuple(sorted([cls3(a), cls3(b), cls3(c)]))
    if key not in _cache3:
        rep = [3 ** v * u for v, u in key]
        _cache3[key] = S3.soluble_3(*rep)
    return _cache3[key]


def selmer_psi(D):
    ps = LR.factor_set(3 * D)
    sel = []
    for ex in itertools.product(range(3), repeat=len(ps)):
        t = 1
        for p, e in zip(ps, ex):
            t *= p ** e
        a, b, c = S3.cube_free(t), S3.cube_free(-t * t), S3.cube_free(8 * D)
        ok = True
        for p in ps:
            r = soluble_at_3(a, b, c) if p == 3 else S3.soluble_p(a, b, c, p)
            if not r:
                ok = False
                break
        if ok:
            sel.append(ex)
    return ps, sel


def vec3(q, ps):
    q = Fr(q)
    return tuple((S3.vp(abs(q.numerator), p)[0] - S3.vp(q.denominator, p)[0]) % 3 for p in ps)


def span3(gens, n):
    out = set()
    for coeffs in itertools.product(range(3), repeat=len(gens)):
        out.add(tuple(sum(c * g[i] for c, g in zip(coeffs, gens)) % 3 for i in range(n)))
    return out


def cubic_case(lam, Qgen):
    D = lam * (lam - 1)
    m = 4 * D
    ps, sel = selmer_psi(D)
    gens = [vec3(-2 * m, ps)]
    if Qgen is not None:
        Q = (Fr(Qgen[0]), Fr(Qgen[1]))
        assert Q[1] ** 2 == Q[0] ** 3 + m * m
        gens.append(vec3(Q[1] - m, ps))
    img = span3(gens, len(ps))
    assert img <= set(sel)
    extra = [e for e in sel if e not in img]
    twin = None
    if extra:
        best = None
        for e in extra:
            t = 1
            for p, k in zip(ps, e):
                t *= p ** k
            a, b, c = S3.cube_free(t), S3.cube_free(-t * t), S3.cube_free(8 * D)
            # reduce: divide by the gcd of the three coefficients (scaling the equation)
            g = math.gcd(math.gcd(abs(a), abs(b)), abs(c))
            a, b, c = a // g, b // g, c // g
            size = abs(a) * abs(b) * abs(c)
            if best is None or size < best[0]:
                best = (size, (a, b, c), t)
        twin = best
    return {"lambda": lam, "D": D, "primes_3D": ps, "residues_mod_3": [p % 3 for p in ps], "Sel_psi": len(sel),
            "image": len(img), "Sha_psi": len(sel) // len(img), "twin": twin}


def alpha_sq(x, ps):
    x = Fr(x)
    return tuple((S3.vp(abs(x.numerator), p)[0] - S3.vp(x.denominator, p)[0]) % 2 for p in ps) + ((0,) if x > 0 else (1,))


def quartic_case(lam, G):
    D = lam * (lam - 1)
    # E_D depends on D modulo fourth powers: reduce (x -> x/u^2, y -> y/u^3), so that the 2-adic tests stay small
    u = 1
    for p in LR.factor_set(D):
        while (D // u ** 4) % p ** 4 == 0:
            u *= p
    D = D // u ** 4
    G = (Fr(G[0]) / u ** 2, Fr(G[1]) / u ** 3)
    assert G[1] ** 2 == G[0] ** 3 - D * G[0]
    b, bp = -D, 4 * D
    Sel = S2.selmer(b)
    Selp = S2.selmer(bp)
    ps = LR.factor_set(2 * D)
    def key(d):
        return alpha_sq(d, ps)
    selk = {key(d): d for d in Sel}
    selpk = {key(d): d for d in Selp}
    # alpha(E(Q)) = <b, alpha(G)>
    gx = Fr(G[0])
    aG = key(b) if gx == 0 else key(gx)
    def span2(gs):
        out = set()
        for cs in itertools.product(range(2), repeat=len(gs)):
            out.add(tuple(sum(c * g[i] for c, g in zip(cs, gs)) % 2 for i in range(len(ps) + 1)))
        return out
    imgE = span2([key(b), aG])
    assert imgE <= set(selk), (lam, imgE, selk)
    sizep = 8 // len(imgE)
    if sizep == 2:
        imgEp = span2([key(bp)])
    else:
        # find G' on E' with phihat(G') = G: x'^2 - 4 x(G) x' + b' = 0
        X = gx
        disc = 16 * X * X - 4 * bp
        r = Fr(math.isqrt(disc.numerator), math.isqrt(disc.denominator))
        assert r * r == disc, "no preimage: inconsistent"
        xp = (4 * X + r) / 2
        imgEp = span2([key(bp), key(xp)])
    assert imgEp <= set(selpk)
    tw_E = [selpk[k] for k in selpk if k not in imgEp]      # twins of E: C'_d
    tw_Ep = [selk[k] for k in selk if k not in imgE]         # twins of E': C_d
    pick = lambda L: min(L, key=lambda d: abs(d) + abs((bp if L is tw_E else b) // d)) if L else None
    return {"lambda": lam, "D": D, "primes_2D": ps, "residues_mod_8": [p % 8 for p in ps],
            "Sel_phi": len(Sel), "Sel_phi_prime": len(Selp), "alpha_E": len(imgE), "alpha_Ep": len(imgEp),
            "Sha_E_from_phi_prime": len(Selp) // len(imgEp), "Sha_Ep_from_phi": len(Sel) // len(imgE),
            "twin_of_E": (pick(tw_E), bp // pick(tw_E)) if tw_E else None,
            "twin_of_Ep": (pick(tw_Ep), b // pick(tw_Ep)) if tw_Ep else None}


def main():
    big = json.load(open(os.path.join(HERE, "o55_lambda_big_41_150_fixed.json"), encoding="utf-8"))
    small = json.load(open(os.path.join(HERE, "o55_lambda_rule_2_40.json"), encoding="utf-8"))["rows"]
    comp = {r["lambda"]: r for r in json.load(open(os.path.join(HERE, "o55_lambda_companion.json"), encoding="utf-8"))}
    rows = {}
    for r in small:
        rows[(r["family"], r["lambda"])] = r
    for r in big:
        rows[(r["family"], r["lambda"])] = r
    out = {"cubic": [], "quartic": []}
    # cubic: every rank-1 member (Sha 9 cases and the controls with Sha 1), lambda <= 150
    for (fam, lam), r in sorted(rows.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        if fam != "cubic" or r.get("rank_an") != 1:
            continue
        if lam <= 40:
            Qgen = comp.get(lam, {}).get("generator")
            sha = r.get("sha_an_with_G", r.get("sha_an"))
        else:
            Qgen = r.get("companion", {}).get("generator")
            sha = r.get("sha_an")
        res = cubic_case(lam, Qgen)
        res["Sha_an_E"] = sha
        out["cubic"].append(res)
        print("cubic   l=%3d D=%6d primes(3D)=%s mod3=%s |Sel psi|=%d image=%d Sha[psi]=%d Sha_an=%.4f twin=%s" % (
            lam, res["D"], res["primes_3D"], res["residues_mod_3"], res["Sel_psi"], res["image"], res["Sha_psi"],
            sha, res["twin"]), flush=True)
    for (fam, lam), r in sorted(rows.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        if fam != "quartic" or r.get("rank_an") != 1:
            continue
        G = r.get("generator") or r.get("generator_candidate")
        if G is None:
            continue
        sha = r.get("sha_an_with_G", r.get("sha_an"))
        res = quartic_case(lam, G)
        res["Sha_an_E"] = sha
        out["quartic"].append(res)
        print("quartic l=%3d D=%6d |Sel phi|=%d |Sel phi'|=%d alpha=%d alpha'=%d Sha(E)[phi']=%d Sha(E')[phi]=%d Sha_an=%.4f twinE=%s twinE'=%s" % (
            lam, res["D"], res["Sel_phi"], res["Sel_phi_prime"], res["alpha_E"], res["alpha_Ep"],
            res["Sha_E_from_phi_prime"], res["Sha_Ep_from_phi"], sha, res["twin_of_E"], res["twin_of_Ep"]), flush=True)
    json.dump(out, open(os.path.join(HERE, "o55_twins.json"), "w", encoding="utf-8"), indent=1, default=str)
    print("written o55_twins.json")


if __name__ == "__main__":
    main()
