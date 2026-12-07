#!/usr/bin/env python3
"""Independent exact arithmetic reconstruction for E_SO_OGG.

Uses Python integers/Fraction and SymPy only. Input polynomials and asserted
witnesses are explicit data; the algorithms do not read the manuscript.
Run: python exact_arithmetic.py --out OUTPUT_DIRECTORY
"""
import argparse, hashlib, json, math
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sympy as sp

HERE=Path(__file__).resolve().parent
DATA=json.loads((HERE/'input_data.json').read_text())
F={int(p):v for p,v in DATA['polynomials'].items()}

def peval(f,x):
    ans=0
    for a in f: ans=ans*x+a
    return ans
def derivative(f): return [a*(len(f)-i-1) for i,a in enumerate(f[:-1])]
def squarefree(n): return all(e==1 for e in sp.factorint(abs(n)).values())
def fundamental(D):
    return D!=0 and ((D%4==1 and squarefree(D)) or (D%4==0 and (D//4)%4 in (2,3) and squarefree(D//4)))
def discrims(B): return [d for d in range(-B,B+1) if fundamental(d)]
def squareclass(D): return D if D%4 else D//4
def valuation(a,p):
    if not a: return math.inf
    k=0
    while a%p==0: k+=1; a//=p
    return k
def legendre(a,p):
    b=pow(int(a)%p,(p-1)//2,p)
    return -1 if b==p-1 else b
def kronecker(D,n): return int(sp.kronecker_symbol(D,n))
def primefactors(n): return list(map(int,sp.factorint(abs(n))))
def hilbert(a,b,p):
    i=valuation(a,p); j=valuation(b,p); u=a//p**i; v=b//p**j
    if p==2: return (-1)**(((u-1)*(v-1)//4+i*(v*v-1)//8+j*(u*u-1)//8)%2)
    return (-1)**((i*j*((p-1)//2))%2)*legendre(u,p)**j*legendre(v,p)**i
def sqrtq(q):
    q=Q(q)
    if q<0: return None
    a,b=math.isqrt(q.numerator),math.isqrt(q.denominator)
    return Q(a,b) if a*a==q.numerator and b*b==q.denominator else None
def local17(D):
    d=squareclass(D)
    if d%2==0 and (d//2)%4!=3: return False,'2'
    u=d//(17 if d%17==0 else 1)
    if legendre(u,17)!=1: return False,'17'
    for q in primefactors(d):
        if q not in (2,17) and not any(peval(F[17],x)%q==0 for x in range(q)): return False,str(q)
    return True,None
def point_add(P,R,A):
    if P is None: return R
    if R is None: return P
    x,y=P; z,w=R
    if x==z and y==-w: return None
    m=(3*x*x+A)/(2*y) if P==R else (w-y)/(z-x)
    xx=m*m-x-z
    return xx,m*(x-xx)-y
def point_add_mod(P,R,A,p):
    if P is None: return R
    if R is None: return P
    x,y=P; z,w=R
    if x==z and (y+w)%p==0: return None
    m=((3*x*x+A)*pow(2*y,-1,p))%p if P==R else ((w-y)*pow(z-x,-1,p))%p
    xx=(m*m-x-z)%p
    return xx,(m*(x-xx)-y)%p
def qmod(x,p): x=Q(x); return x.numerator*pow(x.denominator,-1,p)%p
def ecpoints(D,p):
    A=-891*D*D%p; B=-648810*D**3%p
    return [None]+[(x,y) for x in range(p) for y in range(p) if (y*y-x**3-A*x-B)%p==0]
def torsion_bound17(D):
    g=0; used=[]
    for q in sp.primerange(5,400):
        if D*17%q==0: continue
        n=q+1+sum(legendre(x**3-891*D*D*x-648810*D**3,q) for x in range(q))
        g=math.gcd(g,n); used.append([int(q),int(n),int(g)])
        if g in (2,4): break
    assert g in (2,4),(D,g)
    return {'gcd':g,'reductions':used,'torsion_order':4 if D in (1,-4) else 2}
def squareclass_code(a,p):
    u=valuation(a,p); a//=p**u
    return (u%2,a%8) if p==2 else (u%2,legendre(a,p))
def represented_classes(f,p):
    """Finite p-adic disc tree, with both charts; exact Hensel witnesses."""
    allclasses={(i,j) for i in (0,1) for j in ((1,3,5,7) if p==2 else (-1,1))}
    got=set(); pending=[(f,a,1) for a in range(p)]+[(list(reversed(f)),0,1)]
    ndiscs=0; maxdepth=0; roots=[]
    while pending:
        h,a,k=pending.pop(); ndiscs+=1; maxdepth=max(maxdepth,k)
        v=peval(h,a); w=peval(derivative(h),a)
        if v==0 or valuation(v,p)>2*valuation(w,p):
            roots.append({'a':a,'k':k,'reversed':h!=f,'value':str(v),'derivative':str(w)})
            got=allclasses; break
        u=valuation(v,p)
        if k>=u+(3 if p==2 else 1): got.add(squareclass_code(v,p)); continue
        pk=p**k
        pending.extend((h,a+j*pk,k+1) for j in range(p))
    return got,{'classes':sorted(got),'discs':ndiscs,'max_depth':maxdepth,'hensel_roots':roots}
def curve_local(D,p,badclasses):
    d=squareclass(D); f=F[p]; g=(len(f)-3)//2
    for q in (2,p):
        if squareclass_code(d,q) not in badclasses[q]: return False,str(q)
    for q in primefactors(d):
        if q not in (2,p) and not any(peval(f,x)%q==0 for x in range(q)): return False,str(q)
    for q in sp.primerange(3,4*g*g+1):
        if q==p or d%q==0: continue
        # Infinity exists iff the leading coefficient / d is a square.
        if legendre(d,q)==1: continue
        if not any(legendre(d*peval(f,x),q)>=0 for x in range(q)): return False,str(q)
    return True,None
def exact_checks(out):
    out.mkdir(parents=True,exist_ok=True)
    t,z=sp.symbols('t z'); poly=sp.Poly.from_list(F[17],t); f=poly.as_expr()
    fp=sp.diff(f,t); V=3*fp**2-4*f*sp.diff(f,t,2); U=V/(48*f)
    identity=sp.cancel(f*sp.diff(U,t)**2/4-4*U**3+Q(33,12)*U+Q(24030,432))
    assert identity==0
    a,b,c,d,e=F[17]
    I=12*a*e-3*b*d+c*c; J=72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
    assert (I,J)==(33,24030)
    assert int(sp.discriminant(f,t))==-2**8*17**4
    assert [peval(F[17],i)%3 for i in range(3)]==[1,2,2]
    expansions=[]
    for aa,scale,div in [(-5,17,17),(4,17,17**2),(-13,17**2,17**3)]:
        ff=sp.Poly(sp.expand(f.subs(t,aa+scale*z))/div,z)
        assert all(v.q==1 for v in ff.all_coeffs())
        expansions.append(str(sp.Poly(ff,z,modulus=17).as_expr()))
    for dd in (2,10):
        sq={dd*y*y%32 for y in range(32)}
        assert not {peval(F[17],x)%32 for x in range(32)}&sq
        assert not {peval(list(reversed(F[17])),u)%32 for u in range(0,32,2)}&sq
    t_fiber=sp.factor(4*90*f-3*V)
    assert sp.rem(t_fiber,(t*t+9*t+16)**2,t)==0
    trivial_fiber=sp.factor(4*243*f-3*V)
    assert sp.rem(trivial_fiber,(2*t+9)*(2*t*t+10*t+13),t)==0
    assert peval(F[17],Q(-9,2))==Q(17,4)**2
    assert sp.limit(36*U,t,sp.oo)==243
    assert 36*(-4)*U.subs(t,-2)==-207
    witnesses=[]
    for ds,ts in DATA['level17_witnesses'].items():
        D=int(ds); tt=Q(ts); yy=sqrtq(peval(F[17],tt)/D)
        assert yy is not None and yy>0 and fundamental(D) and local17(D)[0]
        witnesses.append({'D':D,'t':str(tt),'y_positive':str(yy)})
    five=[]
    for row in DATA['level17_rank_one_empty']:
        D=row['D']; X=Q(row['x']); Y=sqrtq(X**3-891*D*D*X-648810*D**3); assert Y is not None
        P=(X,Y); T=(Q(90*D),Q(0)); PT=point_add(P,T,-891*D*D)
        entry={'D':D,'P':[str(x) for x in P],'P_plus_T':[str(x) for x in PT],'doubling':[],'fibers':[]}
        for R,q in zip((P,PT),row['doubling_primes']):
            pts=ecpoints(D,q); doubles={point_add_mod(A,A,-891*D*D,q) for A in pts}
            rr=tuple(qmod(x,q) for x in R); assert rr in pts and rr not in doubles
            entry['doubling'].append({'q':q,'reduction':rr,'points':pts,'doubles':sorted(doubles,key=str)})
        for R,q in zip((P,PT),row['fiber_primes']):
            pp=sp.Poly(4*R[0]*f-3*D*V,t).clear_denoms()[1].primitive()[1]
            cf=list(map(int,pp.all_coeffs())); vals=[peval(cf,x)%q for x in range(q)]
            assert cf[0]%q and all(vals)
            entry['fibers'].append({'q':q,'primitive_polynomial':cf,'values':vals,'infinity_value':cf[0]%q})
        five.append(entry)
    Ds=discrims(2000); locals17=[D for D in Ds if local17(D)[0]]
    assert len(Ds)==1219 and len(locals17)==180
    partition={1}|set(map(int,DATA['level17_witnesses']))|set(DATA['level17_rank_zero_empty'])|{r['D'] for r in DATA['level17_rank_one_empty']}
    assert partition==set(locals17) and len(partition)==1+122+52+5
    torsion={str(D):torsion_bound17(D) for D in locals17}
    # Halving equation and ordinate values, with D=1 by homogeneity.
    X=sp.symbols('X'); cubic=X**3-891*X-648810
    half=sp.expand((3*X*X-891)**2-4*cubic*(2*X+90))
    assert sp.expand(half-(X-243)**2*(X+63)**2)==0
    assert cubic.subs(X,243)==3672**2 and cubic.subs(X,-63)==-918**2
    result={'input_sha256':hashlib.sha256((HERE/'input_data.json').read_bytes()).hexdigest(),'fundamental_count_500':len(discrims(500)),'fundamental_count_2000':len(Ds),'local17_count_2000':len(locals17),'local17_obstructions':{str(D):local17(D)[1] for D in Ds if not local17(D)[0]},'locally_soluble17':locals17,'quartic_invariants':[I,J],'quartic_discriminant':int(sp.discriminant(f,t)),'covariant_identity_zero':str(identity),'17_expansions':expansions,'T_fiber':str(t_fiber),'witnesses':witnesses,'rank_one_finite_certificates':five,'torsion':torsion}
    conics={}
    for p in (2,3,5,7,13):
        cc=p**(12//(p-1)); rows=[]
        for D in discrims(500):
            dd=squareclass(D); bad=[q for q in sorted(set([2]+primefactors(dd*cc))) if hilbert(dd,cc,q)==-1]
            rows.append({'D':D,'squarefree':dd,'obstructing_primes':bad,'soluble':not bad})
        conics[str(p)]={'c':cc,'soluble':sum(r['soluble'] for r in rows),'rows':rows}
    assert [conics[str(p)]['soluble'] for p in (2,3,5,7,13)]==[307,307,77,307,83]
    result['conics']=conics
    all_local={}; bad_receipts={}; real_witnesses={}
    for p in (11,17,19,23,29,31,41,47,59,71):
        pol=sp.Poly.from_list(F[p],t); res=int(sp.resultant(pol,pol.diff())); assert set(primefactors(res))<=set([2,p])
        bc={}; receipts={}
        for q in (2,p): bc[q],receipts[str(q)]=represented_classes(F[p],q)
        receipts['resultant']=str(res); bad_receipts[str(p)]=receipts
        candidates=(Q(a,b) for b in range(1,21) for a in range(-20*b,20*b+1))
        tt=next(a for a in candidates if peval(F[p],a)<0); real_witnesses[str(p)]={'t':str(tt),'F':str(peval(F[p],tt))}
        rows=[{'D':D,'soluble':curve_local(D,p,bc)[0],'obstruction':curve_local(D,p,bc)[1]} for D in discrims(500)]
        all_local[str(p)]={'obstructed':sum(not r['soluble'] for r in rows),'rows':rows}
    assert [all_local[str(p)]['obstructed'] for p in (11,17,19,23,29,31,41,47,59,71)]==[0,254,0,211,260,207,261,225,192,229]
    assert all(r['soluble']==local17(r['D'])[0] for r in all_local['17']['rows'])
    result['local_classification']=all_local; result['bad_prime_receipts']=bad_receipts; result['real_negative_witnesses']=real_witnesses
    result['higher_genus_rational_roots']={str(p):[int(r) for r in sp.polys.polytools.ground_roots(sp.Poly.from_list(F[p],t))] for p in (23,29,31,41,47,59,71)}
    assert not any(result['higher_genus_rational_roots'].values())
    (out/'exact_arithmetic.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    (out/'local17.txt').write_text(str(locals17)+'\n')
    (out/'discriminants500.txt').write_text(str(discrims(500))+'\n')
    print(json.dumps({'conic_soluble':[conics[str(p)]['soluble'] for p in (2,3,5,7,13)],'level17':[len(Ds),len(locals17),len(witnesses),len(DATA['level17_rank_zero_empty']),len(five)],'positive_genus_local_obstructions':{p:r['obstructed'] for p,r in all_local.items()},'exact_covariant_and_five_coset_controls':'PASS'}))
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--out',type=Path,required=True); args=ap.parse_args(); exact_checks(args.out)
