"""Exact local products for every same-level pair in the rational CM table.

Run: python3 cm_difference_products.py (SymPy required).
The target differences are read only after the local exponent calculation.
Hilbert symbols, norm-ideal counts, zero-index tests and Hecke polynomials
are implemented with rational/integer arithmetic. This checks the formula;
its proof and normalization are separate mathematical obligations.
"""
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
import json, math
from sympy import factorint, divisors, kronecker_symbol, mobius, symbols, resultant, expand

HERE=Path(__file__).resolve().parent
rows=json.loads((HERE/'cm_table_input.json').read_text())['CM_rows']
K=lambda a,b:int(kronecker_symbol(a,b))

@lru_cache(None)
def primes(n):
    return tuple(int(q) for q in factorint(abs(int(n))))

def val(a,q):
    a=Q(a)
    assert a
    u,v=abs(a.numerator),a.denominator
    n=0
    while u%q==0:u//=q;n+=1
    while v%q==0:v//=q;n-=1
    return n

def hilbert(a,b,q):
    a,b=Q(a),Q(b)
    A,B=val(a,q),val(b,q)
    u,v=a/Q(q)**A,b/Q(q)**B
    modulus=8 if q==2 else q
    U=(u.numerator*pow(u.denominator,-1,modulus))%modulus
    V=(v.numerator*pow(v.denominator,-1,modulus))%modulus
    if q==2:
        exponent=((U-1)//2)*((V-1)//2)+A*((V*V-1)//8)+B*((U*U-1)//8)
        return -1 if exponent%2 else 1
    result=(-1 if ((q-1)//2*A*B)%2 else 1)
    if B%2:result*=K(U,q)
    if A%2:result*=K(V,q)
    return result

@lru_cache(None)
def beta(p,d):
    return next(b for b in range(2*p) if (b*b+d)%(4*p)==0)

@lru_cache(None)
def rho(D,n):
    n=Q(n)
    if n.denominator!=1 or n<=0:return 0
    return sum(K(-D,int(a)) for a in divisors(n.numerator))

def isfund(D):
    if (-D)%4==1:return all(e==1 for e in factorint(D).values())
    return D%4==0 and (-(D//4))%4 in (2,3) and all(e==1 for e in factorint(D//4).values())

def order(d):
    for f in range(math.isqrt(d),0,-1):
        if d%(f*f)==0 and isfund(d//(f*f)):return d//(f*f),f
    raise ValueError(d)

def classnumber(d):
    count=0
    for a in range(1,math.isqrt(d//3)+1):
        for b in range(-a,a+1):
            if (b*b+d)%(4*a):continue
            c=(b*b+d)//(4*a)
            if c<a or math.gcd(math.gcd(a,b),c)!=1:continue
            if (abs(b)==a or a==c) and b<0:continue
            count+=1
    return count

def zcount(p,D,d):
    if d%D:return 0
    f=math.isqrt(d//D)
    if f*f!=d//D:return 0
    mu,b=beta(p,D),beta(p,d)
    g=math.gcd(mu,2*p)
    m0=-(D+mu*mu)//(4*p)
    count=0
    for r in (-D*f,D*f):
        if (r-mu*b)%(2*p):continue
        y=((mu*b-r)//(2*p))%(D//g)
        count+=((-2*m0*b-mu*y)%D==0 and (mu*b-2*p*y)%D==0)
    return count

@lru_cache(None)
def local_sum(p,D,d):
    mu,b=beta(p,D),beta(p,d)
    limit=math.isqrt(D*d-1)
    result={}
    terms=[]
    for r in range(-limit,limit+1):
        if (r-mu*b)%(2*p):continue
        m=Q(D*d-r*r,4*p*D)
        candidates=primes(2*p*D*m.numerator*m.denominator)
        diff=[q for q in candidates if hilbert(-m*p,-D,q)==-1]
        assert len(diff)%2==1
        if len(diff)!=1:continue
        q=diff[0]
        kind=K(-D,q)
        if kind==-1:B=(val(m,q)+1)*rho(D,m*D/q)
        elif kind==0:B=val(m*D,q)*rho(D,m*D)
        else:B=0
        o=sum(val(m*D,v)>0 for v in primes(D))
        n=2**o*B
        if n:result[q]=result.get(q,0)+n
        terms.append({'r':r,'m':str(m),'prime':q,'o':o,'B':B,'contribution':n})
    return result,terms

def add(a,b,mult=Q(1)):
    out=a.copy()
    for d,c in b.items():
        out[d]=out.get(d,Q(0))+mult*c
        if not out[d]:del out[d]
    return out

def H(F,l):
    out={}
    for d,c in F.items():
        out=add(out,{d*l*l:c,d:c*K(-d,l)})
        if d%(l*l)==0 and (-(d//(l*l)))%4 in (0,1):out=add(out,{d//(l*l):l*c})
    return out

def P(F,l,k,D):
    if k==0:return F
    a,b=l-K(-D,l),1+K(-D,l)
    prev,cur=F,add(H(F,l),F,-b)
    for j in range(2,k+1):
        prev,cur=cur,add(H(cur,l),prev,-a if j==2 else -l)
    return cur

vertical={(2,-248):{12:Q(1,2)},(2,544):{16:Q(1,2),4:Q(-1,2)},
          (2,-4073):{28:Q(1,2),7:Q(-1)},(3,-234):{27:Q(1,2),3:Q(-1,2)}}

def input_form(row):
    key=row['p'],row['t']
    if key in vertical:return vertical[key]
    assert len(row['discriminants'])==1
    d=-row['discriminants'][0]
    D,f=order(d)
    w=3 if d==3 else 2 if d==4 else 1
    c=Q(w,classnumber(d))
    return {d//(int(k)**2):c*int(mobius(k)) for k in divisors(f) if mobius(k)}

def evaluate(p,D,F):
    assert sum(c*zcount(p,D,d) for d,c in F.items())==0
    w=6 if D==3 else 4 if D==4 else 2
    scale=Q(w,4*classnumber(D))
    positive={};correction={}
    for d,c in F.items():
        values,_=local_sum(p,D,d)
        for q,n in values.items():positive[q]=positive.get(q,Q(0))+scale*c*n
        z=zcount(p,D,d)
        if z:
            assert d%D==0
            f=math.isqrt(d//D)
            assert f*f==d//D
            for q in primes(f):correction[q]=correction.get(q,Q(0))+c*z*val(f,q)
    return add(positive,correction),{q:v for q,v in correction.items() if v}

records=[];orientations=0;corrected=0;chosen_corrected=0;fundamental_pairs=0
for p in sorted({r['p'] for r in rows}):
    for left,right in combinations([r for r in rows if r['p']==p],2):
        results=[]
        for evaluation,target in ((left,right),(right,left)):
            if (p,evaluation['t']) in vertical:continue
            d=-evaluation['discriminants'][0]
            D,f=order(d)
            F=input_form(target)
            multiplicity=1
            if f>1:
                fac=factorint(f)
                assert len(fac)==1
                l,k=next(iter(fac.items()));l,k=int(l),int(k)
                assert p%l
                F=P(F,l,k,D)
                multiplicity=(l-K(-D,l))*l**(k-1)
            exponent,corr=evaluate(p,D,F)
            exponent={q:e/multiplicity for q,e in exponent.items() if e}
            # Only now inspect the independently tabulated coordinate difference.
            expected={int(q):Q(int(e)) for q,e in factorint(abs(left['t']-right['t'])).items()}
            assert exponent==expected,(p,left['t'],right['t'],exponent,expected)
            orientations+=1;corrected+=bool(corr)
            results.append({'evaluation':evaluation['t'],'D':D,'conductor':f,
                            'input':{str(d):str(c) for d,c in F.items()},
                            'multiplicity':multiplicity,'exponents':{str(q):str(e) for q,e in exponent.items()},
                            'conductor_correction':{str(q):str(e) for q,e in corr.items()}})
        if all(len(r['discriminants'])==1 and -r['discriminants'][0]>4 and isfund(-r['discriminants'][0]) for r in (left,right)):
            fundamental_pairs+=1
        if not results:
            assert p==2 and (p,left['t']) in vertical and (p,right['t']) in vertical
        if results:
            chosen=min(results,key=lambda o:(o['conductor'],o['evaluation']))
            chosen_corrected+=bool(chosen['conductor_correction'])
        records.append({'p':p,'left':left['t'],'right':right['t'],'orientations':results})

# Exact special example detects loss of the finite conductor correction.
ex,corr=evaluate(2,4,{16:Q(1,2),4:Q(-1,2)})
assert ex=={2:Q(3),3:Q(4)} and corr=={2:Q(1)}
assert add(ex,corr,-1)!={2:Q(3),3:Q(4)}
# The known p7 pair detects the erroneous extra square in a lift normalization.
ex,_=evaluate(7,7,{19:Q(1)})
assert ex=={3:Q(2)} and {q:e/2 for q,e in ex.items()}!={3:Q(2)}
# A ramified coefficient with m=1/2,D=8 detects v_q(m) in place of v_q(mD).
assert hilbert(-1,-8,2)==-1
assert val(Q(1,2)*8,2)*rho(8,4)==2
assert val(Q(1,2),2)*rho(8,4)==-1

# The remaining three pairs use the same local sums at level one.
level_one_expected={(3,4):{2:4,3:2},(3,16):{2:8,3:6,11:4},
                    (3,28):{3:8,5:8,17:4},(4,28):{3:28,7:4,19:4}}
for (D,d),expected in level_one_expected.items():assert local_sum(1,D,d)[0]==expected
e1,_=evaluate(1,3,{16:Q(1,2),4:Q(1,2)})
e2,_=evaluate(1,3,{28:Q(1,2)})
e3,_=evaluate(1,4,{28:Q(1,2)})
assert {q:e/3 for q,e in e1.items()}=={2:3,3:2,11:1}
assert {q:e/3 for q,e in e2.items()}=={3:2,5:2,17:1}
assert {q:e/2 for q,e in add(e3,{3:Q(4),7:Q(2)},-1).items() if e}=={3:5,19:1}
u,j=symbols('u j')
endpoints={-248:(0,54000),544:(1728,287496),-4073:(-3375,16581375)}
for t,(j1,j2) in endpoints.items():
    f=(u+256)**3-j*u*u
    norm=resultant(f,u*u+(24-t)*u+4096,u)/resultant(f,u,u)
    assert expand(norm+(j-j1)*(j-j2))==0
out={'summary':{'pairs':len(records),'orientations':orientations,'nonzero_conductor_corrections':corrected,
                'selected_pairs_with_nonzero_conductor_correction':chosen_corrected,
                'fundamental_pairs':fundamental_pairs,'reducible_pairs':sum(bool(x['orientations']) for x in records),
                'vertical_pairs_verified_by_level_one_norms':sum(not x['orientations'] for x in records),
                'missing_conductor_control_rejected':True,'extra_square_control_rejected':True,
                'wrong_ramified_valuation_control_rejected':True},
     'pairs':records,'local_terms':[{'p':p,'D':D,'d':d,'terms':local_sum(p,D,d)[1]}
                                  for p,D,d in sorted({(x['p'],o['D'],int(d)) for x in records for o in x['orientations'] for d in o['input']})]}
assert out['summary']['pairs']==505 and orientations==952 and corrected==65 and chosen_corrected==34 and fundamental_pairs==184,out['summary']
(HERE/'cm_difference_products_output.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out['summary'],sort_keys=True))
