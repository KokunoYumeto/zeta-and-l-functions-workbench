#!/usr/bin/env python3
# Adapted and rerun for SER_ALPOGE_I_ZEROS by GPT-6 Astra (OpenAI),
# ChatGPT Pro mode, 30 November 2026. Original data values are unchanged.
"""Check only the scalar transfer from the cited height 3*10^12.

The published finite-packet result is an external input, not verified by
this program. No new zero search or arithmetic matrix calculation occurs.
"""
from fractions import Fraction
from math import factorial
from pathlib import Path
import hashlib
import json
from flint import arb, ctx

ctx.dps = 100
height = 3 * 10**12
exp_lower = sum((Fraction(12, 5)**j / factorial(j) for j in range(13)), Fraction())
assert exp_lower > 11
assert 11**12 > height
assert Fraction(707, 500)**2 < 2
assert arb.pi() > arb(157)/50
assert Fraction(5367, 1000)**2 > Fraction(144, 5)
lower_coefficient = 2 * Fraction(707, 500) * Fraction(157, 50) / Fraction(5367, 1000)
assert lower_coefficient > Fraction(33, 20)
assert Fraction(height**2, 2) == 45 * 10**23
actual_bound = (2*arb(2).sqrt()*arb.pi()/3)*height/arb(height).log().sqrt()
assert actual_bound > 165 * 10**10

path = Path(__file__).resolve()
receipt = {
    '_reproduction': 'SER_ALPOGE_I_ZEROS, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026',
    "scope": "Scalar consequences only; cited simplicity through height is an external input",
    "height": str(height),
    "precision_decimal_digits": 100,
    "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    "exact_checks": {
        "exp_12_over_5_taylor_through_12_gt_11": True,
        "11_power_12_gt_height": True,
        "log_height_lt_144_over_5": True,
        "sqrt2_gt_707_over_500": True,
        "pi_gt_157_over_50": True,
        "sqrt_144_over_5_lt_5367_over_1000": True,
        "toeplitz_lower_coefficient_gt_33_over_20": True,
        "jensen_lower_exact": str(Fraction(height**2, 2)),
    },
    "toeplitz_transfer_ball": str(actual_bound),
    "displayed_conclusions": {
        "toeplitz_and_window_limit_strictly_gt": "1650000000000",
        "jensen_limit_strictly_gt": "4500000000000000000000000",
    },
}
out = path.with_name("external_height_growth_certificate.json")
out.write_text(json.dumps(receipt, indent=2)+"\n")
print(json.dumps(receipt, indent=2))
