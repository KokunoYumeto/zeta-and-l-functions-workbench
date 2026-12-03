#!/usr/bin/env python3
"""GPT-6 Astra Pro (OpenAI), /root/p01_recursion, 2026-12-02; CC0 1.0.

Explicit replacement of the unavailable 36 deterministic experiments.
Exact finite unramified/ramified rings, trace splitting, and Hensel lifting.
The small finite irreducible-polynomial fixtures are found by enumeration and
proved by Rabin's criterion; this is not an implementation of Shoup's general
construction or an empirical proof of the proposition's complexity bound.
"""
import hashlib
import itertools
import json
import math
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent


class PrimeField:
    def __init__(self, p):
        self.p = p
        self.zero, self.one = 0, 1
    def add(self, a, b): return (a + b) % self.p
    def neg(self, a): return -a % self.p
    def sub(self, a, b): return (a - b) % self.p
    def mul(self, a, b): return a * b % self.p
    def inv(self, a): return pow(a, -1, self.p)


def trim(a, F):
    a = list(a)
    while a and a[-1] == F.zero:
        a.pop()
    return a


def padd(a, b, F):
    return trim([F.add(a[i] if i < len(a) else F.zero,
                       b[i] if i < len(b) else F.zero)
                 for i in range(max(len(a), len(b)))], F)


def psub(a, b, F):
    return padd(a, [F.neg(x) for x in b], F)


def pmul(a, b, F):
    if not a or not b:
        return []
    out = [F.zero] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = F.add(out[i + j], F.mul(x, y))
    return trim(out, F)


def pdiv(a, b, F):
    a, b = trim(a, F), trim(b, F)
    if not b:
        raise ZeroDivisionError("polynomial divisor")
    quotient = [F.zero] * max(0, len(a) - len(b) + 1)
    inverse = F.inv(b[-1])
    while len(a) >= len(b):
        shift = len(a) - len(b)
        c = F.mul(a[-1], inverse)
        quotient[shift] = c
        for j, value in enumerate(b):
            a[shift + j] = F.sub(a[shift + j], F.mul(c, value))
        a = trim(a, F)
    return trim(quotient, F), a


def pgcd(a, b, F):
    while b:
        a, b = b, pdiv(a, b, F)[1]
    if not a:
        return []
    c = F.inv(a[-1])
    return [F.mul(x, c) for x in a]


def ppow(base, exponent, modulus, F):
    value = [F.one]
    base = pdiv(base, modulus, F)[1]
    while exponent:
        if exponent & 1:
            value = pdiv(pmul(value, base, F), modulus, F)[1]
        exponent >>= 1
        if exponent:
            base = pdiv(pmul(base, base, F), modulus, F)[1]
    return value


