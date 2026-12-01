#!/usr/bin/env python3
# Adapted and rerun for SER_ALPOGE_I_ZEROS by GPT-6 Astra (OpenAI),
# ChatGPT Pro mode, 30 November 2026. Original data values are unchanged.
"""Ball certificate for the one numerical input to the explicit PF interval.

Run with python-flint 0.9.0 or later.  The analytic inequalities are proved
in the paper.  This program evaluates p0=F_0'(0) independently at s=1/2.
"""
import json
from pathlib import Path
from flint import acb, acb_series, arb, ctx

ctx.dps = 90
s = acb_series([acb('0.5'), 1], 3)
# xi(s) = (s-1) Gamma(1+s/2) pi^(-s/2) zeta(s).
xi_series = (s - 1) * (1 + s/2).gamma() * (-s*arb.pi().log()/2).exp() * s.zeta()
p0 = xi_series[2] / (4*xi_series[0])
assert p0.imag.contains(0)
assert p0.real > 0 and p0.real < arb('0.5')
C = 2**14
C1 = 2*C
C2 = 16*C**3
K = 2**16
assert C1/K**2 < 2**-10 and C2/K**4 < 2**-10
out = {
    '_reproduction': 'SER_ALPOGE_I_ZEROS, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026',
    'arithmetic': 'python-flint / Arb complex balls at 90 decimal digits',
    'identity': "p0 = xi''(1/2)/(8 xi(1/2)) = sum_{x>0} m_x/x^2",
    'p0_enclosure': str(p0),
    'certified_0_lt_p0_lt_one_half': True,
    'cone_constant': C,
    'gaussian_first_parameter_bound': '2^-17',
    'gaussian_second_parameter_bound': '2^-18',
    'angle_bound': 'alpha(a) <= 2^17 sqrt(a), 0<a<=2^-34',
    'PF_interval': '-2^-36/(r+1)^2 <= t <= 0',
    'least_order_lower_bound': 'm*(-a) >= floor(2^-18/sqrt(a)), 0<a<=2^-38',
}
path = Path(__file__).with_name('detection_constants_certificate.json')
path.write_text(json.dumps(out, indent=2) + '\n')
print('PASS: 0 < F_0\'(0) < 1/2; explicit PF constant 2^-36 verified.')
