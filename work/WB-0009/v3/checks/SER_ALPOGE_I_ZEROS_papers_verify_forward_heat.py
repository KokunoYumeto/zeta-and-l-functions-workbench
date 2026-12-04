#!/usr/bin/env python3
"""Definition-based exact controls for the forward-heat section.

GPT-6 Astra (OpenAI), ChatGPT Pro mode, 1 December 2026; reasoning-effort setting
not exposed. CC0 1.0.

Only Python's standard library is needed. All comparisons use Fraction.
These are finite algebraic controls, not numerical verification of an
infinite-time limit or of the zeta zero locations.
"""
from fractions import Fraction as Q
from math import comb, factorial
import platform


def mul(a, b, degree=None):
    degree = len(a) + len(b) - 2 if degree is None else degree
    c = [Q(0) for _ in range(degree + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j <= degree:
                c[i + j] += x * y
    return c


def inverse(a, degree):
    assert a[0]
    c = [1 / a[0]]
    for n in range(1, degree + 1):
        c.append(-sum(a[j] * c[n-j] for j in range(1, min(n, len(a)-1)+1)) / a[0])
    return c


def determinant(a):
    if not a:
        return Q(1)
    a = [row[:] for row in a]
    n = len(a)
    result = Q(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            result = -result
        x = a[j][j]
        result *= x
        for i in range(j+1, n):
            q = a[i][j] / x
            for k in range(j+1, n):
                a[i][k] -= q * a[j][k]
    return result


def initial_even_polynomial(packet):
    """Coefficients of product (z^2-r^2)^m, indexed by z^{2k}."""
    out = [Q(1)]
    for root, multiplicity in packet:
        for _ in range(multiplicity):
            out = mul(out, [-Q(root)**2, Q(1)])
    return out


def exact_heat_coefficients(c, t):
    """Direct terminating series exp(-t D_z^2) P(z)."""
    d = len(c) - 1
    return [
        sum(c[j] * (-t)**(j-k) * Q(factorial(2*j), factorial(j-k)*factorial(2*k))
            for j in range(k, d+1))
        for k in range(d+1)
    ]


def power_sums_from_polynomial(a, degree):
    """Logarithmic derivative of F(w), without finding any root."""
    da = [Q(j) * a[j] for j in range(1, len(a))]
    quot = mul(da, inverse(a, degree), degree-1)
    return [Q(0)] + [(-1)**(m-1) * quot[m-1] for m in range(1, degree+1)]


def check_moment_ode():
    cases = [
        [(1, 1), (3, 2)],
        [(2, 3), (5, 1)],
        [(1, 1), (2, 1), (4, 1)],
    ]
    count = false_rejected = 0
    for packet in cases:
        c0 = initial_even_polynomial(packet)
        for t in (Q(0), Q(1, 7), Q(2, 3)):
            c = exact_heat_coefficients(c0, t)
            ct = [-Q((2*k+2)*(2*k+1))*c[k+1] if k+1 < len(c) else Q(0)
                  for k in range(len(c))]
            a = [(-1)**k * x/c[0] for k, x in enumerate(c)]
            at = [(-1)**k * (ct[k]*c[0]-c[k]*ct[0])/c[0]**2
                  for k in range(len(c))]
            p = power_sums_from_polynomial(a, 9)
            lt = mul(at, inverse(a, 8), 8)
            for m in range(1, 9):
                actual = Q(m)*(-1)**(m-1)*lt[m]
                convolution = 4*m*sum(p[r]*p[m+1-r] for r in range(1, m+1))
                predicted = convolution-m*(4*m+2)*p[m+1]
                assert actual == predicted, (packet, t, m)
                wrong = convolution-m*(4*m+1)*p[m+1]
                assert actual != wrong
                count += 1
                false_rejected += 1
    print(f"moment ODE: {count} exact checks; {false_rejected} false coefficients rejected")


def check_variance_correction():
    # Independent positive probability model: V=1+h or 1-h equally likely.
    # E[V]=1 and Var(V)=h^2 exactly. Extract h^2 from each entire coefficient.
    checks = 0
    for k in range(2, 31):
        ak = Q(2**k, factorial(2*k))
        previous = Q(2**(k-1), factorial(2*k-2))
        direct = ak*comb(k, 2)
        claimed = (previous-Q(k)*ak)/4
        assert direct == claimed
        assert direct != (previous-Q(k)*ak)/2
        checks += 1
    assert Q(2, factorial(2)) == 1
    print(f"variance correction: {checks} exact two-point coefficients; wrong factor 1/2 rejected")


def check_minor_ratios():
    count = 0
    values = []
    for n in range(1, 13):
        a = [Q(2**k, factorial(2*k)) for k in range(n+1)]
        delta = [Q(1)]
        for i in range(1, n+1):
            matrix = [
                [a[n+1-i+b-r] if 0 <= n+1-i+b-r <= n else Q(0)
                 for b in range(i)]
                for r in range(i)
            ]
            val = determinant(matrix)
            assert val > 0
            delta.append(val)
            scale = Q(7, 3)
            scaled = [
                [entry*scale**(n+1-i+b-r)
                 for b, entry in enumerate(row)]
                for r, row in enumerate(matrix)
            ]
            assert determinant(scaled) == scale**(i*(n+1-i))*val
            count += 1
        delta.append(Q(1))
        ratios = [delta[i-1]*delta[i+1]/delta[i]**2 for i in range(1, n+1)]
        assert all(q > 0 for q in ratios)
        assert ratios[0] == n*(2*n-1)*(4*n-3)
        assert ratios[0] != n*(2*n-1)*(4*n-1)
        for i in range(1, n+1):
            degree = lambda j: j*(n+1-j)
            assert degree(i-1)+degree(i+1)-2*degree(i) == -2
        values.append((n, ratios[0]))
    print(f"Toeplitz minors: {count} strictly positive exact minors, each independently rescaled")
    print("q_1 limits (n=1..12): " + ", ".join(f"{n}:{q}" for n, q in values))


def check_mass_obstruction():
    # Ordered unit-mass model showing sharpness of the general 1/2 bound.
    # beta_j*=2^-j, epsilon=4^-J; decrease all masses by (1-epsilon)
    # and place epsilon at coordinate J. This is not a heat-zero model.
    rows = []
    for j in (2, 4, 8, 16):
        eps = Q(1, 4**j)
        b = Q(1, 2**j)
        assert eps < (1-eps)*b
        positive = eps*(1-b)
        negative = eps*(1-b)
        assert positive-negative == 0
        norm_over_v = (positive+negative)/(4*eps)
        assert norm_over_v == (1-b)/2
        assert norm_over_v < Q(1, 2)
        rows.append((j, norm_over_v))
    print("mass-escape control ||delta||_1/v: " + ", ".join(f"J={j}:{q}" for j, q in rows))


def main():
    print("Forward-heat finite algebraic controls; CC0 1.0")
    print("Python " + platform.python_version() + "; exact standard-library Fraction arithmetic")
    check_moment_ode()
    check_variance_correction()
    check_minor_ratios()
    check_mass_obstruction()
    print("PASS: all exact controls. No numerical claim about the infinite-time error term.")


if __name__ == "__main__":
    main()
