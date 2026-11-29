"""Weight-two modular symbols for Gamma_0(p): the Hecke span of the winding element at Ogg's primes and at 37..97.
Statement: WB-0018.020.
Run: python -I -B o55_ogg_winding.py
Expected output: o55_ogg_winding_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import sys

import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")


def genus_X0p(p):
    if p in (2, 3):
        return 0
    r = p % 12
    return {1: (p - 13) // 12, 5: (p - 5) // 12, 7: (p - 7) // 12, 11: (p + 1) // 12}[r]


def p1_index(p):
    syms = [(0, 1)] + [(1, d) for d in range(p)]
    idx = {s: i for i, s in enumerate(syms)}

    def norm(c, d):
        c %= p
        d %= p
        if c == 0:
            assert d != 0
            return idx[(0, 1)]
        return idx[(1, d * pow(c, -1, p) % p)]
    return syms, norm


def heilbronn_merel(l):
    out = []
    for a in range(1, l + 1):
        for b in range(0, a):
            for d in range(1, l + 1):
                for c in range(0, d):
                    if a * d - b * c == l:
                        out.append((a, b, c, d))
    return out


def analyse(p, ells=(2, 3, 5, 7)):
    syms, norm = p1_index(p)
    n = len(syms)
    rel = []
    for (c, d) in syms:
        i = norm(c, d)
        v = [0] * n
        v[i] += 1
        v[norm(d, -c)] += 1
        rel.append(v)
        v = [0] * n
        v[i] += 1
        v[norm(d, -c - d)] += 1
        v[norm(-c - d, c)] += 1
        rel.append(v)
        v = [0] * n
        v[i] += 1
        v[norm(-c, d)] -= 1
        rel.append(v)
    R = sp.Matrix(rel)
    phis = R.nullspace()                     # functionals vanishing on the relations = dual of the plus quotient
    Phi = sp.Matrix.hstack(*phis).T          # k x n
    k = Phi.rows
    # columns of Phi forming a basis of the quotient
    _, piv = Phi.rref()
    S = list(piv)
    PhiS_inv = Phi[:, S].inv()
    T = {}
    for l in ells:
        if l == p:
            continue
        H = heilbronn_merel(l)
        M = sp.zeros(n, n)                   # column j = T_l applied to symbol j, in symbol coordinates
        for j, (c, d) in enumerate(syms):
            for (a, b, cc, dd) in H:
                M[norm(c * a + d * cc, c * b + d * dd), j] += 1
        T[l] = (Phi * M)[:, S] * PhiS_inv     # matrix of T_l on the quotient (dual coordinates)
    e = Phi[:, 0]                             # (0:1) = {0, oo}
    l0 = 2 if p != 2 else 3                   # T_l0 - (l0 + 1) kills the Eisenstein part; |a_l0| <= 2 sqrt(l0) < l0 + 1
    ep = (T[l0] - (l0 + 1) * sp.eye(k)) * e
    if ep.is_zero_matrix:
        x = sp.symbols("x")
        return {"p": p, "plus_dim": k, "g": genus_X0p(p), "hecke_span_of_winding": 0,
                "charpoly_T2_plus": sp.factor(T[l0].charpoly(x).as_expr())}
    gens = [ep]
    span = sp.Matrix.hstack(ep)
    changed = True
    while changed:
        changed = False
        for l in T:
            for v in list(gens):
                w = T[l] * v
                cand = sp.Matrix.hstack(span, w)
                if cand.rank() > span.rank():
                    span = cand
                    gens.append(w)
                    changed = True
    x = sp.symbols("x")
    charT2 = sp.factor((T[l0]).charpoly(x).as_expr())
    return {"p": p, "plus_dim": k, "g": genus_X0p(p), "hecke_span_of_winding": span.rank(), "charpoly_T2_plus": charT2}


def main():
    ogg = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 47, 59, 71]
    others = [37, 43, 53, 61, 67, 73, 79, 83, 89, 97]
    for group, ps in (("Ogg", ogg), ("other", others)):
        for p in ps:
            r = analyse(p)
            print("%-5s p=%3d plus dim %3d (g + 1 = %d)  span of (T2-3)e: %d of g = %d  %s   charpoly(T2 on plus) = %s" % (
                group, p, r["plus_dim"], r["g"] + 1, r["hecke_span_of_winding"], r["g"],
                "ALL L(f,1) != 0" if r["hecke_span_of_winding"] == r["g"] else "some L(f,1) = 0",
                r["charpoly_T2_plus"]), flush=True)


if __name__ == "__main__":
    main()
