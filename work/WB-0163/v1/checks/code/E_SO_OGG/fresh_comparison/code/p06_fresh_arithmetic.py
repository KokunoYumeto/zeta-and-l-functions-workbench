from pathlib import Path
from fractions import Fraction as Q
from math import gcd,isqrt,prod
from collections import defaultdict
from functools import lru_cache
import re,json,datetime
import sympy as sp

BASE=Path(__file__).resolve().parents[1]
SRC=(BASE/'records/p06_statement_only_input.tex').read_text()
polys={
2:[1,-48,-15808],3:[1,-24,-2772],5:[1,-12,-464],7:[1,-8,-180],
11:[1,4,-88,-668,-1272],13:[1,-4,-48],17:[1,2,-39,-176,-212],
19:[1,0,-32,-76,-48],23:[1,4,-18,-142,-351,-394,-175],
29:[1,2,-17,-66,-83,-32,-4],31:[1,4,-14,-94,-159,-98,-27],
41:[1,4,-8,-66,-120,-56,53,36,-16],
47:[1,4,2,-32,-135,-294,-424,-410,-268,-100,-19],
59:[1,4,0,-28,-84,-152,-202,-212,-176,-120,-68,-24,-11],
71:[1,4,-2,-38,-77,-26,111,148,1,-122,-70,30,40,4,-11]}

def polyev(p,t):
    out=Q(0)
    for c in polys[p]: out=out*t+c
    return out

@lru_cache(None)
def fac(n): return {int(p):int(e) for p,e in sp.factorint(abs(int(n))).items()}

def squareclass(n):
    n=Q(n)
    if not n:return 0
    return (-1 if n<0 else 1)*prod(p for p,e in fac(n.numerator*n.denominator).items() if e%2)

