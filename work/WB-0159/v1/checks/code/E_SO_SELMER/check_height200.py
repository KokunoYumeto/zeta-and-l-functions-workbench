"""Fresh evaluation of both finite descent matrices at all H(lambda)<=200.

This is a new audit calculation, not recovery of an absent historical log.
It uses exact integers and F_3 elimination; no rank or Sha computation is
inferred from a matrix upper bound. Model: GPT-6 Astra (ChatGPT Pro mode;
reasoning effort setting not exposed by runtime), 7 December 2026 UTC.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd

H=200
CHI3={1:0,8:0,2:1,7:1,4:2,5:2}

@lru_cache(None)
def factors(n):
    n=abs(n)
    assert n>0
    result=[]
    p=2
    while p*p<=n:
        if n%p==0:
            v=0
            while n%p==0:
                n//=p; v+=1
            result.append((p,v))
        p+=1
    if n>1:
        result.append((n,1))
    return tuple(result)


@lru_cache(None)
def characters(p):
    """The cubic residue character normalized by the least primitive root."""
    assert p%3==1
    prime_divisors=[q for q,e in factors(p-1)]
    g=next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in prime_divisors))
    roots={pow(g,j*(p-1)//3,p):j for j in range(3)}
    return tuple(None if n==0 else roots[pow(n,(p-1)//3,p)] for n in range(p))


def chi(q,n):
    if q==3:
        return CHI3[n%9]
    return characters(q)[n%q]


def rank(rows,ncols):
    a=[[x%3 for x in r] for r in rows]
    r=0
    for j in range(ncols):
        pivot=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]
        inv=pow(a[r][j],-1,3)
        a[r]=[(v*inv)%3 for v in a[r]]
        for i in range(len(a)):
            if i!=r:
                z=a[i][j]
                a[i]=[(v-z*w)%3 for v,w in zip(a[i],a[r])]
        r+=1
        if r==len(a): break
    return r


def local3_basis(a,b):
    if a==0 and b==0: return []
    if a==0: return [(0,1)]
    if a==1: return [(1,0),(0,1)]
    return [(2,b)]


def h3(n):
    v=0
    while n%3==0:
        n//=3; v+=1
    return v%3,CHI3[n%9]


@lru_cache(None)
def matrices(fac):
    primes=[p for p,e in fac]
    exponents=dict(fac)
    D=1
    for p,e in fac: D*=p**e
    split=[p for p in primes if p%3==1]
    conductors=[3]+split
    psi=[]
    for p in split:
        ep=exponents[p]
        unit=D//p**ep
        psi.append([(-chi(p,unit) if q==p else ep*chi(p,q))%3 for q in primes])
    L=local3_basis(*h3(D))
    annihilators=[(v,w) for v,w in product(range(3),repeat=2)
                  if all((v*x+w*y)%3==0 for x,y in L)]
    for v,w in annihilators:
        if (v,w)!=(0,0):
            psi.append([(v*h3(q)[0]+w*h3(q)[1])%3 for q in primes])
    phi=[]
    for p in primes:
        if p==3: continue
        if p%3==2:
            phi.append([chi(q,p) for q in conductors])
        else:
            ep=exponents[p]
            phi.append([(-chi(p,D//p**ep) if q==p else ep*chi(q,p))%3
                        for q in conductors])
    for v,w in L:
        phi.append([(-w if q==3 else v*chi(q,3))%3 for q in conductors])
    return D,primes,psi,phi,len(conductors)-rank(phi,len(conductors)),len(primes)-rank(psi,len(primes))


def is_in_kernel(rows,vector):
    return all(sum(x*y for x,y in zip(row,vector))%3==0 for row in rows)


assert matrices(())[4:]==(1,0)
assert matrices(((2,1),(3,1)))[4:]==(0,2)
print("known cases: D=1 gives (s_phi,s_psi)=(1,0); D=6 gives (0,2): PASS")

counts=Counter(); seen=set(); number=0; rational_classes=0
for denominator in range(1,H+1):
    for numerator in range(-H,H+1):
        if numerator in (0,denominator) or gcd(numerator,denominator)!=1:
            continue
        total=Counter()
        for number_to_factor in (numerator,denominator,numerator-denominator):
            total.update(dict(factors(number_to_factor)))
        fac=tuple(sorted((p,e%3) for p,e in total.items() if e%3))
        D,primes,psi,phi,sf,sp=matrices(fac)
        counts[(sf,sp)]+=1; seen.add(D); number+=1
        # Rational torsion class [D] and marked class [lambda(lambda-1)^2].
        torsion=[dict(fac)[p] for p in primes]
        marked=Counter(dict(factors(numerator)))
        marked.update({p:2*e for p,e in factors(numerator-denominator)})
        # Denominator exponent -3 disappears in Q*/Q*3.
        assert all(e%3==0 or p in primes for p,e in marked.items())
        marked_vector=[marked[p]%3 for p in primes]
        assert is_in_kernel(psi,torsion),(numerator,denominator,"torsion")
        assert is_in_kernel(psi,marked_vector),(numerator,denominator,"marked")
        rational_classes+=2
        assert sf+sp-1>=0
assert number==48925,number
print("reduced parameters:",number,"; distinct positive cube-free D:",len(seen))
print("both finite matrices evaluated; rational Kummer classes checked:",rational_classes)
print("dimension histogram (s_phi,s_psi):")
for pair,n in sorted(counts.items()): print(pair,n)
print("ALL HEIGHT200 MATRIX CHECKS PASSED")
