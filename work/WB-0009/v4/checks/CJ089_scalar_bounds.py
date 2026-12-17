#!/usr/bin/env python3
r"""Exact rational certificates for the three scalar bounds in the paper.

Run: python CJ089_scalar_bounds.py

Only Python's standard library is needed. No zero ordinate, floating-point
evaluation, special-function library or external data is used.

For \(y\in[1,2]\), set \(z=(y-1)/(y+1)\). The logarithm equals
\(2\sum_{j\ge0}z^{2j+1}/(2j+1)\); the omitted positive tail is at most
\(2z^{2n+1}/((2n+1)(1-z^2))\). Powers of two reduce other arguments
to this interval. Alternating arctangent sums and
\(\pi=16\arctan(1/5)-4\arctan(1/239)\) certify \(\pi>31/10\).
"""

from fractions import Fraction as Q
from math import isqrt
import json


def reduced_log_bounds(y, terms=16):
    assert 1 <= y <= 2
    z = (y - 1) / (y + 1)
    lo = 2 * sum((z ** (2*j + 1) / (2*j + 1) for j in range(terms)), Q(0))
    tail = 2 * z ** (2*terms + 1) / ((2*terms + 1) * (1-z*z))
    return lo, lo + tail


def log_bounds(x, terms=16):
    x = Q(x)
    assert x > 0
    power = 0
    while x >= 2:
        x /= 2
        power += 1
    while x < 1:
        x *= 2
        power -= 1
    lo, hi = reduced_log_bounds(x, terms)
    l2, u2 = reduced_log_bounds(Q(2), terms)
    if power >= 0:
        return lo + power*l2, hi + power*u2
    return lo + power*u2, hi + power*l2


def atan_bounds(x, terms=8):
    x = Q(x)
    assert 0 < x < 1
    partial = sum(((-1)**j * x**(2*j+1) / (2*j+1)
                   for j in range(terms)), Q(0))
    next_term = x**(2*terms+1) / (2*terms+1)
    if terms % 2:
        return partial-next_term, partial
    return partial, partial+next_term


def primes_through(n):
    return [p for p in range(2, n+1)
            if all(p % q for q in range(2, 1 + isqrt(p)))]


def outward_decimal(q, places=12, upper=False):
    denominator = 10**places
    numerator = (q.numerator*denominator)//q.denominator
    if upper and Q(numerator, denominator) < q:
        numerator += 1
    sign = '-' if numerator < 0 else ''
    numerator = abs(numerator)
    whole, fractional = divmod(numerator, denominator)
    return f'{sign}{whole}.{fractional:0{places}d}'


def main():
    prime_power_count = 0
    finite_upper = Q(0)
    for p in primes_through(1000):
        logarithm_upper = log_bounds(p)[1]
        power = p
        while power <= 1000:
            finite_upper += logarithm_upper/(power*power)
            prime_power_count += 1
            power *= p
    tail_upper = (log_bounds(1000)[1] + 1)/1000
    total_upper = finite_upper + tail_upper
    harmonic = sum((Q(1,j) for j in range(1,7)), Q(0))
    euler_lower = harmonic-log_bounds(7)[1]
    a_lo,a_hi = atan_bounds(Q(1,5))
    b_lo,b_hi = atan_bounds(Q(1,239))
    pi_lower = 16*a_lo-4*b_hi
    pi_upper = 16*a_hi-4*b_lo
    assert pi_lower > Q(31,10)
    log_two_pi_lower = log_bounds(Q(31,5))[0]
    checks = {
        'prime_power_count_is_193': prime_power_count == 193,
        'finite_sum_plus_tail_below_0.57687': total_upper < Q(57687,100000),
        'finite_sum_plus_tail_below_three_fifths': total_upper < Q(3,5),
        'euler_constant_lower_bound_above_one_half': euler_lower > Q(1,2),
        'pi_lower_bound_above_31_over_10': pi_lower > Q(31,10),
        'log_two_pi_lower_bound_above_nine_fifths': log_two_pi_lower > Q(9,5),
    }
    if not all(checks.values()):
        raise ArithmeticError(checks)
    result = {
        'method': 'exact rational arithmetic; positive logarithm-series tails and alternating arctangent tails',
        'logarithm_terms': 16,
        'arctangent_terms': 8,
        'prime_power_terms': prime_power_count,
        'finite_sum_upper_decimal': outward_decimal(finite_upper, upper=True),
        'tail_upper_decimal': outward_decimal(tail_upper, upper=True),
        'sum_and_tail_upper_decimal': outward_decimal(total_upper, upper=True),
        'euler_constant_lower_decimal': outward_decimal(euler_lower),
        'pi_lower_decimal': outward_decimal(pi_lower),
        'pi_upper_decimal': outward_decimal(pi_upper, upper=True),
        'log_two_pi_lower_decimal': outward_decimal(log_two_pi_lower),
        'checks': checks,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
