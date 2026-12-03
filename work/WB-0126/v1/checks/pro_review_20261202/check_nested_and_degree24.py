#!/usr/bin/env python3
"""Explicit replacement fixtures for E_CXB_08_RIT, not historical-code replay.

GPT-6 Astra Pro (OpenAI), 2 December 2026.
Only Python standard library and python-flint (proven fmpz.is_prime) are used.
Run from any directory; input and output are relative to this script.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import random
import time

import flint
from flint import fmpz

HERE = Path(__file__).resolve().parent
SEED = 202612020509


class Circuit:
    def __init__(self):
        self.gates = []

    def emit(self, *gate):
        self.gates.append(list(gate))
        return len(self.gates) - 1

    def integer(self, n):
        return self.emit("int", n)

    def add(self, a, b):
        return self.emit("add", a, b)

    def mul(self, a, b):
        return self.emit("mul", a, b)

    def neg(self, a):
        return self.mul(self.integer(-1), a)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def root(self, a, d):
        assert d > 0 and d % 2 == 1
        return self.emit("root", a, d)

    def div(self, a, b):
        return self.emit("div", a, b)

    def power(self, a, exponent):
        assert exponent >= 0
        answer = self.integer(1)
        while exponent:
            if exponent & 1:
                answer = self.mul(answer, a)
            exponent >>= 1
            if exponent:
                a = self.mul(a, a)
        return answer


def build_fixtures():
    fixtures = []

    def append(name, c, output, expected, oracle, **extra):
        fixtures.append(dict(id=name, gates=c.gates, output=output,
                             expected=expected, exact_oracle=oracle, **extra))

    def base_identity(sign=1):
        c = Circuit()
        t = c.root(c.integer(2), 3)
        s = c.add(c.sub(c.mul(t, t), t), c.integer(1))
        rad = c.mul(c.integer(9), c.sub(t, c.integer(1)))
        if sign < 0:
            rad = c.neg(rad)
        root = c.root(rad, 3)
        out = c.sub(root, s) if sign > 0 else c.add(root, s)
        return c, out

    c, out = base_identity()
    append("nested_cubic_identity", c, out, 0,
           "For t^3=2, (t^2-t+1)^3=9(t-1); uniqueness of real cube root.")
    c, out = base_identity()
    append("nested_cubic_plus_one", c, c.add(out, c.integer(1)), 1,
           "Previous exact identity plus one.")
    c, out = base_identity(-1)
    append("negative_cubic_identity", c, out, 0,
           "Odd root changes sign in the previous exact identity.")
    c = Circuit()
    out = c.root(c.add(c.root(c.integer(-32), 5), c.integer(2)), 7)
    append("zero_radicand_after_negative_root", c, out, 0,
           "Real fifth root of -32 is -2; outer seventh root of zero is zero.")
    c = Circuit()
    t = c.root(c.integer(2), 3)
    out = c.sub(c.root(c.power(t, 3), 3), t)
    append("collapsed_local_degree", c, out, 0,
           "Unique real cube root of t^3 is t.")
    c = Circuit()
    out = c.sub(c.root(c.root(c.integer(2), 3), 3), c.root(c.integer(2), 9))
    append("two_cubic_roots_equal_ninth_root", c, out, 0,
           "Both real quantities have ninth power 2.")
    c = Circuit()
    t = c.root(c.integer(-243), 5)
    out = c.add(c.root(c.power(t, 3), 3), c.integer(3))
    append("negative_integer_chain", c, out, 0,
           "Real fifth root of -243 is -3, and real cube root of (-3)^3 is -3.")
    c = Circuit()
    t = c.root(c.integer(2), 3)
    out = c.sub(t, c.integer(1))
    append("nonzero_algebraic_unit", c, out, "nonzero",
           "(t-1)(t^2+t+1)=1 when t^3=2.", unit_root_gate=t)
    c = Circuit()
    huge_degree = 2 ** 90 + 1
    seven = c.integer(7)
    out = c.sub(c.root(c.power(seven, huge_degree), huge_degree), seven)
    append("binary_91_bit_root_degree", c, out, 0,
           "Unique odd real root of 7^d is 7; 7^d is a repeated-squaring DAG.")
    for sign in [1, -1]:
        c, out = base_identity()
        value = sign * 2 ** 190
        out = c.add(out, c.integer(value))
        append("bounded_integer_" + ("positive" if sign > 0 else "negative"),
               c, out, value, "Exact zero identity plus the promised integer.",
               promised_w=190)
    c = Circuit()
    lhs = c.root(c.div(c.integer(2), c.integer(-3)), 3)
    rhs = c.div(c.root(c.integer(18), 3), c.integer(3))
    append("defined_division_negative_denominator", c, c.add(lhs, rhs), 0,
           "Real cube root of -2/3 is -cube_root(18)/3; all denominators are nonzero.",
           scope="new defined-division corollary")
    assert len(fixtures) == 12
    return fixtures


def evaluate(circuit, p):
    values = []
    for gate in circuit:
        op = gate[0]
        if op == "int":
            value = gate[1] % p
        elif op == "add":
            value = (values[gate[1]] + values[gate[2]]) % p
        elif op == "mul":
            value = values[gate[1]] * values[gate[2]] % p
        elif op == "root":
            d = gate[2]
            assert math.gcd(d, p * (p - 1)) == 1
            value = pow(values[gate[1]], pow(d, -1, p - 1), p)
            assert pow(value, d, p) == values[gate[1]]
        elif op == "div":
            assert values[gate[2]] != 0
            value = values[gate[1]] * pow(values[gate[2]], -1, p) % p
        else:
            raise AssertionError(op)
        values.append(value)
    return values


def fraction_pair(circuit, output):
    """Produce a division-free numerator/denominator DAG, retaining sharing."""
    result = Circuit()
    pairs = []
    for gate in circuit:
        op = gate[0]
        if op == "int":
            pair = result.integer(gate[1]), result.integer(1)
        else:
            a, b = pairs[gate[1]]
            if op == "root":
                d = gate[2]
                pair = result.root(result.mul(a, result.power(b, d - 1)), d), b
            else:
                c, d = pairs[gate[2]]
                if op == "add":
                    pair = result.add(result.mul(a, d), result.mul(c, b)), result.mul(b, d)
                elif op == "mul":
                    pair = result.mul(a, c), result.mul(b, d)
                elif op == "div":
                    pair = result.mul(a, d), result.mul(b, c)
                else:
                    raise AssertionError(op)
        pairs.append(pair)
    numerator, denominator = pairs[output]
    return dict(gates=result.gates, numerator=numerator, denominator=denominator)


def cubic_exact_oracles():
    def add(a, b):
        return tuple(x + y for x, y in zip(a, b))

    def mul(a, b):
        result = [0, 0, 0]
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                q, r = divmod(i + j, 3)
                result[r] += x * y * 2 ** q
        return tuple(result)

    s = (1, -1, 1)
    cube_minus_rad = add(mul(mul(s, s), s), (9, -9, 0))
    unit_product = mul((-1, 1, 0), (1, 1, 1))
    assert cube_minus_rad == (0, 0, 0)
    assert unit_product == (1, 0, 0)
    return dict(quotient="Z[t]/(t^3-2)", cubic_identity_remainder=cube_minus_rad,
                unit_product=unit_product)


def proven_primes(count, bits, residue, modulus, odd_degree_lcm, seed):
    rng = random.Random(seed)
    primes, candidates = [], 0
    seen = set()
    while len(primes) < count:
        n = 2 ** (bits - 1) + rng.getrandbits(bits - 1)
        n += (residue - n) % modulus
        if n.bit_length() != bits or n in seen:
            continue
        candidates += 1
        if math.gcd(odd_degree_lcm, n * (n - 1)) != 1:
            continue
        # This FLINT predicate proves primality; it is not is_probabprime.
        if not fmpz(n).is_prime():
            continue
        assert n % modulus == residue
        seen.add(n)
        primes.append(n)
    return primes, candidates


class Quadratic:
    """F_p[i], i^2=-1, for p=3 mod 4; exact integer arithmetic."""
    def __init__(self, p):
        assert p % 4 == 3
        self.p = p

    def add(self, z, w):
        p = self.p
        return (z[0] + w[0]) % p, (z[1] + w[1]) % p

    def mul(self, z, w):
        p = self.p
        return ((z[0] * w[0] - z[1] * w[1]) % p,
                (z[0] * w[1] + z[1] * w[0]) % p)

    def power(self, z, n):
        answer = (1, 0)
        while n:
            if n & 1:
                answer = self.mul(answer, z)
            n >>= 1
            if n:
                z = self.mul(z, z)
        return answer

    def sqrt(self, z, negative):
        p = self.p
        a, b = z
        if z == (0, 0):
            root = (0, 0)
        elif b == 0:
            if pow(a, (p - 1) // 2, p) == 1:
                root = (pow(a, (p + 1) // 4, p), 0)
            else:
                root = (0, pow(-a % p, (p + 1) // 4, p))
        else:
            norm = (a * a + b * b) % p
            assert norm and pow(norm, (p - 1) // 2, p) == 1
            norm_root = pow(norm, (p + 1) // 4, p)
            half = (p + 1) // 2
            c_square = (a + norm_root) * half % p
            if pow(c_square, (p - 1) // 2, p) != 1:
                c_square = (a - norm_root) * half % p
            assert c_square and pow(c_square, (p - 1) // 2, p) == 1
            c = pow(c_square, (p + 1) // 4, p)
            root = c, b * pow(2 * c, -1, p) % p
        if negative:
            root = (-root[0] % p, -root[1] % p)
        assert self.mul(root, root) == z
        return root

    def root24(self, integer, signs):
        assert self.p % 48 == 47 and len(signs) == 3
        z = (pow(integer, pow(3, -1, self.p - 1), self.p), 0)
        intermediates = [z]
        for negative in signs:
            z = self.sqrt(z, negative)
            intermediates.append(z)
        assert self.power(z, 24) == (integer % self.p, 0)
        return z, intermediates

    def polynomial(self, coefficients, z):
        result = (0, 0)
        for coefficient in reversed(coefficients):
            result = self.add(self.mul(result, z), (coefficient % self.p, 0))
        return result


def main():
    started = time.monotonic()
    fixtures = build_fixtures()
    degree_lcm = math.lcm(*(g[2] for f in fixtures for g in f["gates"] if g[0] == "root"))
    division = fixtures[-1]
    division["division_free_fraction_pair"] = fraction_pair(division["gates"], division["output"])
    primes, candidates = proven_primes(40, 200, 527, 840, degree_lcm, SEED)
    nested_runs = []
    for p in primes:
        evaluations = []
        assert p > 2 ** 191
        for fixture in fixtures:
            all_values = evaluate(fixture["gates"], p)
            value = all_values[fixture["output"]]
            expected = fixture["expected"]
            if expected == "nonzero":
                t = all_values[fixture["unit_root_gate"]]
                assert value != 0 and value * (t * t + t + 1) % p == 1
            else:
                assert value == expected % p
            record = dict(id=fixture["id"], residue=str(value), outcome="PASS")
            if "promised_w" in fixture:
                recovered = value if value <= p // 2 else value - p
                assert recovered == expected
                record["balanced_recovered_integer"] = str(recovered)
            if "division_free_fraction_pair" in fixture:
                pair = fixture["division_free_fraction_pair"]
                values = evaluate(pair["gates"], p)
                a, b = values[pair["numerator"]], values[pair["denominator"]]
                assert b != 0 and a * pow(b, -1, p) % p == value
                record["translated_numerator"] = str(a)
                record["translated_denominator"] = str(b)
            evaluations.append(record)
        nested_runs.append(dict(prime=str(p), bits=p.bit_length(), evaluations=evaluations))
    oracle_path = HERE / "polynomial_oracles.json"
    oracles = json.loads(oracle_path.read_text())["polynomials"]
    selected = [next(o for o in oracles if (o["D"], o["a"], o["b"]) == key)
                for key in [(24, 2, 3), (24, 3, 5)]]
    flat_primes, flat_candidates = proven_primes(25, 160, 47, 48, 3, SEED + 1)
    rng = random.Random(SEED + 2)
    degree24_runs = []
    for p in flat_primes:
        field = Quadratic(p)
        configurations = []
        for configuration in range(8):
            roots, details = {}, []
            for b in [2, 3, 5]:
                signs = [bool(rng.getrandbits(1)) for _ in range(3)]
                root, chain = field.root24(b, signs)
                roots[b] = root
                details.append(dict(base=b, signs=signs, root=root, square_root_chain=chain))
            checks = []
            for oracle in selected:
                z = field.add(roots[oracle["a"]], roots[oracle["b"]])
                value = field.polynomial(oracle["coefficients_low_to_high"], z)
                perturbation = field.add(value, (1, 0))
                assert value == (0, 0) and perturbation == (1, 0)
                checks.append(dict(oracle=oracle["id"], residue=value,
                                   plus_one_residue=perturbation, outcome="PASS"))
            configurations.append(dict(index=configuration, roots=details, checks=checks))
        degree24_runs.append(dict(prime=str(p), bits=p.bit_length(), configurations=configurations))
    result = dict(
        reviewer="GPT-6 Astra Pro (OpenAI); separate mode/effort not exposed",
        provenance="New explicit replacement suites; original workbench fixtures unavailable. Not historical-code replay.",
        date="2026-12-02", seed=SEED, python_flint_version=flint.__version__,
        primality="FLINT fmpz.is_prime: proven primality, not probable-prime testing; no exported formal prime certificate",
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        polynomial_oracle_sha256=hashlib.sha256(oracle_path.read_bytes()).hexdigest(),
        exact_cubic_oracles=cubic_exact_oracles(),
        nested=dict(fixture_count=len(fixtures), prime_count=len(primes),
                    modular_evaluation_count=len(fixtures) * len(primes),
                    prime_bits=200, residue=527, modulus=840, candidate_count=candidates,
                    root_degree_lcm=str(degree_lcm), fixtures=fixtures, runs=nested_runs),
        degree24=dict(prime_count=len(flat_primes), prime_bits=160, residue=47, modulus=48,
                      candidate_count=flat_candidates, configurations_per_prime=8,
                      configuration_count=200, root_equation_checks=600,
                      annihilating_identity_checks=400, plus_one_checks=400,
                      oracle_ids=[o["id"] for o in selected], runs=degree24_runs),
        scope="Exact modular core, root-choice invariance, fraction-pair translation and integer recovery. Does not test an unspecified-constant X sampler.",
        elapsed_seconds=time.monotonic() - started, outcome="PASS")
    output = HERE / "nested_and_degree24_results.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ["source_sha256", "elapsed_seconds", "outcome"]}))
    print("12 fixtures x 40 proven 200-bit primes = 480 nested evaluations; 25 proven 160-bit primes x 8 configurations = 200 degree-24 configurations, all PASS")


if __name__ == "__main__":
    main()
