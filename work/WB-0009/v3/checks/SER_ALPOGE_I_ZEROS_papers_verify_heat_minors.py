"""Exact polynomial checks for the finite simplicity paper, 1 December 2026.
AI-produced: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
CC0. Dependencies: Python 3 and python-flint. No zero data are inputs.
The tested determinant is formed from Newton sums of the actual polynomial
exp(-t d^2/dz^2) prod_i (z-c_i)^m_i, then exactly interpolated.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod
from flint import fmpz_poly, fmpz_mat


def partitions(n, least=1):
    if n == 0:
        yield ()
    for first in range(least, n+1):
        for rest in partitions(n-first, first):
            yield (first,)+rest


def heat_coeffs(pol, t):
    n = pol.degree()
    return [sum(int(pol[j+2*k])*factorial(j+2*k)//(factorial(j)*factorial(k))*(-t)**k
                for k in range((n-j)//2+1)) for j in range(n+1)]


def newton(coeff, upto):
    n = len(coeff)-1
    assert coeff[-1] == 1
    p = [n]
    for j in range(1, upto+1):
        v = -sum(coeff[n-l]*p[j-l] for l in range(1, min(j,n)+1) if l != j)
        if j <= n:
            v -= j*coeff[n-j]
        p.append(v)
    return p


def interpolate(values):
    """Integer equally spaced interpolation, returned in the monomial basis."""
    dif = list(values)
    out = [Q(0)]*len(values)
    basis = [Q(1)]
    for j in range(len(values)):
        for k,b in enumerate(basis):
            out[k] += dif[0]*b
        dif = [dif[k+1]-dif[k] for k in range(len(dif)-1)]
        nxt = [Q(0)]*(len(basis)+1)
        for k,b in enumerate(basis):
            nxt[k] -= j*b/(j+1)
            nxt[k+1] += b/(j+1)
        basis = nxt
    return out


def C(m,a):
    return m**a*prod((m-l)**(a-l) for l in range(1,a)) if a else 1


def predicted(ms,cs,k):
    v = sum(sorted(h for m in ms for h in range(m))[:k])
    lead = 0
    for aa in product(*(range(m+1) for m in ms)):
        if sum(aa) != k or sum(a*(a-1)//2 for a in aa) != v:
            continue
        lead += prod(C(m,a) for m,a in zip(ms,aa))*prod(
            (cs[j]-cs[i])**(2*aa[i]*aa[j]) for i in range(len(ms)) for j in range(i+1,len(ms)))
    return v, 2**v*lead


nparts = nminors = 0
saved = {}
for n in range(1,9):
    for ms in partitions(n):
        cs = list(range(len(ms)))
        pol = fmpz_poly([1])
        for c,m in zip(cs,ms):
            pol *= fmpz_poly([-c,1])**m
        maxdeg = n*(n-1)//2
        samples = [newton(heat_coeffs(pol,t),2*n-2) for t in range(maxdeg+2)]
        dets = []
        for k in range(1,n+1):
            deg = k*(k-1)//2
            vals = [int(fmpz_mat([[p[i+j] for j in range(k)] for i in range(k)]).det()) for p in samples[:deg+1]]
            coeff = interpolate(vals)
            v = next(i for i,c in enumerate(coeff) if c)
            ev,el = predicted(ms,cs,k)
            assert (v,coeff[v]) == (ev,el), (ms,k,v,coeff[v],ev,el)
            # Independent point beyond the interpolation nodes detects a wrong degree or Newton recurrence.
            point = maxdeg+1
            observed = int(fmpz_mat([[samples[point][i+j] for j in range(k)] for i in range(k)]).det())
            assert sum(c*point**j for j,c in enumerate(coeff)) == observed
            dets.append(coeff)
            nminors += 1
        if ms in [(1,3),(2,2),(2,)]:
            saved[ms] = dets
        if len(ms)<n:
            r=len(ms)
            d_r = dets[r-1][0]
            qprime = [prod(c-d for j,d in enumerate(cs) if j!=i) for i,c in enumerate(cs)]
            slope = 2*d_r*sum(m*(m-1)*qp**2 for m,qp in zip(ms,qprime))
            assert dets[r][1] == slope
        nparts += 1
    print('degree',n,'all partitions and heat-minor orders/coefficient checks PASS',flush=True)
assert (nparts,nminors)==(66,416)
# The single double root has D_2=8t; a factor-of-two error must be rejected.
assert saved[(2,)][1] == [Q(0),Q(8)]
assert saved[(2,)][1] != [Q(0),Q(4)]
# The partition (1,3) has center multiplicities reversed relative to z^3(z-1),
# but reflection preserves every squared Vandermonde determinant.
assert saved[(1,3)][:3] == [[Q(4)],[Q(3),Q(96)],[Q(0),Q(36),Q(864),Q(9216)]]
assert [next(c for c in row if c) for row in saved[(2,2)]] == [4,4,32,64]
for ms in [(1,3),(2,2)]:
    print('partition',ms,'determinants (ascending t coefficients):')
    for row in saved[ms]: print(' ',[str(x) for x in row])
print('PASS: 66 partitions, 416 principal minors; exact extra-point controls; first negative minor slopes; false leading-coefficient control rejected.')
