#!/usr/bin/env python3
"""Fresh exact checks; includes an independent Schur implementation of Haar moments.

No floating-point sampling is used. General analytic arguments remain in the
audit; a finite symbolic replay does not replace them.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import hashlib, json, platform, subprocess, sys, time
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'series/records/inventory_work'
checks = []
def check(name, value, detail=''):
    value = bool(value)
    checks.append(dict(name=name, passed=value, detail=str(detail)))
    if not value:
        raise AssertionError(name + ': ' + str(detail))
def zero(name, x):
    check(name, sp.cancel(x) == 0)
def mul(a,b):
    c=defaultdict(int)
    for x,v in a.items():
        for y,w in b.items():
            c[tuple(i+j for i,j in zip(x,y))] += v*w
    return {x:v for x,v in c.items() if v}
def derivative_poly(n):
    # d/dz prod(z-x_j)|z=1 = sum (-1)^k (n-k)e_k(x).
    p={}
    for k in range(n):
        for sub in combinations(range(n), k):
            x=tuple(int(j in sub) for j in range(n))
            p[x]=(-1)**k*(n-k)
    return p
def schur_moments(n, max_q):
    # P^q Delta = sum_lambda c_lambda det[x_i^(lambda_j+n-j)].
    # Each dominant strict monomial has coefficient c_lambda; Haar character
    # orthogonality yields integral |P^q|^2 = sum |c_lambda|^2.
    one={(0,)*n:1}; vand=one
    for i in range(n):
        for j in range(i+1,n):
            a=tuple(int(k==i) for k in range(n))
            b=tuple(int(k==j) for k in range(n))
            vand=mul(vand,{a:1,b:-1})
    p=derivative_poly(n); pq=one; result=[]
    for q in range(max_q+1):
        if q: pq=mul(pq,p)
        alt=mul(pq,vand)
        coeff=[v for x,v in alt.items() if all(x[i]>x[i+1] for i in range(n-1))]
        result.append(sum(v*v for v in coeff))
    return result

u,v,X=sp.symbols('u v X')
w=(1-u+2*v)/2
R=(9*u**2-16*u*v-10*u-16*v+1)/16
P=u*v*w
T=[sp.Integer(2),R]
for ell in range(1,8): T.append(sp.expand(R*T[-1]-P*T[-2]))
def psi(s):
    total=0
    for m in range(s+1):
        A=sum(sp.Rational(comb(s-m,p)**2*comb(m,q)**2,p+q+1)*u**p*v**(m-q)*w**q
              for p in range(s-m+1) for q in range(m+1))
        off=0
        for ell in range(1,min(m,s-m)+1):
            B=sum(sp.Rational(comb(s-m,p+ell)*comb(s-m,p)*comb(m,q+ell)*comb(m,q),p+q+ell+1)
                  *u**p*v**(m-q-ell)*w**q
                  for p in range(s-m-ell+1) for q in range(m-ell+1))
            off+=(-1)**ell*T[ell]*B
        total+=comb(s,m)**2*(A+off)
    return sp.Poly(sp.expand(total),u,v)

start=time.time()
m2=schur_moments(2,7)
check('U2 Schur coefficients',m2==[1,5,34,285,2766,29666,340740,4108509],m2)
for q,a in enumerate(m2):
    h=4**q*sum(Fraction(comb(q,j)**2)*Fraction(comb(2*j,j),4**j*(j+1)) for j in range(q+1))
    check(f'U2 terminating 3F2 order {q}',h==a,str(h))
m3=schur_moments(3,5)
check('U3 independent Schur coefficients',m3==[1,14,375,15510,847280,55331424],m3)

polys=[psi(s) for s in range(9)]
for s,p in enumerate(polys):
    check(f'Psi degree {s}',p.total_degree()==s)
    check(f'Psi leading v coefficient {s}',p.coeff_monomial(v**s)==sp.Rational(comb(2*s+1,s),s+1))
printed=[None,(5+u+6*v)/4,
sp.Rational(47,24)+sp.Rational(11,4)*u+sp.Rational(28,3)*v-sp.Rational(11,8)*u**2+4*u*v+sp.Rational(10,3)*v**2,
sp.Rational(105,32)+sp.Rational(465,32)*u+sp.Rational(75,2)*v-sp.Rational(225,32)*u**2+sp.Rational(195,4)*u*v+sp.Rational(405,8)*v**2-sp.Rational(65,32)*u**3-sp.Rational(15,2)*u**2*v+sp.Rational(225,8)*u*v**2+sp.Rational(35,4)*v**3,
(1759*u**4-16224*u**3*v-11812*u**3+3024*u**2*v**2-12816*u**2*v-2334*u**2+50176*u*v**3+165984*u*v**2+117312*u*v+18732*u+8064*v**4+78848*v**3+121296*v**2+40752*v+1719)/320]
for s in range(1,5):zero(f'Psi printed polynomial {s}',polys[s].as_expr()-printed[s])
check('Psi2 global non-SOS u2 coefficient',polys[2].coeff_monomial(u**2)<0)

Q=-7*X**3+(549*u+669)*X**2-(6645*u**2+22746*u+8997)*X+13783*u**3+125949*u**2+138933*u+19087
zero('Q3 affine substitution',polys[3].as_expr().subs(v,(9*u+1-X)/16)-sp.Rational(5,16384)*Q)
modvals=[int((X**3+5*X**2+3*X-5).subs(X,i)%11) for i in range(11)]
check('Q3 modular irreducibility certificate',modvals==[6,4,7,10,8,7,2,10,4,1,7] and 0 not in modvals,modvals)
disc=sp.discriminant(Q,X)
expected=2**18*3**3*(290275*u**6+731094*u**5+2234709*u**4+2884436*u**3+3453789*u**2+1714038*u+984779)
zero('Q3 discriminant',disc-expected)
check('Q3 nonsquare specialization',int(disc.subs(u,0))//(2**18*3**3)==984779 and 984779%3!=0)
check('Q3 Q(u) irreducibility CAS corroboration',sp.Poly(Q,X,domain=sp.QQ.frac_field(u)).is_irreducible)

# Rational identities with independent formal conjugate coordinates.
b,bc,z,zc=sp.symbols('b bc z zc')
u1=1/(1-b); u1c=1/(1-bc)
lam=(1-2*bc)*(1-b)/((3-2*b)*(1-bc))
c=bc*(1-b)/((3-2*b)*(1-bc)); d=(2-b)/(3-2*b)
conj=lambda f: f.xreplace({b:bc,bc:b,z:zc,zc:z})
zero('U3 first eta arrow',(2-u1c)/(2+u1)-lam)
u2=(1+u1-z*(1-u1c))/(1-z)
eta2=(2-conj(u2))/(1+u2)
rhs=-(z-1)/(zc-1)*(c+zc*d)/(1-lam*z)
zero('U3 second eta arrow',eta2-rhs)
zero('U3 second modulus arrow',eta2*conj(eta2)-(c+zc*d)*(conj(c)+z*conj(d))/((1-lam*z)*(1-conj(lam)*zc)))
ur=sp.cancel(lam*conj(lam)); vr=sp.cancel(c*conj(c)); wr=sp.cancel(d*conj(d)); Z=c*conj(d)*conj(lam)
zero('U3 w relation',wr-(1-ur+2*vr)/2)
zero('U3 trace relation',Z+conj(Z)-R.subs({u:ur,v:vr}))
zero('U3 norm relation',Z*conj(Z)-P.subs({u:ur,v:vr}))
h=1-3*u+8*v; g=1-3*u+2*v; Delta=18*u+32*v-1-(9*u-16*v)**2
zero('U3 radius identity',96*v*h-(1-9*u+32*v)**2-Delta)
zero('U3 trace-cover factorization',P-R**2/4-(u-1)**2*Delta/1024)
x,y=sp.symbols('x y',real=True); q=x*x+y*y; D0=9-12*x+4*q
uf=(1-4*x+4*q)/D0; vf=q/D0
for name,f,target in [('h',h,6/D0),('g',g,6*(1-q)/D0),('delta',Delta,16*(6/D0)**2*y*y)]:
    zero('U3 forward '+name,f.subs({u:uf,v:vf})-target)
zero('U3 x inverse',((1-9*u+32*v)/(4*h)).subs({u:uf,v:vf})-x)
zero('U3 q inverse',(6*v/h).subs({u:uf,v:vf})-q)
zero('U3 J inverse',(Z-conj(Z)).subs({b:x+sp.I*y,bc:x-sp.I*y})/2-sp.I*y*(uf-1)*(6/D0)/8)

for m in range(1,7):
    for s in range(1,8):
        a=[Fraction(factorial(s)**2*factorial(m-1),factorial(s-n)**2*factorial(m+n-1)*factorial(n)) for n in range(s+1)]
        normal=Fraction(factorial(m-1)*factorial(m+2*s-1),factorial(m+s-1)**2)
        check(f'Gauss normalization m={m} s={s}',sum(a)==normal)
        check(f'Gauss mean m={m} s={s}',sum(n*t for n,t in enumerate(a))/normal==Fraction(s*s,m+2*s-1))
        check(f'Gauss factorial2 m={m} s={s}',sum(n*(n-1)*t for n,t in enumerate(a))/normal==Fraction(s*s*(s-1)**2,(m+2*s-2)*(m+2*s-1)))

z1,z2,ww=sp.symbols('z1 z2 ww')
printedAV=sp.det(sp.Matrix([[z1*(1+z1*ww),1],[z2*(1+z2*ww),1]]))/(z2-z1)
zero('GMS unequal-sign exact correction',printedAV+(1+ww*(z1+z2)))
check('GMS printed sign fails',sp.cancel(printedAV-(1+ww*(z1+z2)))!=0)
for k in range(15):
    lhs=sum(comb(n+m+k+1,k)*comb(3*k-n-m+1,k) for n in range(k+1) for m in range(k+1))
    rhs=(k+1)*(comb(4*k+3,2*k+2)-2*comb(2*k+1,k)**2)
    check(f'GMS finite binomial sum k={k}',lhs==rhs)
for K in range(1,15):
    for L in range(1,K+1):
        dd=K-L
        check(f'GMS microscopic parity K={K} L={L}',(K*(K-1)//2+L*(L-1)//2+dd*(dd-1)//2-L*dd)%2==0)

original=ROOT/'base/returns/CHATNOTES_ZETA/CUE mellin/cue_moment_checks.py'
run=subprocess.run([sys.executable,str(original)],text=True,capture_output=True)
check('Original attached U3 programme fresh rerun',run.returncode==0,run.stdout.strip())
record={'date':'2026-11-30','python':platform.python_version(),'sympy':sp.__version__,
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'original_script_sha256':hashlib.sha256(original.read_bytes()).hexdigest(),
        'elapsed_seconds':time.time()-start,'check_count':len(checks),
        'all_passed':all(r['passed'] for r in checks),'checks':checks,
        'U2_schur_moments':m2,'U3_schur_moments':m3,
        'scope':'Exact finite symbolic/rational checks. Does not certify analytic limiting arguments, all-order degree by finite enumeration, or historical Lean runs.'}
target=OUT/'SER_ALPOGE_I_ZEROS_CUE_MELLIN_EXACT_CHECKS.json'
target.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:record[k] for k in ['check_count','all_passed','elapsed_seconds','U2_schur_moments','U3_schur_moments']},indent=2))
