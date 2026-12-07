from pathlib import Path
from fractions import Fraction as Q
from math import isqrt,gcd,factorial
import json,sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar
BASE=ar.BASE
B=10**70

def ceildiv(a,b):return -((-a)//b)
def frac(q):
    q=Q(q);return [q.numerator*B//q.denominator,ceildiv(q.numerator*B,q.denominator)]
def add(a,b):return [a[0]+b[0],a[1]+b[1]]
def neg(a):return [-a[1],-a[0]]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    pp=[x*y for x in a for y in b]
    return [min(pp)//B,ceildiv(max(pp),B)]
def scale(a,n):return [a[0]*n,a[1]*n] if n>=0 else [a[1]*n,a[0]*n]
def den(a,n):return [a[0]//n,ceildiv(a[1],n)]
def div(a,b):
    assert not b[0]<=0<=b[1],('zero denominator',b)
    values=[Q(x*B,y) for x in a for y in b]
    lo=min(values);hi=max(values)
    return [lo.numerator//lo.denominator,ceildiv(hi.numerator,hi.denominator)]

def cadd(a,b):return [add(a[0],b[0]),add(a[1],b[1])]
def cmul(a,b):return [sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))]
def cdiv(a,b):
    conj=[b[0],neg(b[1])];num=cmul(a,conj)
    # Squaring an interval across zero must have lower bound zero.
    def sq(z):return [0 if z[0]<=0<=z[1] else min(z[0]*z[0],z[1]*z[1])//B,ceildiv(max(z[0]*z[0],z[1]*z[1]),B)]
    dd=add(sq(b[0]),sq(b[1]));return [div(num[0],dd),div(num[1],dd)]
def cconst(q):return [frac(q),[0,0]]
def cpow(a,n):
    out=cconst(1)
    while n:
        if n%2:out=cmul(out,a)
        a=cmul(a,a);n//=2
    return out
def expand(z,rad):return [[a-rad,b+rad] for a,b in z]

def atan_bounds(x,k):
    v=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(k));nxt=(-1)**k*x**(2*k+1)/(2*k+1)
    return min(v,v+nxt),max(v,v+nxt)

aa=atan_bounds(Q(1,5),80);bb=atan_bounds(Q(1,239),24)
pi=[frac(16*aa[0]-4*bb[1])[0],frac(16*aa[1]-4*bb[0])[1]]

def sqroot(d):
    s=isqrt(d*B*B)
    return [s,s if s*s==d*B*B else s+1]

def exp_minus(x):
    assert x[0]>0
    y=x[:];j=0
    while y[1]>B//2:y=den(y,2);j+=1
    term=[B,B];out=[B,B]
    for k in range(1,61):term=den(neg(mul(term,y)),k);out=add(out,term)
    # Alternating remainder is smaller than (1/2)^61/61! < 10^-100.
    out=[out[0]-1,out[1]+1]
    for _ in range(j):out=mul(out,out)
    return out

def sincos(x):
    xx=mul(x,x);ct=[B,B];st=x[:];co=ct[:];si=st[:]
    for k in range(1,61):
        ct=den(neg(mul(ct,xx)),(2*k-1)*(2*k));co=add(co,ct)
        st=den(neg(mul(st,xx)),(2*k)*(2*k+1));si=add(si,st)
    return [co[0]-1,co[1]+1],[si[0]-1,si[1]+1]

def qvalue(a,b,d):
    lam=den(mul(pi,sqroot(d)),a);rr=exp_minus(lam)
    theta=den(scale(pi,-b),a)
    co,si=sincos(theta)
    return [mul(rr,co),mul(rr,si)],rr

def rpow_upper(r,n):
    v=B
    for _ in range(n):v=ceildiv(v*r,B)
    return v

def cusp_tail(C,r,M,j=0):
    rp=rpow_upper(r,M+1)
    s=j+1
    return ceildiv(2*Q(C)*rp*(M+1)**s*factorial(s)*B**(s+1),(B-r)**(s+1))

def eisen_tail(r,M,j=0):
    rp=rpow_upper(r,M+1)
    s=j+2
    return ceildiv(96*(M+1)**s*factorial(s)*rp*B**(s+1),(B-r)**(s+1))

def qpowers(a,b,r,M):
    phases={}
    for k in range(2*a):
        z=(-b*k)%(2*a)
        if z>a:z-=2*a
        theta=den(scale(pi,z),a)
        co,si=sincos(theta);phases[k]=[co,si]
    powers=[cconst(1)];rn=[B,B]
    for n in range(1,M+1):
        rn=mul(rn,r);phase=phases[n%(2*a)]
        powers.append([mul(rn,phase[0]),mul(rn,phase[1])])
    return powers

def ceval(coeff,powers):
    out=cconst(0)
    for a,qn in zip(coeff,powers):
        if a:out=cadd(out,cmul(cconst(Q(a)),qn))
    return out

def genuszero(p,q,r,M=1500):
    k=24//(p-1);b=p**(k//2);unit=cconst(1);qn=cconst(1)
    for n in range(1,M+1):
        qn=cmul(qn,q)
        if n%p:unit=cmul(unit,cpow(cadd(cconst(1),[neg(qn[0]),neg(qn[1])]),k))
    G=cdiv(unit,q)
    rp=rpow_upper(r,M+1)
    slog=ceildiv(k*rp*B*B,(B-r)*(B-rp))
    assert slog<B//4
    size=max(abs(x) for x in G[0])+max(abs(x) for x in G[1])
    rad=ceildiv(2*slog*size,B)
    G=expand(G,rad)
    return cadd(cadd(G,cdiv(cconst(b),G)),cconst(k))

def represented_prime(p,d):
    for v in range(isqrt(4*p//d)+1):
        a2=4*p-d*v*v
        if a2<0:continue
        u=isqrt(a2)
        if u*u==a2 and (u-d*v)%2==0:return True
    return False

def candidates():
    fields=[d for d in range(3,428) if ar.isfund(-d) and ar.h(d)<=2]
    conductors=[f for f in range(1,19) if sp.totient(f)<=6]
    orders=[]
    for D in fields:
        for f in conductors:
            d=D*f*f;hh=ar.h(d)
            if hh<=2:orders.append((d,D,f,hh))
    orders=sorted(set(orders))
    out=[]
    for p in ar.polys:
        for d,D,f,hh in orders:
            if f%p==0:continue
            if hh==1 and int(sp.kronecker_symbol(-D,p))>=0:
                out.append({'p':p,'d':d,'D':D,'f':f,'h':hh,'type':'horizontal'})
            elif hh==2 and D%p==0 and not represented_prime(p,d):
                out.append({'p':p,'d':d,'D':D,'f':f,'h':hh,'type':'horizontal'})
        for d,D,f,hh in orders:
            if hh==1 and any(D2==D and f2==p*f and h2==1 for d2,D2,f2,h2 in orders):
                out.append({'p':p,'d':d,'D':D,'f':f,'h':hh,'d2':d*p*p,'type':'vertical'})
    return fields,orders,out

def main():
    forms={int(p):v for p,v in json.loads((BASE/'records/p06_fresh_evaluation_forms.json').read_text()).items()}
    fields,orders,cands=candidates();results=[]
    for row in cands:
        p=row['p'];d=row['d']
        if row['type']=='horizontal':a=p;bb=ar.root(p,d);bb=bb if bb<=p else bb-2*p
        else:
            assert row['f']==1
            a=1;bb=1 if d%4==3 else 0
        q,r=qvalue(a,bb,d)
        if p not in forms:t=genuszero(p,q,r[1])
        else:
            info=forms[p];M=len(info['denominator'])-1
            j=2 if d==3 else 1 if d==4 else 0
            powers=qpowers(a,bb,r,M)
            numer=ceval([Q(v)*n**j for n,v in enumerate(info['numerator'])],powers)
            denom=ceval([Q(v)*n**j for n,v in enumerate(info['denominator'])],powers)
            C=Q(info['coefficient_bound_C'])
            denom=expand(denom,cusp_tail(C,r[1],M,j))
            numer=expand(numer,eisen_tail(r[1],M,j) if info['genus']==1 else cusp_tail(C,r[1],M,j))
            t=cadd(cdiv(numer,denom),cconst(Q(info['constant_shift'])))
        low=ceildiv(t[0][0],B);high=t[0][1]//B
        candidate=low if low==high else None
        ds=sorted([d,row['d2']]) if row['type']=='vertical' else [d]
        expected=[r['t'] for r in ar.cm if r['p']==p and sorted(r['ds'])==ds]
        good=candidate is not None and t[1][0]<=0<=t[1][1] and expected==[candidate]
        result=dict(row,quadratic_form=[a,bb,(bb*bb+d)//(4*a)],computed_integer=candidate,expected=expected,valid=good,
                    real_interval_scaled=[str(x) for x in t[0]],imag_interval_scaled=[str(x) for x in t[1]],scale=str(B))
        results.append(result)
        print(json.dumps({k:result[k] for k in ('p','d','type','computed_integer','expected','valid')}),flush=True)
    report={'method':'Complete h<=2 order enumeration using fundamental cutoff427 imported from the proved class-number classification; primitive reduced forms and conductor bound phi(f)<=6. Rational-orbit criterion. Exact outward fixed-point CM q evaluation of independently reconstructed modular coordinates, with Deligne/Hecke-projector tails; rationality plus algebraic integrality selects one integer.',
            'fundamental_fields':fields,'orders':orders,'counts':{p:sum(r['p']==p for r in results) for p in ar.polys},'results':results,'all_valid':all(r['valid'] for r in results),'total':len(results)}
    (BASE/'records/p06_fresh_cm.json').write_text(json.dumps(report,indent=2))
    print(json.dumps({'total':len(results),'all_valid':report['all_valid'],'counts':report['counts']}),flush=True)

if __name__=='__main__':main()
