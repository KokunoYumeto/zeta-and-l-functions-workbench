#!/usr/bin/env python3
"""Directed interval Mellin certificates; no numerical zero tests.

mpmath.iv supplies directed interval arithmetic. Every coefficient is exact;
central vanishings are separately supplied by exact modular symbols.
"""
import argparse, json, math, sys, time
from pathlib import Path
from fractions import Fraction
import mpmath as mp
import sympy as sp

mp.iv.prec=125
mp.mp.prec=180
iv=mp.iv
HERE=Path(__file__).resolve().parent
DATA=json.loads((HERE/'input_data.json').read_text())
def lower(x): return mp.mpf(x._mpi_[0])
def upper(x): return mp.mpf(x._mpi_[1])
def interval(a,b): return iv.mpf([a,b])
def qiv(q):
    q=Fraction(q)
    return iv.mpf(q.numerator)/q.denominator
def receipt(x):
    return {'lower_decimal_approx':mp.nstr(lower(x),40),'upper_decimal_approx':mp.nstr(upper(x),40),'exact_binary_endpoints':[list(a) for a in x._mpi_]}
def char_values(D): return [int(sp.kronecker_symbol(D,a)) for a in range(abs(D))]
def tail(c,M,k): return 4*iv.exp(-c*(M+1))/((c*(M+1))**k*(1-iv.exp(-c)))
def kernel1_step(c,n,subdivisions):
    h=iv.mpf(1)/subdivisions
    def fun(x): return iv.exp(-c*x)/x
    lo=sum((fun(n+(j+iv.mpf('0.5'))*h) for j in range(subdivisions)),iv.mpf(0))*h
    hi=((fun(iv.mpf(n))+fun(iv.mpf(n+1)))/2+sum((fun(n+j*h) for j in range(1,subdivisions)),iv.mpf(0)))*h
    return interval(lower(lo),upper(hi))
def E1_series(x):
    """E1=-gamma-log(x)-sum((-x)^j/(j*j!)); alternating tail."""
    total=-iv.euler-iv.log(x);term=iv.mpf(1)
    xx=upper(x);goal=mp.mpf(2)**-155
    for j in range(1,501):
        term*=-x/j;total-=term/j
        rem=upper(abs(term)*x/(j+1)**2)
        if j>xx and rem<goal:return total+interval(-rem,rem)
    raise ArithmeticError('E1 series did not converge')
def read_vector(line):return [Fraction(a.strip()) for a in line.strip()[1:-1].split(',')]
def embeddings(work,only_p):
    y,x=sp.symbols('y x'); forms={}
    for line in (work/'newform_fields.tsv').read_text().splitlines():
        pp,jj,ppoly,BB=line.split('|');p,j,B=int(pp),int(jj),int(BB)
        if p!=only_p:continue
        cf=read_vector(ppoly)
        P=sp.Poly.from_list(cf,y);g=P.degree();isolations=P.intervals(eps=sp.Rational(1,2**145))
        assert len(isolations)==g and all(m==1 for _,m in isolations)
        raw=[read_vector(a) for a in (work/f'coefficients_{p}_{j}.txt').read_text().splitlines()]
        assert len(raw)==B+1 and raw[0]==[0]*g and raw[1]==[1]+[0]*(g-1)
        a2=sum(sp.Rational(a.numerator,a.denominator)*y**k for k,a in enumerate(raw[2]))
        minpoly=sp.Poly(sp.resultant(P.as_expr(),x-a2,y),x).monic()
        embed=[];roots=[]
        for (lo,hi),m in isolations:
            alpha=interval(lower(qiv(str(lo))),upper(qiv(str(hi))));roots.append([str(lo),str(hi)])
            powers=[iv.mpf(1)]
            for k in range(1,g):powers.append(powers[-1]*alpha)
            embed.append([sum((qiv(a)*powers[k] for k,a in enumerate(v)),iv.mpf(0)) for v in raw])
        forms.setdefault(p,[]).append({'id':j,'degree':g,'polynomial':ppoly,'root_intervals':roots,'a2_minpoly':str(minpoly.as_expr()),'coefficients':embed})
    dest=work/'real_embedding_isolations.json';metadata=json.loads(dest.read_text()) if dest.exists() else {}
    metadata.update({str(p):[{k:v for k,v in f.items() if k!='coefficients'} for f in fs] for p,fs in forms.items()})
    dest.write_text(json.dumps(metadata,indent=2)+'\n')
    return forms
