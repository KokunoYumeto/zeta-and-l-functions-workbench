"""Certify class polynomials independently from reduced forms and the j series.

Run after cm_elimination.py: python3 class_polynomials_intervals.py
Requires mpmath. All analytic operations use outward interval arithmetic at
110 decimal digits. The 90-term error is enclosed BEFORE multiplication,
exponentiation, and rounding. Each resulting coefficient box contains just
one integer and has imaginary interval containing zero. CM algebraic
integrality then identifies that integer exactly. PARI's independently
computed class polynomials are only compared AFTER this reconstruction.
"""
from pathlib import Path
import json, math
from mpmath import iv

iv.dps = 110
HERE = Path(__file__).resolve().parent
expected = json.loads((HERE / 'cm_elimination_output.json').read_text())['class_polynomials']
N = 90
tail = 2 * iv.mpf(91)**4 / iv.mpf(200)**91
error = iv.mpc([-tail.b, tail.b], [-tail.b, tail.b])
sig1 = [0] * (N + 1)
sig3 = [0] * (N + 1)
for d in range(1, N + 1):
    for n in range(d, N + 1, d):
        sig1[n] += d
        sig3[n] += d**3

def reduced_forms(d):
    ans = []
    for a in range(1, math.isqrt(abs(d)//3) + 1):
        for b in range(-a, a + 1):
            if (b*b - d) % (4*a):
                continue
            c = (b*b - d)//(4*a)
            if a > c or math.gcd(math.gcd(a, b), c) != 1:
                continue
            if (abs(b) == a or a == c) and b < 0:
                continue
            ans.append([a, b, c])
    return ans

def singular_modulus(d, a, b):
    q = iv.exp(iv.pi * iv.mpc(-iv.sqrt(-d), -b) / a)
    assert abs(q).b < iv.mpf(1)/200
    s1 = iv.mpc(0)
    s3 = iv.mpc(0)
    power = iv.mpc(1)
    for n in range(1, N + 1):
        power *= q
        s1 += iv.mpf(sig1[n])/n * power
        s3 += sig3[n] * power
    # sigma_3(n) <= n^4 and sigma_1(n)/n <= n^4. For n>=91,
    # the ratio of successive n^4/200^n is <1/2, proving tail.
    return (1 + 240*(s3 + error))**3 * iv.exp(24*(s1 + error)) / q

rows = []
for rec in expected:
    d = rec['D']
    forms = reduced_forms(d)
    poly = [iv.mpc(1)]
    for a, b, c in forms:
        j = singular_modulus(d, a, b)
        new = [iv.mpc(0)] * (len(poly) + 1)
        for k, v in enumerate(poly):
            new[k] -= j*v
            new[k+1] += v
        poly = new
    integers = []
    boxes = []
    for z in poly:
        base = int(z.real.mid)
        candidates = [n for n in (base-1, base, base+1)
                      if z.real.a > n-iv.mpf('0.25') and z.real.b < n+iv.mpf('0.25')]
        assert len(candidates) == 1, (d, z)
        assert z.imag.a <= 0 <= z.imag.b, (d, z)
        integers.append(candidates[0])
        boxes.append({'real': str(z.real), 'imaginary': str(z.imag)})
    assert integers == rec['coeffs'], (d, integers, rec['coeffs'])
    rows.append({'discriminant': d, 'reduced_primitive_forms': forms,
                 'integer_coefficients_ascending': integers, 'coefficient_boxes': boxes})

# A deliberately displaced claimed coefficient must fail the same box test.
z = poly[0]
wrong = integers[0] + 1
assert not (z.real.a > wrong-iv.mpf('0.25') and z.real.b < wrong+iv.mpf('0.25'))
out = {'precision_decimal_digits': 110, 'terms': N, 'universal_tail_bound': str(tail),
       'class_polynomials_verified': len(rows), 'wrong_coefficient_control_rejected': True,
       'rows': rows}
(HERE/'class_polynomials_intervals_output.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps({k: v for k,v in out.items() if k != 'rows'}, sort_keys=True))
