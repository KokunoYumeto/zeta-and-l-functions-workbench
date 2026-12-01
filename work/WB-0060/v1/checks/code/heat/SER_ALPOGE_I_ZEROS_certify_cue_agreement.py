# Adapted for SER_ALPOGE_I_ZEROS, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026.
"""Arb certificate for the adjacent sine-process label agreement.

This implementation represents the finite Fourier Taylor map in the
orthonormal shifted-Legendre basis. The exact monomial integrals are computed
from factorials, so no numerical quadrature enters the certificate.
Run: python certify_cue_agreement.py --output cue_agreement_recomputed.json
Expected: PASS and an enclosure strictly inside (0.66654660183721072003,
0.66654660183721072008).
"""
import argparse
import json
from math import factorial, prod
from flint import arb, arb_mat, ctx


def double_factorial(n):
    return prod(range(n, 0, -2))


def legendre_moment(k, n):
    if k < n or (k - n) % 2:
        return arb(0)
    denominator = 2**k * double_factorial(k-n) * double_factorial(k+n+1)
    return arb(2*n+1).sqrt() * factorial(k) / denominator


def gap_probability(length, degree):
    coefficients = [arb(1)]
    for k in range(1, degree+1):
        coefficients.append(coefficients[-1] * (2*arb.pi()*length) / k)
    moments = [[legendre_moment(k, n) for k in range(degree+1)]
               for n in range(degree+1)]
    determinant = arb(1)
    for parity in (0, 1):
        indices = list(range(parity, degree+1, 2))
        rank = len(indices)
        transform = arb_mat(rank, rank)
        for i, m in enumerate(indices):
            for j in range(i, rank):
                n = indices[j]
                entry = sum(((-1)**((k-parity)//2) * coefficients[k]
                             * moments[m][k] * moments[n][k]
                             for k in range(max(m, n), degree+1, 2)), arb(0))
                transform[i,j] = transform[j,i] = entry
        gram = length * (transform * transform.transpose())
        for i in range(rank):
            for j in range(rank):
                gram[i,j] = int(i == j) - gram[i,j]
        determinant *= gram.det()
    radius = arb.pi() * length / 2
    taylor_bound = radius.exp() * radius**(degree+1) / factorial(degree+1)
    trace_bound = length * taylor_bound * (2+taylor_bound)
    determinant_bound = trace_bound * (1+length+length*(1+taylor_bound)**2).exp()
    enclosure = determinant + arb(0, determinant_bound.upper())
    assert enclosure > 0 and enclosure < 1
    return enclosure, {
        'length': length, 'finite_determinant': str(determinant),
        'Taylor_uniform_error': str(taylor_bound),
        'trace_norm_error': str(trace_bound),
        'determinant_error': str(determinant_bound),
        'gap_probability': str(enclosure),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='cue_agreement_recomputed.json')
    parser.add_argument('--degree', default=110, type=int)
    parser.add_argument('--digits', default=180, type=int)
    args = parser.parse_args()
    ctx.dps = args.digits
    gaps, records = [], []
    for n in range(1, 8):
        gap, record = gap_probability(n, args.degree)
        gaps.append(gap)
        records.append(record)
    odd_sum = sum(((-1)**k * gaps[k] for k in range(7)), arb(0))
    even_sum = odd_sum - gaps[6]
    lower = (1-2*odd_sum).lower()
    upper = (1-2*even_sum).upper()
    assert lower > arb('0.66654660183721072003')
    assert upper < arb('0.66654660183721072008')
    data = {'_reproduction': 'SER_ALPOGE_I_ZEROS, 2026-11-30; same-model arithmetic rerun', 'basis': 'orthonormal Legendre polynomials on [-1/2,1/2]',
            'degree': args.degree, 'digits': args.digits,
            'records': records, 'agreement_lower': str(lower),
            'agreement_upper': str(upper), 'certified': True}
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
        f.write('\n')
    print('PASS: rigorous adjacent-agreement enclosure')
    print('lower:', lower)
    print('upper:', upper)
