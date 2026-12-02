#!/usr/bin/env python3
"""Floating-point consistency checks, not a rigorous numerical certificate.

Run: python checks/check_harmonic_packets.py
Dependencies: numpy, scipy. Output: certificates/harmonic_packets.json.
The finite packet is abstract; its points are not claimed arithmetic zeros.
"""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre

ROOT = Path(__file__).resolve().parents[1]
PACKET = [(0.20, 0.70, 2), (0.35, -1.10, 1), (-0.25, 0.70, 1), (0.0, 1.30, 2)]
SIGMA = 0.7

def target():
    total = 0.0
    for a, gamma, multiplicity in PACKET:
        if a == 0:
            term = np.exp(-SIGMA**2 * gamma**2 / 2)
        else:
            b = abs(a)
            term = quad(lambda t: np.exp(-SIGMA**2*t*t/2)*b /
                        (np.pi*((t-gamma)**2+b*b)), -np.inf, np.inf,
                        epsabs=2e-12, epsrel=2e-12)[0]
        total += multiplicity * term
    return total

def finite_trace(length, n):
    nodes, weights = roots_legendre(n)
    t, w = length*nodes, length*weights
    columns = []
    for a, gamma, multiplicity in PACKET:
        u = t-length if a > 0 else t+length
        for j in range(multiplicity):
            if a == 0:
                columns.append(((t+length)/(2*length))**j *
                               np.exp(-1j*gamma*t)/np.sqrt(2*length))
            else:
                columns.append(u**j*np.exp((a-1j*gamma)*u))
    v = np.asarray(columns).T
    weighted = np.sqrt(w)[:, None]*v
    gram = weighted.conj().T @ weighted
    difference = t[:, None]-t[None, :]
    kernel = np.exp(-difference**2/(2*SIGMA**2))/(np.sqrt(2*np.pi)*SIGMA)
    quadratic = (w[:, None]*v).conj().T @ kernel @ (w[:, None]*v)
    return float(np.trace(np.linalg.solve(gram, quadratic)).real), float(np.linalg.cond(gram))

def sign_values(epsilon, n=160):
    x, w = roots_legendre(n)
    density = np.exp(-1/(1-x*x))
    w = w*density
    w /= w.sum()
    a, separation = 0.3, 1.2
    result = {}
    for sign, name in [(1, 'equal_bumps'), (-1, 'opposite_bumps')]:
        value = 0.0
        for i, ci in enumerate([0.0, separation]):
            for j, cj in enumerate([0.0, separation]):
                coefficient = [1, sign][i]*[1, sign][j]
                distance = np.abs(ci-cj+epsilon*(x[:, None]-x[None, :]))
                value += -2*coefficient*np.sum(w[:, None]*w[None, :]*np.sinh(a*distance))
        result[name] = float(value)
    result['limiting_absolute_value'] = float(4*np.sinh(a*separation))
    assert result['equal_bumps'] < 0 < result['opposite_bumps']
    return result

def main():
    limit = target()
    rows = []
    for length in [8, 16, 32, 64]:
        value, condition = finite_trace(length, max(500, 24*length))
        rows.append({'L': length, 'trace': value, 'limit': limit,
                     'absolute_error': abs(value-limit), 'Gram_condition': condition})
    assert rows[-1]['absolute_error'] < rows[0]['absolute_error']
    assert rows[-1]['absolute_error'] < 0.08
    a, b = 0.2, 0.35
    result = {'status': 'floating-point consistency check; not a proof certificate',
              'packet': PACKET, 'sigma': SIGMA, 'finite_packet_rows': rows,
              'same_side_normalized_inner_product': 2*np.sqrt(a*b)/(a+b),
              'sign_counterexample': {str(e): sign_values(e) for e in [0.15, 0.05, 0.015]}}
    path = ROOT/'certificates'/'harmonic_packets.json'
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
