#!/usr/bin/env python3
# Adapted and rerun for SER_ALPOGE_I_ZEROS by GPT-6 Astra (OpenAI),
# ChatGPT Pro mode, 30 November 2026. Original data values are unchanged.
"""Scalar interval checks for the multiplicity and global-growth bounds.

The arithmetic height is taken from the existing exact-rational certificate;
no zero ordinate is an input. Every decimal claim below is checked as a
strict inequality in Arb arithmetic.
"""
import hashlib
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path
from flint import arb, ctx

ctx.dps = 100
HERE = Path(__file__).resolve().parent
INPUT = HERE.parent/'SER_ALPOGE_I_ZEROS_weil_replay.json'
receipt = json.loads(INPUT.read_text())
record = next(r for r in receipt['records'] if r['level'] == 6)
cutoff = 1000
sieve = [True]*(cutoff+1)
sieve[0] = sieve[1] = False
for p in range(2, isqrt(cutoff)+1):
    if sieve[p]:
        for n in range(p*p, cutoff+1, p):
            sieve[n] = False
finite = arb(0)
terms = 0
for p in range(2, cutoff+1):
    if sieve[p]:
        n = p
        while n <= cutoff:
            finite += arb(p).log()/(n*n)
            terms += 1
            n *= p
tail = (arb(cutoff).log()+1)/cutoff
assert finite+tail < arb(3)/5
harmonic6 = sum(arb(1)/j for j in range(1,7))
gamma_lower = harmonic6-arb(7).log()
assert gamma_lower > arb(1)/2
assert (2*arb.pi()).log() > arb(9)/5
T = arb('97.632')
# This is the displayed upper from the existing order-three receipt.
U = arb('2.309270917e-12')
moment = next(x for x in record['even_moment_certificates'] if x['k'] == 3)
assert arb(moment['defect']) < U
assert Fraction('2.309270917e-12') < 2/Fraction('97.632')**6
assert U < 2/T**6
small = arb.pi()*T/arb(2).sqrt()
large = (arb(16)/3).exp()*arb.pi()*(arb(10)/3).sqrt()/4
assert small > arb('216.88')
assert large > arb('297')
assert large > small
assert Fraction('97.632')**2/2 == Fraction('4766.003712')
output = {
    '_reproduction': 'SER_ALPOGE_I_ZEROS, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026',
 'description':'Scalar proof constants for the actual-zeta global detecting limits; no zero ordinate input.',
 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'height_receipt_sha256':hashlib.sha256(INPUT.read_bytes()).hexdigest(),
 'dps':ctx.dps,
 'euler_sum_cutoff':cutoff,
 'prime_power_terms':terms,
 'finite_euler_sum':str(finite),
 'euler_sum_tail_upper':str(tail),
 'minus_zeta_log_derivative_at2_upper':str(finite+tail),
 'euler_gamma_lower_from_H6_minus_log7':str(gamma_lower),
 'log_2pi':str((2*arb.pi()).log()),
 'certified_simple_height':'97.632',
 'small_multiplicity_toeplitz_lower':str(small),
 'multiplicity_at_least4_toeplitz_lower':str(large),
 'strict_toeplitz_limit_lower':'216.88',
 'strict_jensen_limit_lower':'4766.003712',
 'all_checks_passed':True,
}
(HERE/'global_growth_certificate.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps(output,indent=2))
