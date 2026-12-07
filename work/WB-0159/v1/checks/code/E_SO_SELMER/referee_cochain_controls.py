"""Finite controls for the abstract governing group, independently of arithmetic data.

Run with Python 3; no dependencies.  These checks test the group/cochain algebra,
not the existence of number fields, local Selmer conditions, or a global pairing.
"""

from itertools import product
import json


# An element (x,y,z,e) represents ((x,y),z) times iota^e; e is +1 or -1.
def mul(a, b):
    x, y, z, e = a
    u, v, w, f = b
    return ((x + e * u) % 3, (y + e * v) % 3,
            (z + w + x * e * v) % 3, e * f)


G = list(product(range(3), range(3), range(3), (1, -1)))
ONE = (0, 0, 0, 1)


def inv(a):
    candidates = [b for b in G if mul(a, b) == ONE and mul(b, a) == ONE]
    assert len(candidates) == 1
    return candidates[0]


def cup(g, h):
    # chi=f_1 has values in mu_3; the central cochain z has trivial coefficients.
    return g[0] * h[2] % 3


def run():
    inverses = {g: inv(g) for g in G}
    pair_checks = triple_checks = conjugacy_checks = 0
    for g, h in product(G, repeat=2):
        gh = mul(g, h)
        # dz=-f_1 cup f_2, with the cyclotomic action on the second factor.
        assert (h[2] - gh[2] + g[2]) % 3 == (-g[0] * g[3] * h[1]) % 3
        pair_checks += 1
    for g, h, k in product(G, repeat=3):
        assert mul(mul(g, h), k) == mul(g, mul(h, k))
        # Differential in the mu_3 coefficient module.
        lhs = (g[3] * cup(h, k) - cup(mul(g, h), k)
               + cup(g, mul(h, k)) - cup(g, h)) % 3
        rhs = g[0] * h[0] * h[3] * k[1] % 3
        assert lhs == rhs
        triple_checks += 1
    raw_coordinate_failures = square_coordinate_failures = 0
    for F in (g for g in G if g[3] == -1):
        square = mul(F, F)
        assert square[:2] == (0, 0) and square[3] == 1
        intrinsic = 2 * square[2] % 3
        canonical = (0, 0, intrinsic, -1)
        conjugates = {mul(mul(g, F), inverses[g]) for g in G}
        assert canonical in conjugates
        assert {x for x in conjugates if x[:2] == (0, 0)} == {canonical}
        assert all(mul(x, x) == square for x in conjugates)
        raw_coordinate_failures += (F[2] != intrinsic)
        square_coordinate_failures += (square[2] != intrinsic)
        conjugacy_checks += 1
    assert raw_coordinate_failures > 0
    assert square_coordinate_failures > 0
    counterexample = (1, 1, 0, -1)
    assert mul(counterexample, counterexample) == (0, 0, 2, 1)
    print(json.dumps({
        "status": "PASS",
        "group_order": len(G),
        "central_coboundary_pairs": pair_checks,
        "associativity_and_cup_differential_triples": triple_checks,
        "inert_conjugacy_checks": conjugacy_checks,
        "false_raw_coordinate_rejections": raw_coordinate_failures,
        "false_unhalved_square_rejections": square_coordinate_failures,
        "counterexample": {"F": counterexample,
                           "square": mul(counterexample, counterexample),
                           "intrinsic_coordinate": 1},
        "scope": "Abstract group and cochain algebra only; no arithmetic or global-pairing certificate."
    }, indent=2))


if __name__ == "__main__":
    run()
