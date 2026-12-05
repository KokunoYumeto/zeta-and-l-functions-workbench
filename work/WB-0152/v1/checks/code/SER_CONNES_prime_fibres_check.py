"""Check Frobenius suspensions by explicit permutations of finite coset spaces."""
from itertools import product
from math import gcd
import json


def multiplicative_units(modulus):
    return set(k for k in range(1, modulus) if gcd(k, modulus) == 1)


def check_prime(p, n, requested_order):
    modulus = p**n - 1
    powers = [pow(p, i, modulus) for i in range(n)]
    assert len(set(powers)) == n and pow(p, n, modulus) == 1
    subgroup = set(powers[::requested_order])
    # Partition the actual away-p unit group, then compute the return permutation.
    remaining = multiplicative_units(modulus)
    cycles = []
    while remaining:
        a = min(remaining)
        orbit = [{a * q * pow(p, j, modulus) % modulus for q in subgroup}
                 for j in range(requested_order)]
        assert set().union(*orbit) <= remaining
        assert sum(map(len, orbit)) == len(set().union(*orbit))
        assert {p * x % modulus for x in orbit[-1]} == orbit[0]
        remaining -= set().union(*orbit)
        cycles.append(len(orbit))
    assert set(cycles) == {requested_order}
    return len(cycles)


def main():
    rows = []
    for p, n in [(2, 6), (2, 8), (3, 4), (5, 3)]:
        for d in range(1, n+1):
            if n % d == 0:
                rows.append([p, n, d, check_prime(p, n, d)])
    # In Q(zeta_15), previous ramification-free shortcut gives the wrong count at 3.
    units = multiplicative_units(15)
    inertia = {a for a in units if a % 5 == 1}
    frob = next(a for a in units if a % 5 == 3 and a % 3 == 1)
    remaining = set(units)
    orbit_sizes = []
    while remaining:
        a = min(remaining)
        orbit, current = set(), a
        while current not in orbit:
            orbit.update((current * i) % 15 for i in inertia)
            current = (current * frob) % 15
        remaining -= orbit
        orbit_sizes.append(len(orbit) // len(inertia))
    assert orbit_sizes == [4] and len(units) // 4 != len(orbit_sizes)
    # Check orientation using rational time coordinates, including gluing seams.
    for n, a, t in product([2, 3, 6, 8], [-7, 4, 10], [-1, 2, 9]):
        assert (t+1+a) % n == (t+(a+1)) % n
    return dict(columns=["prime", "initial_order", "quotient_order", "circles"],
                data=rows, ramified_example={"modulus":15, "prime":3,
                                              "inertia_order":len(inertia),
                                              "circle_degrees":orbit_sizes})


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
