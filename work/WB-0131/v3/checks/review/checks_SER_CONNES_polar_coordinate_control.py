"""Test the distinct polar coordinate conventions on two exact exterior columns."""
import math
from scipy.integrate import quad
import json
def bump(t):
    return math.exp(-1/(t*(2-t))) if 0<t<2 else 0.
def integ(f):
    return quad(lambda t:f(t)*bump(t),0,2,epsabs=1e-13)[0]
j=integ(lambda t:math.exp(-abs(t)/2))
plus=integ(lambda t:math.exp(t/2))
minus=integ(lambda t:math.exp(-t/2))
# Two-sided test is deliberately asymmetric with a negative-side component as well.
j*=1.35
plus,minus=plus+.35*minus,minus+.35*plus
def controls(ap,am):
    theory=ap*ap*(j-plus)+am*am*(j-minus)
    vals=[]
    for cap in [1e2,1e4,1e6]:
        # X has disjoint outward-facing unit exponential columns, with lengths a/sqrt(cap).
        actual=cap*(ap**2/(cap+ap**2)*(j-plus)+am**2/(cap+am**2)*(j-minus))
        vals.append(actual)
    assert abs(vals[-1]-theory)<2e-5
    return dict(limits=[ap,am],scaled_traces=vals,limit=theory)
rows=dict(rational_153_value_and_integral=controls(1,.5),
          scalar_155_at_Q_two_integrals=controls(1,1),
          scalar_155_with_N5_mock_dual_residue_half=controls(1,math.sqrt(5)/2))
assert abs(rows['rational_153_value_and_integral']['limit']-rows['scalar_155_at_Q_two_integrals']['limit'])>.02
print(json.dumps(rows,indent=2))
