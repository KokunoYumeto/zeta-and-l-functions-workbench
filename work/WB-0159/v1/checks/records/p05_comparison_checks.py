"""Postfreeze checks of conventions and ancillary examples for paper05.

This program was written after target-comparison authorization. It is not part
of the independent statement-only reconstruction and does not alter its files.
"""
from fractions import Fraction
from pathlib import Path
import json
import sympy as s

out = {}
a, b, k, z = s.symbols("alpha beta k z", nonzero=True)
f = s.Matrix([12*k*z, 4*k*(a+2*b), a])
F = s.Matrix([-12*k*z, 4*k*(a-b), a+b])
tau = s.Matrix([[1, 0, 0], [0, -s.Rational(1,2), 6*k],
                [0, -1/(8*k), -s.Rational(1,2)]])
neg = s.diag(1, -1, 1)
assert tau**3 == s.eye(3)
# Equality here has the harmless overall projective scalar -1.
assert s.simplify(F + neg*tau*f) == s.zeros(3, 1)
sig_f = f.subs({a: b, b: -a-b}, simultaneous=True)
sig_F = F.subs({a: b, b: -a-b}, simultaneous=True)
assert s.simplify(sig_f - tau**2*f) == s.zeros(3, 1)
assert s.simplify(sig_F - tau*F) == s.zeros(3, 1)
eq = lambda v: s.expand(v[1]**2*v[2] - v[0]**3 - 16*k**2*v[2]**3)
assert s.simplify(eq(f) + 64*k**2*(27*k*z**3-a*b*(a+b))) == 0
out["norm_map"] = {
    "F_projectively_equals": "[-1] o tau_T o f",
    "sigma_f": "tau_{-T} o f",
    "sigma_F": "tau_T o F",
    "coordinate_identities_verified": True,
    "point_cocycles_by_semilinear_descent": {"f": "+T", "F": "-T"},
}

S = s.Matrix([[1,1,1,1,1,1]])
L2 = s.Matrix([[0,-1,1,1,2,0]])
L3 = s.Matrix([[0,0,1,0,1,1]])
M = s.Matrix([[2,1,0,0,1,2], [0,0,1,0,1,1], [1,1,1,1,1,1]])
fresh_m = s.Matrix.vstack(L2-S, L3, S).applyfunc(lambda n: int(n)%3)
assert fresh_m == M
t = S
p = s.Matrix([[1,2,1,0,2,0]])
q = s.Matrix([[2,0,0,1,1,2]])
R = s.Matrix.vstack(t, -p-t, -q-t).applyfunc(lambda n: int(n)%3)
assert R == s.Matrix([[1,1,1,1,1,1], [1,0,1,2,0,2], [0,2,2,1,1,0]])
assert (M*R.T).applyfunc(lambda n: int(n)%3) == s.zeros(3,3)
assert int(M[:,[1,2,3]].det())%3 == 1
assert int(R[:,[0,1,4]].det())%3 == 1
out["rank_two_rows"] = {
    "target_descent_rows": [list(M.row(i)) for i in range(3)],
    "target_rational_rows": [list(R.row(i)) for i in range(3)],
    "fresh_to_target_descent": ["L2-S", "L3", "S"],
    "fresh_to_target_kummer": ["t", "-p-t", "-q-t"],
    "matrix_times_rational_transpose_mod3": "zero",
    "target_minors_mod3": [1,1],
}

vals = [(x**3-96*x*x+48*x+64)%5 for x in range(5)]
assert vals == [4,2,4,1,4]
out["torsion_cubic_values_mod5"] = vals

D = 6
x, y = 24, 120
assert y*y == x**3+16*D*D
assert y-4*D == 96
assert 96//12 == 2**3
assert (1*1 - 1*2)%3 != 0  # exponent vectors [6]=(1,1), [12]=(2,1)
out["D6"] = {"on_curve": True, "delta_minus": 96,
              "cube_class_representative": 12, "independent_of_6": True}

p1,p2,p3 = 11,191,297191
assert all(s.isprime(p) for p in (p1,p2,p3))
assert p3 == 27000*p1+p2
kk = p1*p2*p3
xx,yy=392292120,7769881569164
assert yy*yy == xx**3+16*kk*kk
lam=Fraction(p3,p2)
assert lam*(lam-1) == kk*Fraction(30,p2)**3
assert xx == Fraction(4*kk*30,p2)
assert yy == 4*kk*(2*lam-1)
out["empty_block_example"] = {"primes": [p1,p2,p3], "k": kk,
                              "point_and_marked_identity": True}

ss = s.symbols("s")
rank_two_lambda = -2*(2*ss-1)/((ss-1)*(ss-2))
assert s.degree(s.together(rank_two_lambda).as_numer_denom()[1],ss) == 2
out["rank_two_lambda_degree"] = 2

path=Path(__file__).with_suffix(".json")
path.write_text(json.dumps(out, indent=2, default=int)+"\n")
print(path)
print("All postfreeze comparison checks passed.")
