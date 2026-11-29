"""The S6 family as the quadratic twist of the universal curve at x_0 = 0 (exact, sympy).
Statement: WB-0018.021.
Run: python -I -B o55_s6_family_check.py
Expected output: o55_s6_family_check_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import sympy as sp

t = sp.symbols("t")
A = -sp.Rational(3, 4) * t ** 3 * (t - 1)
B = sp.Rational(1, 4) * t ** 4 * (t - 1) ** 2
P = (0, t ** 2 * (t - 1) / 2)
j = 1728 * t
kap = sp.simplify(27 * j / (4 * (1728 - j)))
print("kappa =", sp.factor(kap))
print("P_t on E_t:", sp.simplify(P[1] ** 2 - (P[0] ** 3 + A * P[0] + B)) == 0)
print("j(E_t) = 1728 t:", sp.simplify(1728 * 4 * A ** 3 / (4 * A ** 3 + 27 * B ** 2) - j) == 0)
print("disc(E_t) = -16(4A^3 + 27B^2) =", sp.factor(-16 * (4 * A ** 3 + 27 * B ** 2)))
u = 9 / (2 * (t - 1))
print("u^4 A = kappa^3:", sp.simplify(u ** 4 * A - kap ** 3) == 0, "  u^6 B = kappa^4:", sp.simplify(u ** 6 * B - kap ** 4) == 0)
print("u^3 * y(P_t) = kappa^2:", sp.simplify(u ** 3 * P[1] - kap ** 2) == 0)
x = sp.symbols("x")
f = x ** 3 + kap * x + kap
print("twist by f(0) = kappa of y^2 = x^3 + kappa x + kappa: kappa*y^2 = f(x) -> Y^2 = X^3 + kappa^3 X + kappa^4 (X = kappa x, Y = kappa^2 y):",
      sp.simplify((kap ** 3 * f).subs(x, sp.Symbol("X") / kap) - (sp.Symbol("X") ** 3 + kap ** 3 * sp.Symbol("X") + kap ** 4)) == 0)