def first_derivative(c,M,D,coefficients,prefix=23):
    """Coarse convexity recurrence after prefix; exact series in prefix."""
    char=char_values(D);old=iv.exp(-c*(M+1));rho=iv.exp(c);half=iv.exp(c/2)
    K=interval(0,upper(old/(c*(M+1))));sums=[iv.mpf(0) for _ in coefficients]
    for n in range(M,0,-1):
        if n>prefix:
            mid=old*half;new=old*rho
            lo=mid/(iv.mpf(n)+iv.mpf('0.5'));hi=(old/(n+1)+new/n)/2
            K+=interval(lower(lo),upper(hi));old=new
        else:K=E1_series(c*n)
        ch=char[n%abs(D)]
        if ch:
            factor=2*ch*K/n
            for j,cf in enumerate(coefficients):sums[j]+=cf[n]*factor
    err=upper(tail(c,M,1));return [s+interval(-err,err) for s in sums]
def second_derivative(c,M,D,coefficients):
    """K2 quadrature: 16 subintervals through n=50, then one.

    Beyond 50, K1 at the midpoint is bounded by the same two quadrature
    rules on [n+1/2,n+1]. All divisions and exponentials are directed.
    At n<=50, E1's convergent series bounds each quadrature node.
    """
    char=char_values(D);old=iv.exp(-c*(M+1));rho=iv.exp(c);half=iv.exp(c/2);quarter=iv.exp(c/4)
    K1=interval(0,upper(old/(c*(M+1))));K2=interval(0,upper(old/(c*(M+1))**2));sums=[iv.mpf(0) for _ in coefficients]
    for n in range(M,0,-1):
        if n>50:
            mid=old*half;new=old*rho
            halflo=old*quarter/(iv.mpf(n)+iv.mpf('0.75'))/2
            halfhi=(old/(n+1)+mid/(iv.mpf(n)+iv.mpf('0.5')))/4
            kmid=K1+interval(lower(halflo),upper(halfhi))
            lo1=mid/(iv.mpf(n)+iv.mpf('0.5'));hi1=(old/(n+1)+new/n)/2
            knew=K1+interval(lower(lo1),upper(hi1))
            lo2=kmid/(iv.mpf(n)+iv.mpf('0.5'));hi2=(K1/(n+1)+knew/n)/2
            K2+=interval(lower(lo2),upper(hi2));K1=knew;old=new
        else:
            def f(x):return E1_series(c*x)/x
            lo=sum((f(iv.mpf(n)+iv.mpf(2*j+1)/32) for j in range(16)),iv.mpf(0))/16
            hi=(f(iv.mpf(n))/2+f(iv.mpf(n+1))/2+sum((f(iv.mpf(n)+iv.mpf(j)/16) for j in range(1,16)),iv.mpf(0)))/16
            K2+=interval(lower(lo),upper(hi))
        ch=char[n%abs(D)]
        if ch:
            fac=2*ch*K2/n
            for j,cf in enumerate(coefficients):sums[j]+=cf[n]*fac
    err=upper(tail(c,M,2));return [s+interval(-err,err) for s in sums]
