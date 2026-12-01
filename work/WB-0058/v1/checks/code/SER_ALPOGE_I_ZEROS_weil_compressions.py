#!/usr/bin/env python3
"""Certified arithmetic Weil compressions; no zero ordinates are input.

Series audit replay, 30 November 2026. Mathematical algorithm adapted from
the attached ZETA_HEAT program; source digest and modifications are recorded
in SER_ALPOGE_I_ZEROS_code_provenance.md. This version records the installed
FLINT binding version instead of asserting a fixed version.

Run:
    python check_weil_compressions.py --levels 1 2 3 --dps 100

The explicit formula, cubic hat correlation, primitive kernel, and all
error control are explained in arithmetic_compressions.md. python-flint
0.9.0 supplies outward Arb balls and certified complex integration.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import hashlib
import importlib.metadata
import json
import time
from flint import arb, acb, acb_series, arb_mat, ctx


def ball(q):
    if isinstance(q, Q):
        return arb(q.numerator) / q.denominator
    return arb(q)


def real_integral(fun, left, right):
    """All callbacks are meromorphic, with their possible poles enclosed."""
    value = acb.integral(fun, acb(ball(left)), acb(ball(right)),
                         rel_tol=arb(2) ** (-ctx.prec + 12),
                         abs_tol=arb(2) ** (-ctx.prec + 12),
                         depth_limit=30, eval_limit=200000)
    if not value.is_finite() or not value.imag.contains(0):
        raise ArithmeticError("integration did not certify a finite real ball")
    return value.real


def exp_antiderivative(k, c, x):
    x = ball(x)
    c = ball(c)
    polynomial = arb(0)
    for j in range(k + 1):
        polynomial += ((-1)**j * factorial(k) // factorial(k-j)) * x**(k-j) / c**(j+1)
    return (c*x).exp() * polynomial


def prime_power_table(level, mesh, count):
    # e^(2 level) < 2^(3 level), independently checked with a ball.
    ceiling = 2**(3*level)
    assert arb(2*level).exp() < ceiling
    prime = [True] * (ceiling + 1)
    prime[:2] = [False, False]
    for p in range(2, int(ceiling**0.5) + 1):
        if prime[p]:
            for n in range(p*p, ceiling+1, p):
                prime[n] = False
    result = []
    for p in range(2, ceiling+1):
        if not prime[p]:
            continue
        n = p
        while n <= ceiling:
            x = arb(n).log()
            if x < 2*level:
                index_integer = (x / ball(mesh)).floor().unique_fmpz()
                if index_integer is None:
                    raise ArithmeticError("prime-logarithm interval spans a mesh boundary")
                index = int(index_integer)
                if not (ball(index*mesh) < x < ball((index+1)*mesh)):
                    raise ArithmeticError("prime logarithm did not separate from mesh")
                assert 0 <= index < count
                result.append((n, p, index, x, arb(p).log()/arb(n).sqrt()))
            n *= p
    return result


def integral_tables(level):
    h = Q(1, 2**level)
    count = 2*level*2**level
    I, J = [], []
    for ell in range(count):
        left, right = ell*h, (ell+1)*h
        row_i, row_j = [], []
        for k in range(5):
            if ell == 0 and k == 0:
                row_i.append(None)
            elif ell == 0:
                row_i.append(real_integral(
                    lambda z, analytic, k=k:
                    (-z/2).exp()*z**(k-1)/(2*(-2*z).hypgeom_1f1(1, 2)),
                    left, right))
            else:
                row_i.append(real_integral(
                    lambda z, analytic, k=k:
                    (-z/2).exp()*z**k/(-(-2*z).expm1()),
                    left, right))
            row_j.append(sum(
                (exp_antiderivative(k, c, right) -
                 exp_antiderivative(k, c, left)) for c in (Q(1,2), Q(-1,2))))
        I.append(row_i)
        J.append(row_j)
    cancellation = real_integral(
        lambda z, analytic:
        -acb(3)/2*(-z/2).exp()*(-3*z/2).hypgeom_1f1(1,2)
        /(-2*z).hypgeom_1f1(1,2), Q(0), h)
    constant = (-(arb.pi().log()+arb.const_euler()) + cancellation
                - (1-(-2*ball(h)).exp()).log())
    return h, count, I, J, constant, prime_power_table(level, h, count)


def add_truncated(coeffs, shift, degree, scale, midpoint):
    """Add scale*(x+shift)_+^degree on one open mesh interval."""
    if midpoint + shift <= 0:
        return
    for k in range(degree+1):
        coeffs[k] += scale * comb(degree, k) * shift**(degree-k)


def even_polynomials(h, count, offset, primitive=False):
    """Return h_test(x)+h_test(-x), as exact interval polynomials."""
    d = offset*h
    rows = []
    weights = (1, -4, 6, -4, 1)
    for ell in range(count):
        mid = (ell+Q(1,2))*h
        coeffs = [Q(0)]*5
        for shift_index, weight in zip((2,1,0,-1,-2), weights):
            shift = shift_index*h
            if primitive:
                # Integral_0^d correlation(x-t)dt, then evenization:
                # B_primitive(x+d)-B_primitive(x-d).
                scale = Q(weight,24)/h**2
                add_truncated(coeffs, shift+d, 4, scale, mid)
                add_truncated(coeffs, shift-d, 4, -scale, mid)
            else:
                scale = Q(weight,6)/h**2
                add_truncated(coeffs, shift+d, 3, scale, mid)
                add_truncated(coeffs, shift-d, 3, scale, mid)
        rows.append(coeffs)
    return rows


def evaluate_polynomial(coeffs, x):
    value = arb(0)
    for c in reversed(coeffs):
        value = value*x+ball(c)
    return value


def weil_value(rows, I, J, constant, primes):
    h_zero = rows[0][0] / 2
    value = ball(h_zero)*constant
    for ell, coeffs in enumerate(rows):
        for k, c in enumerate(coeffs):
            if c:
                value += ball(c)*J[ell][k]
                if ell or k:
                    value -= ball(c)*I[ell][k]
    for n, p, ell, x, weight in primes:
        value -= weight*evaluate_polynomial(rows[ell], x)
    return value


def certify_ldl(matrix):
    """Build a midpoint preconditioner, then certify the full ball matrix.

    Resetting centers in the tentative LDL factor prevents artificial
    interval dependency growth. No conclusion uses that tentative factor
    until the outward congruence residual is strictly less than one.
    """
    dimension = matrix.nrows()
    lower = [[arb(0) for _ in range(dimension)] for _ in range(dimension)]
    pivots = []
    for k in range(dimension):
        pivot = matrix[k,k].mid() - sum(lower[k][j]**2*pivots[j] for j in range(k))
        if not pivot > 0:
            raise ArithmeticError(f"tentative LDL pivot {k} not positive: {pivot}")
        pivots.append(pivot.mid())
        lower[k][k] = arb(1)
        for i in range(k+1, dimension):
            value = (matrix[i,k].mid() -
                sum(lower[i][j]*lower[k][j]*pivots[j] for j in range(k)))/pivots[k]
            lower[i][k] = value.mid()
    L = arb_mat(lower)
    inverse_lower = L.inv()
    preconditioner = arb_mat(dimension,dimension)
    for i in range(dimension):
        for j in range(dimension):
            preconditioner[i,j] = inverse_lower[i,j]/pivots[i].sqrt()
    congruence = preconditioner*matrix*preconditioner.transpose()
    residual = sum(abs(congruence[i,j]-(1 if i==j else 0))
                   for i in range(dimension) for j in range(dimension))
    if not residual < 1:
        raise ArithmeticError(f"positive-definiteness residual inconclusive: {residual}")
    return pivots, residual, preconditioner, congruence


def completed_moments(maximum):
    ctx.cap = 2*maximum+1
    s = acb_series([acb("0.5"), acb(0,1)], 2*maximum+1)
    xi = (s-1)*(1+s/2).gamma()*(-s*arb.pi().log()/2).exp()*s.zeta()
    logarithm = (xi/xi[0]).log()
    values = []
    for k in range(1,maximum+1):
        value = -2*k*logarithm[2*k]
        assert value.imag.contains(0) and value.real > 0
        values.append(value.real)
    return values


def certify_level(level, maximum_moment):
    started = time.monotonic()
    h, count, I, J, constant, primes = integral_tables(level)
    maximum_offset = count-2
    gram_kernel, integrated_kernel = [], []
    for offset in range(maximum_offset+1):
        gram_kernel.append(weil_value(
            even_polynomials(h,count,offset), I,J,constant,primes))
        integrated_kernel.append(weil_value(
            even_polynomials(h,count,offset,True), I,J,constant,primes))
    assert integrated_kernel[0].contains(0)
    integrated_kernel[0] = arb(0)  # exact zero polynomial
    half_count = level*2**level
    nodes = [j for j in range(-half_count+1, half_count) if j]
    dimension = len(nodes)
    G = arb_mat(dimension, dimension)
    B = arb_mat(dimension, dimension)
    def g(k): return gram_kernel[abs(k)]
    def a(k): return integrated_kernel[k] if k>=0 else -integrated_kernel[-k]
    for i, ni in enumerate(nodes):
        for j, nj in enumerate(nodes):
            G[i,j] = g(nj-ni)-g(nj)-g(ni)+g(0)
            B[i,j] = a(nj-ni)-a(nj)+a(ni)
    # Exact symmetry/antisymmetry may have overlapping rather than
    # identical balls because repeated interval operations are independent.
    for i in range(dimension):
        assert B[i,i].contains(0)
        B[i,i] = arb(0)
        for j in range(i):
            assert (G[i,j]-G[j,i]).contains(0)
            assert (B[i,j]+B[j,i]).contains(0)
            G[j,i] = G[i,j]
            B[j,i] = -B[i,j]
    pivots, positive_residual, preconditioner, congruence = certify_ldl(G)
    inverse = G.inv()
    direct_matrix = inverse*B
    direct_compression_trace = -(direct_matrix*direct_matrix).trace()
    # This similarity has a Gram matrix enclosed very close to identity,
    # avoiding artificial nonnormal growth in repeated interval powers.
    transformed_B = preconditioner*B*preconditioner.transpose()
    A = congruence.inv()*transformed_B
    square = A*A
    compression_trace = -square.trace()
    assert compression_trace.overlaps(direct_compression_trace)
    full_moments = completed_moments(maximum_moment)
    full_trace = full_moments[0]
    defect = full_trace-compression_trace
    assert compression_trace > 0 and defect > 0
    inverse_sum_bound = sum(abs(inverse[i,j])
                            for i in range(dimension) for j in range(dimension))
    gram_sum_bound = sum(abs(G[i,j])
                         for i in range(dimension) for j in range(dimension))
    # For the real symmetric positive definite Gram matrix,
    # lambda_min >=1/||G^-1||_infty >=1/sum|G^-1_ij|.
    minimum_eigenvalue_lower = 1/inverse_sum_bound
    condition_upper = inverse_sum_bound*gram_sum_bound
    height_ceiling = (2/defect).sqrt()
    toeplitz_limit_lower = arb.pi()/defect.sqrt()
    jensen_limit_lower = 1/defect
    moment_records=[]
    power=square
    for k, full in enumerate(full_moments,1):
        finite = (-1)**k*power.trace()
        moment_defect=full-finite
        assert finite>0 and moment_defect>0
        height=((2/moment_defect).log()/(2*k)).exp()
        numerator=max(1,int(float(height)*1000))
        while not moment_defect < 2/(arb(numerator)/1000)**(2*k):
            numerator-=1
        while moment_defect < 2/(arb(numerator+1)/1000)**(2*k):
            numerator+=1
        moment_records.append({
            "k":k,"full_moment":str(full),"compressed_even_trace":str(finite),
            "defect":str(moment_defect),"height_threshold":str(height),
            "certified_height":f"{numerator}/1000",
            "certified_height_numerator":numerator})
        if k<maximum_moment:
            power=power*square
    best=max(moment_records,key=lambda r:r["certified_height_numerator"])
    record = {
        "level":level, "dimension":dimension, "support":[-level,level],
        "mesh":str(h), "dps":ctx.dps, "prime_power_count":len(primes),
        "largest_prime_power":max(n for n,p,ell,x,w in primes),
        "full_completed_trace":str(full_trace),
        "compression_trace":str(compression_trace),
        "direct_compression_trace":str(direct_compression_trace),
        "trace_defect":str(defect),
        "height_threshold_sqrt_2_over_D":str(height_ceiling),
        "toeplitz_scaled_limit_lower":str(toeplitz_limit_lower),
        "jensen_scaled_limit_lower":str(jensen_limit_lower),
        "positive_LDL_pivots":True,
        "positive_congruence_residual_sum":str(positive_residual),
        "gram_min_eigenvalue_lower_bound":str(minimum_eigenvalue_lower),
        "gram_condition_upper_bound":str(condition_upper),
        "kernel_gram":[str(x) for x in gram_kernel],
        "kernel_integrated":[str(x) for x in integrated_kernel],
        "seconds":round(time.monotonic()-started,3),
        "arithmetic":"python-flint " + importlib.metadata.version("python-flint") + " / Arb outward balls; acb.integral",
        "input_zeros":"none",
        "even_moment_certificates":moment_records,
        "best_moment_k":best["k"],
        "best_certified_height":best["certified_height"],
    }
    return record


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--levels",nargs="+",type=int,default=[1,2,3])
    parser.add_argument("--dps",type=int,default=100)
    parser.add_argument("--moments",type=int,default=10)
    parser.add_argument("--output",type=Path,
                        default=Path(__file__).with_name("weil_compression_certificate.json"))
    args=parser.parse_args()
    ctx.dps=args.dps
    destination=args.output
    records=[]
    if destination.exists():
        records=json.loads(destination.read_text()).get("records",[])
    for level in args.levels:
        print(f"Starting level {level} at {ctx.dps} decimal digits",flush=True)
        record=certify_level(level,args.moments)
        record["evaluation_program_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        records=[old for old in records if old["level"]!=level]+[record]
        records.sort(key=lambda item:item["level"])
        output={"proof":"Paper I, arithmetic evaluation and certificate sections",
                "current_program_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                "records":records}
        destination.write_text(json.dumps(output,indent=2)+"\n")
        print(f"PASS level {level}: dim={record['dimension']}; "
              f"D={record['trace_defect']}; "
              f"best certified height={record['best_certified_height']} "
              f"at k={record['best_moment_k']}",flush=True)


if __name__=="__main__":
    main()
