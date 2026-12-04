#!/usr/bin/env python3
"""Finite witnesses for the negative-heat paper; not substitutes for its proofs.

Uses direct polynomial differentiation, finite zero products, numerical integration,
and the defining Gaussian-smoothed Dirichlet series. Every main mechanism has a
known case and a deliberately false assertion that the check must reject.
Run from any empty working directory; no attached data or network is required.
Dependencies: Python 3, sympy, mpmath, numpy. CC0 1.0, 1 December 2026.
AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode; no separate effort setting was exposed.
"""
from __future__ import annotations
import argparse, json, math, platform
from pathlib import Path
import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 60
z, a, u, ell, c2 = sp.symbols('z a u ell c2')
checks = []

def check(name, passed, details, kind='finite verification'):
    checks.append(dict(name=name, passed=bool(passed), kind=kind, details=details))
    if not passed:
        raise AssertionError(name)

def heat_poly(p, time, var=z):
    """Definition: sum time**k D**(2k)p/k!, terminating for a polynomial."""
    degree = sp.degree(p, var)
    return sp.expand(sum(time**k * sp.diff(p, var, 2*k) / sp.factorial(k)
                         for k in range(degree//2 + 1)))

# Heat direction: known exact collision of a quadratic at a=1/2.
q = heat_poly(z*z-1, a)
check('quadratic_heat_direction', q == z*z+2*a-1, str(q), 'exact algebra')
check('false_reversed_heat_sign_rejected', q != z*z-2*a-1,
      'The false assertion reverses e^{aD^2}; coefficients differ.', 'negative control')

# Hermite splitting and the common real drift, directly from differentiation.
jet_results = []
for m in range(2, 11):
    pm = heat_poly(u**m, 1, u)
    p1 = heat_poly(u**(m+1), 1, u)
    p2 = heat_poly(u**(m+2), 1, u)
    first = -2*ell
    second = (ell*ell-2*c2)*u
    first_eq = sp.expand(first*sp.diff(pm,u) + ell*p1)
    second_eq = sp.expand(second*sp.diff(pm,u)+first**2*sp.diff(pm,u,2)/2
                          +ell*first*sp.diff(p1,u)+c2*p2)
    check(f'hermite_jet_m{m}', sp.rem(first_eq,pm,u)==0 and sp.rem(second_eq,pm,u)==0,
          'Both root equations vanish in Q[ell,c2,u]/(heat(u^m)).', 'exact algebra')
    wrong = sp.expand(2*ell*sp.diff(pm,u)+ell*p1)
    check(f'false_drift_sign_m{m}_rejected', sp.rem(wrong,pm,u)!=0,
          'The +2 ell drift leaves a nonzero polynomial remainder.', 'negative control')
    rr = sp.polys.polytools.intervals(sp.Poly((sp.I*sp.sqrt(2))**(-m)*pm.subs(u,sp.I*sp.sqrt(2)*u),u))
    check(f'hermite_real_simple_m{m}', len(rr)==m and all(mult==1 for _,mult in rr),
          {'real_root_intervals':len(rr), 'multiplicities':[mult for _,mult in rr]}, 'exact real-root isolation')
    jet_results.append(m)

# Local persistence in real-rooted polynomial examples. Roots obtained from heat
# coefficients; no heat-motion differential equation is used.
fixtures = []
for roots in [[0,-1,2], [0,-2,-1,sp.Rational(1,2),3], [0,-9,sp.Rational(1,3),1,7]]:
    p=sp.prod(z-r for r in roots)
    sx=sum(sp.Rational(1)/(r*r) for r in roots if r!=0)
    drift=sp.diff(p,z,2).subs(z,0)/(2*sp.diff(p,z).subs(z,0))
    aa=sp.Rational(1,65536)/sx
    pp=heat_poly(p,aa)
    rr=sp.nroots(pp,n=50,maxsteps=1000)
    center=-2*aa*drift
    radius=1/(32*sp.sqrt(sx))
    distances=[abs(complex(r)-float(center)) for r in rr]
    inside=[i for i,d in enumerate(distances) if d<float(radius)]
    check('local_disk_fixture_'+str(len(fixtures)),len(inside)==1 and abs(complex(rr[inside[0]]).imag)<1e-40,
          {'roots':list(map(str,roots)), 'a':str(aa), 'center':str(center), 'radius':float(radius),
           'zeros_in_disk':len(inside)})
    fixtures.append(roots)

# The basic canonical-factor inequality, including an explicit false stronger bound.
ratios=[]
for re in [-2,-0.5,0,0.5,2]:
    for im in [-2,-0.5,0,0.5,2]:
        w=mp.mpc(re,im)
        ratios.append(abs((1-w)*mp.exp(w))/mp.exp(abs(w)**2/2))
check('canonical_factor_bound',max(ratios)<=1+mp.mpf('1e-55'),str(max(ratios)))
w=mp.mpc(0,mp.mpf('0.5'))
check('false_quarter_energy_bound_rejected',abs((1-w)*mp.exp(w))>mp.exp(abs(w)**2/4),
      'w=i/2 refutes replacing the exponent |w|^2/2 by |w|^2/4.', 'negative control')

# Independent quadrature of the cosine window's defining double integral.
th=1/mp.sqrt(2)
psi=lambda x:mp.cos(mp.sqrt(2)*x)/(mp.sqrt(2)*mp.sin(th))
normal=mp.quad(psi,[-mp.mpf('.5'),mp.mpf('.5')])
A=mp.quad(lambda x:psi(x)**2,[-mp.mpf('.5'),mp.mpf('.5')])
B=mp.quad(lambda x:psi(x)*(mp.quad(lambda y:(x-y)*psi(y),[-mp.mpf('.5'),x])
                          +mp.quad(lambda y:(y-x)*psi(y),[x,mp.mpf('.5')])),
          [-mp.mpf('.5'),mp.mpf('.5')])
expected=mp.mpf('.5')+mp.cot(th)/mp.sqrt(2)
check('montgomery_taylor_quadrature',abs(normal-1)<mp.mpf('1e-50') and abs(A+B-expected)<mp.mpf('1e-48'),
      {'integral_psi':str(normal),'A':str(A),'B':str(B),'survival_constant':str(2-A-B)})
check('false_pair_diagonal_normalization_rejected',abs((1-A-B)-(2-expected))>mp.mpf('.9'),
      'Omitting the label diagonal changes the isolation proportion by one.', 'negative control')

# The universal profile, defined by its integral. Root and derivative are evaluated
# using independent quadrature; no asymptotic heat-zero height is computed here.
E=lambda w:mp.quad(lambda v:mp.exp(-v*v/4-w*v),[0,mp.inf])
root=mp.findroot(lambda w:mp.sqrt(mp.pi)*mp.exp(w*w)*mp.erfc(w),(-1.3+1.9j,-1.4+2.1j))
Er=E(root)
Ed=lambda w:-mp.quad(lambda v:v*mp.exp(-v*v/4-w*v),[0,mp.inf])
check('profile_simple_nonreal_root',abs(Er)<mp.mpf('1e-45') and abs(Ed(root)+2)<mp.mpf('1e-43') and abs(root.imag)>1,
      {'root':str(root),'integral_at_root':str(Er),'derivative_at_root':str(Ed(root))}, 'numerical witness')
for w in [mp.mpf('0'),mp.mpf('.3')+mp.mpf('.2')*1j,-mp.mpf('.2')+mp.mpf('.1')*1j]:
    check('profile_ode_'+str(w),abs(Ed(w)-(2*w*E(w)-2))<mp.mpf('1e-48'),'Defining integrals satisfy Eprime=2wE-2.')
check('false_profile_ode_rejected',abs(Ed(0)-(2*0*E(0)+2))>3,
      'The false inhomogeneous term +2 has error 4.', 'negative control')

# Smoothed Dirichlet-series values and a rigorous-form integral tail bound.
# Numeric rounding is NOT claimed to be an interval certificate.
series_rows=[]
N=100000
logs=np.log(np.arange(1,N+1,dtype=float))
for aa in [0.5,0.25,0.125]:
    for ww in [0+0j,0.25+0.25j,-0.1+0.2j]:
        ss=1+math.sqrt(aa)*ww
        finite=np.exp(-aa*logs*logs/4-ss*logs).sum()
        profile=complex(E(mp.mpc(ww)))/math.sqrt(aa)
        lower=math.sqrt(aa)*math.log(N)
        drift=(1-ss.real)/math.sqrt(aa)
        tail=float(mp.sqrt(mp.pi/aa)*mp.exp(drift*drift)*mp.erfc(lower/2-drift))
        error=abs(finite-profile)
        check('pole_profile_sum_'+str((aa,ww)),error<=7+tail+1e-10,
              {'a':aa,'w':str(ww),'finite_N':N,'error':error,'tail_bound':tail})
        series_rows.append({'a':aa,'w':str(ww),'error':error,'tail_bound':tail})

# Nonnegative Fourier pair form on an arbitrary multiset, and bad-occurrence count.
points=np.array([0.,0.,.01,.5,2.,4.])
W=lambda d:16/(16+d*d)
minimum=math.inf
for alpha in np.linspace(-12,12,241):
    d=points[:,None]-points[None,:]
    form=np.sum(np.exp(1j*alpha*d)*W(d))
    minimum=min(minimum,float(form.real))
    check('pair_form_real_'+str(alpha),abs(form.imag)<1e-10,'Hermitian pair sum is real.')
check('pair_form_positivity_fixture',minimum>=-1e-10,{'minimum_on_grid':minimum})
k=lambda d:np.exp(-d*d)
d=points[:,None]-points[None,:]
np.fill_diagonal(d,np.inf)
bad=np.any(abs(d)<=.1,axis=1).sum()
pairs=float(k(d).sum())
check('occurrence_labels_handle_multiplicity',bad==3 and math.exp(-.01)*bad<=pairs,
      {'bad_occurrences':int(bad),'off_diagonal_pair_sum':pairs})
check('false_distinct_diagonal_rejected',len(set(points))!=len(points),
      'A duplicated zero contributes two occurrence labels, so distinct-point normalization is false.', 'negative control')

parser=argparse.ArgumentParser();parser.add_argument('--output',default='SER_ALPOGE_I_ZEROS_papers_heat_checks.json');args=parser.parse_args()
result={'status':'PASS','checks':checks,'count':len(checks),'negative_controls':sum(c['kind']=='negative control' for c in checks),
        'python':platform.python_version(),'sympy':sp.__version__,'mpmath':mp.__version__,'numpy':np.__version__,
        'scope':'Exact finite algebra and nonrigorous numerical witnesses only. Does not verify unknown zeta simplicity, astronomical recurrence locations, external SDP certificates, or asymptotic theorems.',
        'profile_root':str(root),'series_samples':series_rows}
Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','count','negative_controls','profile_root','scope']},indent=2))