def prime_divisors(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def irreducible(g, p):
    """Exact Rabin criterion over the prime field."""
    f = len(g) - 1
    F = PrimeField(p)
    x = pdiv([0, 1], g, F)[1]
    h = x
    tested = {f // q for q in prime_divisors(f)}
    for i in range(1, f + 1):
        h = ppow(h, p, g, F)
        if i in tested and len(pgcd(psub(h, x, F), g, F)) != 1:
            return False
    return trim(h, F) == trim(x, F)


def irreducible_fixture(p, f):
    if f == 1:
        return [0, 1]
    for coefficients in itertools.product(range(p), repeat=f):
        if coefficients[0] and irreducible([*coefficients, 1], p):
            return [*coefficients, 1]
    raise AssertionError("no irreducible fixture")


class Unramified:
    """(Z/p^precision Z)[theta]/g(theta), with g monic and irreducible mod p."""
    def __init__(self, p, g, precision):
        self.p, self.g, self.precision = p, tuple(g), precision
        self.f = len(g) - 1
        self.modulus = p ** precision
        self.zero = (0,) * self.f
        self.one = (1,) + (0,) * (self.f - 1)
    def integer(self, n):
        return (n % self.modulus,) + (0,) * (self.f - 1)
    def add(self, a, b):
        return tuple((x + y) % self.modulus for x, y in zip(a, b))
    def neg(self, a):
        return tuple(-x % self.modulus for x in a)
    def sub(self, a, b):
        return tuple((x - y) % self.modulus for x, y in zip(a, b))
    def mul(self, a, b):
        v = [0] * (2 * self.f - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                v[i + j] += x * y
        for k in range(len(v) - 1, self.f - 1, -1):
            c = v[k] % self.modulus
            for j in range(self.f):
                v[k - self.f + j] -= c * self.g[j]
        return tuple(x % self.modulus for x in v[:self.f])
    def pow(self, a, n):
        value = self.one
        while n:
            if n & 1:
                value = self.mul(value, a)
            n >>= 1
            if n:
                a = self.mul(a, a)
        return value
    def inv(self, a):
        assert self.precision == 1 and a != self.zero
        return self.pow(a, self.p ** self.f - 2)


def split_binomial(F, D, unit):
    """Deterministic small-characteristic trace splitting, not a scan of F_q."""
    assert F.precision == 1 and unit % F.p
    target = [F.neg(F.integer(unit))] + [F.zero] * (D - 1) + [F.one]
    factors = [target]
    for j in range(F.f):
        beta = tuple(int(i == j) for i in range(F.f))
        trace = [F.zero] * D
        for i in range(F.f):
            e = F.p ** i
            quotient, remainder = divmod(e, D)
            coefficient = F.mul(F.pow(beta, e),
                                F.integer(pow(unit, quotient, F.p)))
            trace[remainder] = F.add(trace[remainder], coefficient)
        for a in range(F.p):
            polynomial = list(trace)
            polynomial[0] = F.sub(polynomial[0], F.integer(a))
            new = []
            for factor in factors:
                if len(factor) == 2:
                    new.append(factor)
                    continue
                h = pgcd(factor, trim(polynomial, F), F)
                if 1 < len(h) < len(factor):
                    other, remainder = pdiv(factor, h, F)
                    assert not remainder
                    new.extend([h, other])
                else:
                    new.append(factor)
            factors = new
        if all(len(h) == 2 for h in factors):
            break
    assert len(factors) == D and all(len(h) == 2 for h in factors)
    roots = sorted(F.neg(F.mul(h[0], F.inv(h[1]))) for h in factors)
    assert len(set(roots)) == D
    assert all(F.pow(r, D) == F.integer(unit) for r in roots)
    return roots


def lift_root(p, g, D, unit, root, precision):
    """One exact Hensel digit at a time; all intermediate roots are verified."""
    F = Unramified(p, g, 1)
    inverse_derivative = F.inv(F.mul(F.integer(D), F.pow(root, D - 1)))
    w = tuple(root)
    for t in range(1, precision):
        W = Unramified(p, g, t + 1)
        error = W.sub(W.pow(w, D), W.integer(unit))
        assert all(x % (p ** t) == 0 for x in error)
        error_digit = tuple((x // (p ** t)) % p for x in error)
        correction = F.neg(F.mul(error_digit, inverse_derivative))
        w = tuple(x + p ** t * d for x, d in zip(w, correction))
        assert W.pow(w, D) == W.integer(unit)
    return w


class Ramified:
    """W[pi]/(pi^D-p), represented in the basis theta^a pi^b."""
    def __init__(self, W, D):
        self.W, self.D = W, D
        self.zero = (W.zero,) * D
        self.one = (W.one,) + (W.zero,) * (D - 1)
    def integer(self, n):
        return (self.W.integer(n),) + (self.W.zero,) * (self.D - 1)
    def add(self, a, b):
        return tuple(self.W.add(x, y) for x, y in zip(a, b))
    def mul(self, a, b):
        out = [self.W.zero] * self.D
        for i, x in enumerate(a):
            if x == self.W.zero:
                continue
            for j, y in enumerate(b):
                if y == self.W.zero:
                    continue
                value = self.W.mul(x, y)
                position = i + j
                if position >= self.D:
                    position -= self.D
                    value = self.W.mul(value, self.W.integer(self.W.p))
                out[position] = self.W.add(out[position], value)
        return tuple(out)
    def pow(self, a, n):
        value = self.one
        while n:
            if n & 1:
                value = self.mul(value, a)
            n >>= 1
            if n:
                a = self.mul(a, a)
        return value
    def polynomial(self, a, coefficients):
        value = self.zero
        for c in reversed(coefficients):
            value = self.add(self.mul(value, a), self.integer(c))
        return value
    def pi_power_times_unit(self, valuation, unit):
        quotient, remainder = divmod(valuation, self.D)
        result = [self.W.zero] * self.D
        result[remainder] = self.W.mul(self.W.integer(self.W.p ** quotient), unit)
        return tuple(result)


def small_parameters(D):
    p = 2
    while D % p == 0 or any(p % t == 0 for t in range(2, math.isqrt(p) + 1)):
        p += 1
    if D == 1:
        f = 1
    else:
        modulus = D * (p - 1)
        f, power = 1, p % modulus
        while power != 1:
            power = power * p % modulus
            f += 1
    assert p <= D + 1 and f < D * p
    assert (p ** f - 1) % (D * (p - 1)) == 0
    return p, f


def main():
    started = time.monotonic()
    oracle_path = HERE / "polynomial_oracles.json"
    oracle_data = json.loads(oracle_path.read_text())
    oracles = {(r["D"], r["a"], r["b"]): [int(x) for x in r["coefficients_low_to_high"]]
               for r in oracle_data["polynomials"]}
    results = []
    field_fixtures = []
    for D in range(1, 13):
        p, f = small_parameters(D)
        g = irreducible_fixture(p, f)
        assert irreducible(g, p)
        F = Unramified(p, g, 1)
        field_fixtures.append({"D": D, "p": p, "f": f, "g_low_to_high": g,
                               "rank": f * D, "irreducibility": "Rabin criterion PASS"})
        coefficients = oracles[D, 2, 3]
        assert len(coefficients) == D * D + 1 and coefficients[-1] == 1
        for variant in range(3):
            w = (4, 16, 32)[variant] + D
            expected = 0 if variant == 0 else (1 if variant == 1 else -1) * (1 << w)
            precision = w + 2
            W = Unramified(p, g, precision)
            R = Ramified(W, D)
            ys, root_records = [], []
            for b in (2, 3):
                unit, valuation = b, 0
                while unit % p == 0:
                    unit //= p
                    valuation += 1
                residue_roots = split_binomial(F, D, unit)
                chosen = residue_roots[variant % D]
                lifted = lift_root(p, g, D, unit, chosen, precision)
                y = R.pi_power_times_unit(valuation, lifted)
                assert R.pow(y, D) == R.integer(b)
                ys.append(y)
                root_records.append({"base": b, "valuation": valuation, "unit": unit,
                                     "residue_roots": residue_roots, "chosen_residue_root": chosen,
                                     "lifted_unit_root": lifted,
                                     "Dth_power_verified": True})
            theta = R.add(*ys)
            polynomial = coefficients
            if variant == 2:
                # Input roots 2^(D+1) and 3, with theta=root_D(2^(D+1))+2root_D(3).
                theta = R.add(R.pow(ys[0], D + 1), R.mul(R.integer(2), ys[1]))
                degree = len(coefficients) - 1
                polynomial = [c * 2 ** (degree - i) for i, c in enumerate(coefficients)]
            value = R.add(R.polynomial(theta, polynomial), R.integer(expected))
            assert value == R.integer(expected)
            scalar = value[0][0]
            recovered = scalar - W.modulus if 2 * scalar > W.modulus else scalar
            assert recovered == expected and abs(recovered) <= 1 << w
            results.append({
                "id": f"D{D:02}_variant{variant}", "D": D, "variant": variant,
                "p": p, "f": f, "rank": f * D, "g_low_to_high": g,
                "w": w, "precision_exponent": precision, "modulus": str(W.modulus),
                "oracle": "P_D(T)=Res_X(X^D-2,(T-X)^D-3); exact quotient-zero certificate",
                "input_roots": [[2 ** (D + 1) if variant == 2 else 2, D], [3, D]],
                "theta": "root0+2*root1" if variant == 2 else "root0+root1",
                "polynomial_coefficients_low_to_high": [str(c) for c in polynomial],
                "added_integer": str(expected), "root_records": root_records,
                "result_coordinates": value, "recovered_integer": str(recovered),
                "status": "PASS",
            })
    assert len(results) == 36
    out = {"date": "2026-12-02", "reviewer": "GPT-6 Astra Pro (OpenAI), /root/p01_recursion",
           "classification": "new explicit replacement experiments, not historical replay",
           "source_sha256": hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
           "oracle_sha256": hashlib.sha256(oracle_path.read_bytes()).hexdigest(),
           "python": sys.version, "case_count": len(results), "status": "PASS",
           "field_fixtures": field_fixtures, "results": results,
           "elapsed_seconds": time.monotonic() - started,
           "scope": "Exact fixed small-degree local-ring evaluation; irreducible fixtures enumerated and Rabin-verified; trace root splitting and Hensel lifting implemented; no general Shoup-construction runtime claim."}
    (HERE / "deterministic_local_results.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: out[k] for k in ("case_count", "status", "elapsed_seconds", "source_sha256")}), flush=True)


if __name__ == "__main__":
    main()
