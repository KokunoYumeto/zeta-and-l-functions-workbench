# Reproduction for SER_ALPOGE_I_ZEROS, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026.
# Original supplied program SHA256: ad681b67c5b4ed2e93a8f7e50d8d8b03d5312b3a6d1e165e22728349d730bc7f
# Mathematical algorithms preserved; output destinations passed explicitly.
"""Rigorous heat-contour certificates from the xi function, without zero lists.

Run: python3 workbench/checks/certify_heat_contour.py
The enclosed Newton sums use certified Arb integration of H_0'/H_0.
Boundary lower bounds cover entire edge segments, not sampled points.
The elementary kernel majorant in the paper gives |H_t-H_0| <= |t|
and |partial_z H_t| < 1 for |t|<=1 and |Im z|<=1/4.
"""
from pathlib import Path
import argparse
import hashlib
import json
import time

import flint
from flint import acb, acb_series, arb, ctx


def xi_heat(z):
    s = acb(arb(1)/2) + acb(0, arb(1)/2)*z
    return (s-1)*(-s*arb.pi().log()/2).exp()*(1+s/2).gamma()*s.zeta()/8


def logarithmic_derivative(z, analytic):
    s = acb(arb(1)/2) + acb(0, arb(1)/2)*z
    ze = acb_series([s, 1], 2).zeta()
    # All functions here are meromorphic and evaluation at a pole returns
    # a non-finite ball, satisfying acb.integral's analytic callback contract.
    return acb(0, arb(1)/2)*(1/(s-1)-arb.pi().log()/2
                              +(1+s/2).digamma()/2+ze[1]/ze[0])


def boundary_certificate(vertices, eta):
    total = 0
    deepest = 0
    lower = None
    edges = []
    for a, b in zip(vertices, vertices[1:]+vertices[:1]):
        stack = [(arb(0), arb(1), 0)]
        count = 0
        edge_min = None
        while stack:
            left, right, depth = stack.pop()
            mid = (left+right)/2
            par = arb(mid, (right-left)/2)
            value = abs(xi_heat(a+(b-a)*par))
            if value > eta:
                count += 1
                deepest = max(deepest, depth)
                low = value.lower()
                if edge_min is None or low < edge_min:
                    edge_min = low
            else:
                assert depth < 22, 'Boundary enclosure did not resolve'
                stack.extend([(left, mid, depth+1), (mid, right, depth+1)])
        total += count
        if lower is None or edge_min < lower:
            lower = edge_min
        edges.append({'start': str(a), 'end': str(b), 'pieces': count,
                      'modulus_lower': str(edge_min)})
    return {'edge_segments': edges, 'pieces': total,
            'maximum_subdivision_depth': deepest,
            'computed_modulus_lower': str(lower),
            'certified_rational_modulus_lower': str(eta)}


def run(dps, height, moments):
    ctx.dps = dps
    width = arb(2)*height
    eta = arb('1e-6') if height == 20 else arb('1e-14')
    radius = arb('1e-8') if height == 20 else arb('1e-16')
    vertices = [acb(0, '-0.25'), acb(width, '-0.25'),
                acb(width, '0.25'), acb(0, '0.25')]
    boundary = boundary_certificate(vertices, eta)
    length = 2*width+1
    A = length/(2*arb.pi()*(eta-radius))
    tol = arb('1e-20')
    sums = []
    # Rescale to w=(z-height)/height to condition the Hankel determinant.
    for j in range(moments):
        def integrand(z, analytic):
            return logarithmic_derivative(z, analytic)*((z-height)/height)**j
        integral = acb(0)
        for a, b in zip(vertices, vertices[1:]+vertices[:1]):
            pieces = 2*height if a.imag == b.imag else 1
            for part in range(pieces):
                left = a+(b-a)*arb(part)/pieces
                right = a+(b-a)*arb(part+1)/pieces
                value = acb.integral(integrand, left, right, abs_tol=tol,
                                     rel_tol=tol, eval_limit=300000,
                                     depth_limit=60)
                assert value.is_finite(), (height, j, str(left), str(right))
                integral += value
        sums.append(integral/acb(0, 2*arb.pi()))
        print('height', height, 'dps', dps, 'moment', j, str(sums[-1]), flush=True)
    expected = 1 if height == 20 else 8
    assert sums[0].real.contains(expected)
    assert sums[0].imag.contains(0)
    assert abs(sums[0]-expected) < arb('0.000001')
    result = {'dps': dps, 'positive_ordinate_height': height,
              'heat_rectangle_real': ['0', str(2*height)],
              'heat_rectangle_imag': ['-1/4', '1/4'],
              'boundary': boundary, 'complex_time_radius': str(radius),
              'perturbed_boundary_lower': str(eta-radius),
              'uniform_spatial_derivative_upper': '1',
              'logarithmic_derivative_integral_bound_A': str(A),
              'rescaled_newton_sums': [str(s) for s in sums],
              'enclosed_count_with_multiplicity': expected,
              'no_indexed_zero_input': True}
    brackets = [(28, 29)] if height == 20 else [
        (28, 29), (42, 43), (50, 51), (60, 61),
        (65, 66), (75, 76), (81, 82), (86, 87)]
    bracket_values = []
    for left, right in brackets:
        vl, vr = xi_heat(acb(left)), xi_heat(acb(right))
        assert vl.imag.contains(0) and vr.imag.contains(0)
        assert vl.real*vr.real < 0
        bracket_values.append({'left': left, 'right': right,
                               'left_value': str(vl), 'right_value': str(vr)})
    assert len(brackets) == expected
    result['real_sign_change_brackets'] = bracket_values
    result['all_enclosed_zeros_simple'] = True
    if len(brackets) > 1:
        assert all(brackets[j+1][0]-brackets[j][1] >= 4
                   for j in range(len(brackets)-1))
        result['strict_heat_center_separation_lower'] = '4'
    if moments >= 2*expected-1:
        from flint import acb_mat
        matrix = acb_mat([[sums[i+j] for j in range(expected)]
                          for i in range(expected)])
        det = matrix.det()
        assert det.real > 0 and det.imag.contains(0)
        result['rescaled_full_hankel_determinant'] = str(det)
        result['all_enclosed_zeros_simple'] = True
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--dps', type=int, default=80)
    parser.add_argument('--height', type=int, choices=[20, 45], default=20)
    parser.add_argument('--moments', type=int, default=1)
    parser.add_argument('--output', default=None)
    args = parser.parse_args()
    start = time.monotonic()
    record = run(args.dps, args.height, args.moments)
    result = {'method': 'Whole-edge complex ball enclosures and argument-principle Newton integrals',
              'python_flint_version': flint.__version__,
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'kernel_bound_reference': 'The paper, explicit contour certificate',
              'record': record, 'elapsed_seconds': time.monotonic()-start}
    out = Path(args.output) if args.output else Path(__file__).resolve().parents[1]/'certificates'/f'heat_contour_height_{args.height}.json'
    out.write_text(json.dumps(result, indent=2)+'\n')
    print('PASS:', out, flush=True)