def higher(work):
    rows=[a.split('|') for a in (work/'central_symbols.tsv').read_text().splitlines()];results=[];counts={1:0,2:0}
    for p in (23,29,31,41,47,59,71):
        forms=embeddings(work,p)
        started=time.monotonic();g=sum(f['degree'] for f in forms[p]);levelrows=[r for r in rows if int(r[0])==p]
        targets=[r for r in levelrows if int(r[3])==-1 or int(r[2])<g]
        for idx,r in enumerate(targets):
            D,rank,sign=int(r[1]),int(r[2]),int(r[3]);k=1 if sign==-1 else 2
            chosen=forms[p]
            if p==71 and k==2:
                # v*P_A(T)=0 means the central nonzero component is A;
                # therefore factor B must be certified at order two.
                vanish='x**3 + x**2 - 4*x - 3' if int(r[5])==0 else 'x**3 - 5*x + 3'
                chosen=[f for f in forms[p] if f['a2_minpoly']==vanish]
                assert len(chosen)==1,(D,vanish,[f['a2_minpoly'] for f in forms[p]])
            cf=[a for f in chosen for a in f['coefficients']];ids=[(f['id'],j) for f in chosen for j in range(f['degree'])]
            assert len(cf)==(g if k==1 else g-rank)
            N=p*D*D//math.gcd(p,D);c=2*iv.pi/iv.sqrt(N);M=int(mp.ceil((24 if k==1 else 30)/lower(c)))+(0 if k==1 else 1);prefix=23
            if k==1:
                sums=first_derivative(c,M,D,cf,prefix)
                while any(lower(s)<=0 for s in sums):
                    prefix*=2
                    assert prefix<=512,(p,D,[receipt(s) for s in sums])
                    sums=first_derivative(c,M,D,cf,prefix)
            else:sums=second_derivative(c,M,D,cf)
            assert all(lower(s)>0 for s in sums),(p,D,k,[receipt(s) for s in sums])
            for ident,s in zip(ids,sums):
                results.append({'p':p,'D':D,'orbit':ident[0],'real_embedding_index':ident[1],'derivative_order':k,'quantity':'Lprime(1)' if k==1 else 'Lsecond(1)/2','conductor':N,'M':M,'direct_E1_prefix':prefix if k==1 else None,'precision_bits':iv.prec,'enclosure':receipt(s)})
                counts[k]+=1
            if idx%20==0:print('HIGHER',p,idx+1,'/',len(targets),'counts',counts,'elapsed',round(time.monotonic()-started,1),flush=True)
            # Save a small reproducible checkpoint after each twist.
            (work/'higher_derivatives.json').write_text(json.dumps(results,indent=2)+'\n')
        print('HIGHER LEVEL COMPLETE',p,'counts',counts,'seconds',round(time.monotonic()-started,1),flush=True)
        del forms,cf,chosen
    assert counts=={1:3938,2:55},counts
    print('ALL HIGHER DERIVATIVES PASS',counts,flush=True)
def level17(work):
    coefficients=json.loads((work/'coefficients17.json').read_text().splitlines()[-1])
    results=[]
    for row in DATA['level17_rank_one_empty']:
        started=time.monotonic();D=row['D'];N=17*D*D//math.gcd(17,D);c=2*iv.pi/iv.sqrt(N)
        M=int(mp.ceil(29/lower(c)));assert M>=29/lower(c) and M-1<29/upper(c)
        char=char_values(D);K=interval(0,upper(iv.exp(-c*(M+1))/(c*(M+1))));S=iv.mpf(0)
        for n in range(M,0,-1):
            K+=kernel1_step(c,n,4)
            a=coefficients[n-1]*char[n%abs(D)]
            if a:S+=(2*iv.mpf(a)/n)*K
        error=tail(c,M,1);S+=interval(-upper(error),upper(error));bounds=row['derivative_1000_bounds']
        assert lower(S)*1000>bounds[0] and upper(S)*1000<bounds[1],(D,receipt(S),bounds)
        results.append({'D':D,'conductor':N,'M':M,'subdivisions':4,'precision_bits':iv.prec,'Lprime':receipt(S),'tail_upper':mp.nstr(upper(error),30),'manuscript_1000_bounds':bounds})
        print('LEVEL17',D,mp.nstr(lower(S)*1000,16),mp.nstr(upper(S)*1000,16),'seconds',round(time.monotonic()-started,2),flush=True)
    (work/'derivatives17.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--work',type=Path,required=True);ap.add_argument('--mode',choices=['level17','higher'],default='level17');a=ap.parse_args();(level17 if a.mode=='level17' else higher)(a.work)