def isfund(d):
    if d in (0,1):return False
    if d%4==1:return all(e==1 for e in fac(d).values())
    return d%4==0 and (d//4)%4 in (2,3) and all(e==1 for e in fac(d//4).values())

def fund(d):
    s=squareclass(-d)
    disc=s if s%4==1 else 4*s
    f=isqrt(d//(-disc))
    assert -disc*f*f==d
    return -disc,f

@lru_cache(None)
def forms(d):
    ans=[]
    for a in range(1,isqrt(d//3)+2):
        for b in range(-a,a+1):
            if (b*b+d)%(4*a):continue
            c=(b*b+d)//(4*a)
            if a>c or gcd(gcd(a,b),c)!=1:continue
            if (abs(b)==a or a==c) and b<0:continue
            ans.append((a,b,c))
    return ans

def h(d):return len(forms(d))
def w(d):return 6 if d==3 else 4 if d==4 else 2

cm=[]
for p,t,ds,sc in re.findall(r'^(\d+) & \$(-?\d+)\$ & \$([^$]+)\$ & \$([^$]+)\$',SRC,re.M):
    cm.append({'p':int(p),'t':int(t),'ds':[-int(x) for x in ds.split(',')],
               'sc':0 if 'br' in sc else int(sc)})

points=[]
table=SRC.split('One rational abscissa')[1].split('\\bottomrule\\end{longtable}')[0]
for line in table.splitlines():
    vals=re.findall(r'\$([^$]+)\$',line)
    if len(vals)!=4 or not re.fullmatch(r'-?\d+',vals[0]):continue
    for a,b in (vals[:2],vals[2:]):
        b=b.replace('\\allowbreak{}','')
        points.append((int(a),Q(b)))

def valuation(n,p):
    n=Q(n)
    if n==0:raise ValueError('zero valuation')
    return fac(n.numerator).get(p,0)-fac(n.denominator).get(p,0)

def unit(n,p):
    n=Q(n); v=valuation(n,p)
    return n/(Q(p)**v),v

def resunit(n,mod):
    n=Q(n)
    return (n.numerator*pow(n.denominator,-1,mod))%mod

def hilbert(a,b,p):
    u,alpha=unit(a,p); v,beta=unit(b,p)
    if p==2:
        u=resunit(u,8);v=resunit(v,8)
        exp=((u-1)//2)*((v-1)//2)+alpha*((v*v-1)//8)+beta*((u*u-1)//8)
        return -1 if exp%2 else 1
    exp=alpha*beta*((p-1)//2)
    z=(-1 if exp%2 else 1)
    if beta%2:z*=int(sp.legendre_symbol(resunit(u,p),p))
    if alpha%2:z*=int(sp.legendre_symbol(resunit(v,p),p))
    return z

def diff(D,m,p):
    a=-m*p;b=-D
    primes={2}|set(fac(a.numerator))|set(fac(a.denominator))|set(fac(D))
    ans=[q for q in sorted(primes) if hilbert(a,b,q)==-1]
    assert len(ans)%2==1
    return ans

@lru_cache(None)
def rho(D,n):
    n=Q(n)
    if n.denominator!=1 or n<=0:return 0
    out=1
    for p,e in fac(n.numerator).items():
        chi=int(sp.kronecker_symbol(-D,p))
        if chi==1:out*=e+1
        elif chi==-1 and e%2:return 0
    return out

@lru_cache(None)
def root(p,d):
    roots=[x for x in range(2*p) if (x*x+d)%(4*p)==0]
    if not roots:raise ValueError(('no root',p,d))
    return min(roots)

@lru_cache(None)
def S(p,D,d):
    mu=root(p,D);beta=root(p,d)
    out=defaultdict(Q)
    n=isqrt(D*d-1)
    for r in range(-n,n+1):
        if (r-mu*beta)%(2*p):continue
        m=Q(D*d-r*r,4*p*D)
        dif=diff(D,m,p)
        if len(dif)!=1:continue
        q=dif[0]
        chi=int(sp.kronecker_symbol(-D,q))
        if chi==-1:B=(valuation(m,q)+1)*rho(D,m*D/q)
        elif chi==0:B=valuation(m*D,q)*rho(D,m*D)
        else:B=0
        o=sum(valuation(m*D,l)>0 for l in fac(D))
        out[q]+=2**o*B
    return dict(out)

@lru_cache(None)
def z(p,D,d):
    if d%D:return 0
    f=isqrt(d//D)
    if D*f*f!=d:return 0
    mu=root(p,D);beta=root(p,d);g=gcd(mu,2*p)
    m0=-(D+mu*mu)//(4*p)
    ans=0
    for r in [-D*f,D*f]:
        if (r-mu*beta)%(2*p):continue
        y=((mu*beta-r)//(2*p))%(D//g)
        eta=(Q(-2*m0*beta-mu*y,D),Q(mu*beta-2*p*y,D))
        if all(x.denominator==1 for x in eta):ans+=1
    return ans

def add(a,b,mul=Q(1)):
    out=defaultdict(Q,a)
    for d,c in b.items():out[d]+=mul*c
    return {d:c for d,c in out.items() if c}

def scale(a,c):return {d:c*x for d,x in a.items() if c*x}

def principal(row):
    p,t,ds=row['p'],row['t'],row['ds']
    vertical={(2,-248):{12:Q(1,2)},(2,544):{16:Q(1,2),4:Q(-1,2)},
              (2,-4073):{28:Q(1,2),7:Q(-1)},(3,-234):{27:Q(1,2),3:Q(-1,2)}}
    if (p,t) in vertical:return vertical[p,t]
    assert len(ds)==1
    d=ds[0];D,f=fund(d)
    return {d//(k*k):Q(w(d),2*h(d))*int(sp.mobius(k)) for k in sp.divisors(f) if sp.mobius(k)}

def hecke(a,l):
    out={}
    for d,c in a.items():
        b={d*l*l:Q(1),d:Q(int(sp.kronecker_symbol(-d,l)))}
        if d%(l*l)==0 and (d//(l*l))%4 in (0,3):b[d//(l*l)]=Q(l)
        out=add(out,b,c)
    return out

def transformed_eval(A,B):
    # Evaluate F_B at the conductor order of the horizontal point A.
    assert len(A['ds'])==1
    p=A['p'];D,f=fund(A['ds'][0]); pp=principal(B)
    if f==1:return D,pp,Q(1)
    fs=fac(f)
    assert len(fs)==1
    l,k=next(iter(fs.items()))
    assert l!=p
    chi=int(sp.kronecker_symbol(-D,l));a=l-chi;b=1+chi
    p0=pp;p1=add(hecke(pp,l),pp,-b)
    if k==1:return D,p1,Q(a)
    p2=add(hecke(p1,l),p0,-a)
    if k==2:return D,p2,Q(a*l)
    for j in range(3,k+1):p0,p1,p2=p1,p2,add(hecke(p2,l),p1,-l)
    return D,p2,Q(a*l**(k-1))

def eval_exponents(p,D,pp):
    out={};zc=Q(0);zero_terms=[]
    for d,c in pp.items():
        out=add(out,S(p,D,d),Q(w(D),4*h(D))*c)
        zd=z(p,D,d);zc+=c*zd
        if zd:
            f=isqrt(d//D)
            out=add(out,fac(f),c*zd)
            zero_terms.append({'d':d,'c':str(c),'z':zd,'conductor':f})
    return out,zc,zero_terms

def main():
    now=datetime.datetime.now(datetime.timezone.utc).isoformat()
    defects=[]; cmchecks=[];pointchecks=[];coverchecks=[]
    x=sp.symbols('x')
    for p,coeff in polys.items():
        poly=sum(c*x**(len(coeff)-i-1) for i,c in enumerate(coeff))
        disc=int(sp.discriminant(poly,x))
        coverchecks.append({'p':p,'degree':len(coeff)-1,'squarefree':disc!=0,'discriminant':str(disc),'disc_factorization':{str(k):v for k,v in sp.factorint(disc).items()}})
    for row in cm:
        value=polyev(row['p'],row['t']);got=squareclass(value)
        cmchecks.append(dict(row,F=str(value),computed_squareclass=got))
        if got!=row['sc']:defects.append(('cm-squareclass',row,got))
    for D,t in points:
        yy=polyev(17,t)/D
        num=isqrt(max(0,yy.numerator));den=isqrt(yy.denominator)
        good=yy>=0 and num*num==yy.numerator and den*den==yy.denominator
        pointchecks.append({'D':D,'t':str(t),'y':str(Q(num,den)) if good else None,'fundamental':isfund(D),'valid':good})
        if not good or not isfund(D):defects.append(('point',D,str(t),str(yy)))
    pairs=[]
    for i,A in enumerate(cm):
        for B in cm[i+1:]:
            if A['p']!=B['p']:continue
            actual=fac(abs(A['t']-B['t']))
            if len(A['ds'])>1 and len(B['ds'])>1:
                pairs.append({'p':A['p'],'a':A['t'],'b':B['t'],'difference':abs(A['t']-B['t']),'actual':actual,'type':'vertical pair; factorization only'})
                continue
            if len(A['ds'])>1:Aeval,Beval=B,A
            else:Aeval,Beval=A,B
            D,pp,divisor=transformed_eval(Aeval,Beval)
            expected,zc,zero_terms=eval_exponents(A['p'],D,pp)
            expected=scale(expected,1/divisor)
            good=expected==actual and zc==0
            entry={'p':A['p'],'a':A['t'],'b':B['t'],'difference':abs(A['t']-B['t']),'actual':actual,'eval_D':D,
                   'principal':{d:str(c) for d,c in pp.items()},'hecke_divisor':str(divisor),
                   'expected':{q:str(e) for q,e in expected.items()},'zero_count':str(zc),'zero_terms':zero_terms,'valid':good}
            pairs.append(entry)
            if not good:defects.append(('pair',entry))
    universe=[d for d in range(-2000,2001) if isfund(d)]
    result={'time_utc':now,'method':'Exact Python integer/rational arithmetic with SymPy factorization and Kronecker symbols. Formula checks use supplied claims as objects tested, not evidence of modular identities.',
            'versions':{'sympy':sp.__version__},'counts':{'cm':len(cm),'pairs':len(pairs),'points':len(points),'fundamental_nontrivial_twists':len(universe)},
            'cover_checks':coverchecks,'cm_checks':cmchecks,'point_checks':pointchecks,'pair_checks':pairs,'defects':defects}
    out=BASE/'records/p06_fresh_arithmetic.json'
    out.write_text(json.dumps(result,indent=2,sort_keys=True))
    print(json.dumps({'counts':result['counts'],'defect_count':len(defects),'defects_first20':defects[:20],'report':str(out)},default=str,indent=2))

if __name__=='__main__':main()
