"""Independent arithmetic checks from p05 statement-only input.

No target proof, source folder, or other agent record is read by this script.
The checks are illustrative finite searches, not substitutes for the proofs.
"""
from fractions import Fraction
from itertools import product
from sympy import isprime


def valuation(n, p=3):
    n = abs(n)
    assert n
    out = 0
    while n % p == 0:
        out += 1
        n //= p
    return out


def h3(n):
    n = Fraction(n)
    v = valuation(n.numerator) - valuation(n.denominator)
    u = n / Fraction(3) ** v
    residue = (u.numerator * pow(u.denominator, -1, 9)) % 9
    return v % 3, {1: 0, 8: 0, 2: 1, 7: 1, 4: 2, 5: 2}[residue]


def q3cube(n):
    return n == 0 or h3(n) == (0, 0)


def predicted_local_image(D):
    a, b = h3(D)
    if a == 0:
        return {(0, 0)} if b == 0 else {(0, j) for j in range(3)}
    if a == 1:
        return set(product(range(3), repeat=2))
    return {(j * a % 3, j * b % 3) for j in range(3)}


def local_tests():
    out = []
    for e, u in product(range(3), [1, 2, 4, 5, 7, 8]):
        D = 3 ** e * u
        hd = h3(D)
        seen = {(0, 0), hd, ((-hd[0]) % 3, (-hd[1]) % 3)}
        witnesses = {}
        for Y in range(-3 ** 7, 3 ** 7 + 1):
            if Y + D and q3cube(Y * (Y + D)):
                value = h3(Y + D)
                seen.add(value)
                witnesses.setdefault(value, Y)
        expected = predicted_local_image(D)
        assert seen == expected, (D, seen, expected)
        out.append((D, hd, sorted(seen)))
    return out


def cubic_nonresidue(p, a):
    return pow(a, (p - 1) // 3, p) != 1


def sample_rank_one():
    for a in range(11, 5000, 90):
        if not isprime(a):
            continue
        for b in range(11, 5000, 90):
            p3 = 27000 * a + b
            if b != a and isprime(b) and isprime(p3):
                k = a * b * p3
                x, y = Fraction(120 * k, b), 4 * k * (Fraction(2 * p3, b) - 1)
                assert y * y == x ** 3 + 16 * k ** 2
                return {'a': a, 'b': b, 'p3': p3, 'k': k, 'P': [str(x), str(y)]}
    return None


def sample_rank_two():
    # m=n=0: H^-=Q(zeta_3), with the two extra Kummer coordinates.
    candidates_b = [b for b in range(31, 100000, 90)
                    if isprime(b) and cubic_nonresidue(b, 2)
                    and not cubic_nonresidue(b, 3)]
    for a in range(41, 100000, 90):
        if not isprime(a):
            continue
        t = 54000 * a
        for b in candidates_b:
            ps = [a, b, t + b, t - b, 2 * t - b, t // 2 - b]
            if len(set(ps)) != 6 or min(ps) <= 0:
                continue
            if not all(isprime(p) for p in ps[2:]):
                continue
            q = ps[2]
            if cubic_nonresidue(q, 2) or not cubic_nonresidue(q, 3):
                continue
            k = 1
            for p in ps:
                k *= p
            uP, vP = Fraction(-t * ps[2], 60), Fraction(ps[3] * ps[5], 30)
            uQ, vQ = Fraction(-ps[3] * ps[4], 60), Fraction(b * ps[2], 60)
            for u, v in [(uP, vP), (uQ, vQ)]:
                assert u * v * (u + v) == k
                x, y = 4 * k / v, 4 * k * (2 * u + v) / v
                assert y * y == x ** 3 + 16 * k ** 2
            lam = Fraction(-b * ps[4], ps[3] * ps[5])
            assert lam * (lam - 1) == k * Fraction(30, ps[3] * ps[5]) ** 3
            return {'a': a, 'b': b, 'primes': ps, 'k': k,
                    'lambda': str(lam), 'h3_k': h3(k)}
    return None


def moving_matrices():
    rank_one = [(1, 1, 1)]
    rank_two = [(1, 1, 1, 1, 1, 1), (0, -1, 1, 1, 2, 0), (0, 0, 1, 0, 1, 1)]
    bases = [[(1, 1, 1), (1, 0, 2)],
             [(1, 1, 1, 1, 1, 1), (1, 2, 1, 0, 2, 0), (2, 0, 0, 1, 1, 2)]]
    answer = []
    for mat, base in [(rank_one, bases[0]), (rank_two, bases[1])]:
        kernel = {v for v in product(range(3), repeat=len(mat[0]))
                  if all(sum(x * y for x, y in zip(v, row)) % 3 == 0 for row in mat)}
        span = {tuple(sum(c * vec[j] for c, vec in zip(cs, base)) % 3
                      for j in range(len(mat[0])))
                for cs in product(range(3), repeat=len(base))}
        assert kernel == span
        answer.append({'matrix': mat, 'kernel_order': len(kernel), 'basis': base})
    return answer


if __name__ == '__main__':
    import json
    print(json.dumps({'local_3_checks': local_tests(),
                      'moving_matrices': moving_matrices(),
                      'rank_one_sample': sample_rank_one(),
                      'rank_two_sample': sample_rank_two()}, indent=2))
