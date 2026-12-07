from pathlib import Path
from fractions import Fraction as Q
from math import gcd,factorial
import json,ast,sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar
BASE=ar.BASE

def conv(a,b,n):
    out=[Q(0)]*n
    for i,x in enumerate(a[:n]):
        if not x:continue
        for j,y in enumerate(b[:n-i]):
            if y:out[i+j]+=x*y
    return out

def divseries(a,b,n):
    assert b[0]
    out=[Q(0)]*n
    for k in range(n):out[k]=(a[k] if k<len(a) else Q(0))-sum(b[j]*out[k-j] for j in range(1,min(k+1,len(b)))) ;out[k]/=b[0]
    return out

def eta_unit(p,k,n):
    arr=[Q(1)]+[Q(0)]*(n-1)
    for j in range(1,n):
        if j%p==0:continue
        factor=[Q(0)]*n
        for v in range(min(k,(n-1)//j)+1):factor[v*j]=Q((-1)**v*int(sp.binomial(k,v)))
        arr=conv(arr,factor,n)
    return arr

def echelon_basis(raw):
    g=len(raw)
    A=sp.Matrix([[sp.Rational(raw[j][i]) for j in range(g)] for i in range(1,g+1)])
    inv=A.inv()
    return [[sum(Q(int(inv[j,k].p),int(inv[j,k].q))*Q(raw[j][n]) for j in range(g)) for n in range(len(raw[0]))] for k in range(g)]

def hecke_first2(v,k):
    cur=v[:]
    for _ in range(k):
        cur=[Q(0)]+[(cur[2*n] if 2*n<len(cur) else 0)+(2*cur[n//2] if n%2==0 else 0) for n in range(1,len(cur)//2)]
    return cur[1]

def main():
    data={}
    for line in (BASE/'records/p06_fresh_modular_basis1500.txt').read_text().splitlines():
        p,raw,cp=ast.literal_eval(line);data[p]=(raw,cp)
    x=sp.symbols('x');results=[];fn_data={}
    for p in ar.polys:
        d=gcd(12,p-1);a=(p-1)//d;k=24//d;b=p**(k//2);n=2*a+5
        G=eta_unit(p,k,n)
        if p not in data:
            t=[Q(0)]*n
            t[0]=1
            # t=q^-1*unit + b*q/unit + k, represented by q*t.
            inv=divseries([Q(1)],G,n)
            for j in range(1,n):t[j]=G[j]+(b*inv[j-2] if j>=2 else 0)
            t[1]+=k
            g=0;C=None
        else:
            raw,cp=data[p];g=len(raw);ef=echelon_basis(raw)
            cp_poly=sp.Poly.from_list(cp,x)
            assert sp.gcd(cp_poly,cp_poly.diff()).degree()==0
            if g==1:
                f=ef[0]
                H=[Q(1)]+[Q(24*(int(sp.divisor_sigma(j))-p*(int(sp.divisor_sigma(j//p)) if j%p==0 else 0)),p-1) for j in range(1,len(f))]
                t=divseries(H,f[1:],n)
                constant=t[1];t[1]=0
                relevant=[f]
                fn_data[p]={'genus':g,'numerator':[str(c) for c in H],'denominator':[str(c) for c in f],'constant_shift':str(-constant)}
            else:
                numerator=ef[g-2];denominator=ef[g-1]
                t=divseries(numerator[g-1:],denominator[g:],n)
                constant=t[1];t[1]=0
                relevant=[numerator,denominator]
                fn_data[p]={'genus':g,'numerator':[str(c) for c in numerator],'denominator':[str(c) for c in denominator],'constant_shift':str(-constant)}
            moments=[[hecke_first2(v,j) for j in range(g)] for v in relevant]
            maxmom=max(abs(v) for row in moments for v in row)
            C=g*(4**(g-1))*(6**((g-1)*(g-2)//2))*maxmom
            fn_data[p]['hecke_2_charpoly']=cp
            fn_data[p]['hecke_moments']=[[str(c) for c in row] for row in moments]
            fn_data[p]['coefficient_bound_C']=str(C)
        # Solve P(t)=G+b/G from polar part and constant.
        powers=[[Q(1)]]
        for j in range(1,a+1):powers.append(conv(powers[-1],t,a+1))
        target=G[:a+1]
        P=[Q(0)]*(a+1)
        for j in range(a,-1,-1):
            cj=target[a-j];P[j]=cj
            for r in range(a-j,a+1):
                ii=r-(a-j)
                if ii<len(powers[j]):target[r]-=cj*powers[j][ii]
        assert all(v==0 for v in target)
        Ppoly=sum(sp.Rational(c.numerator,c.denominator)*x**j for j,c in enumerate(P))
        disc=sp.Poly(Ppoly**2-4*b,x)
        scalar,factors=sp.sqf_list(disc)
        assert scalar==1
        F=sp.Poly(1,x);R=sp.Poly(1,x)
        for fact,mult in factors:
            R*=fact**(mult//2)
            if mult%2:F*=fact
        expected=sp.Poly.from_list(ar.polys[p],x)
        assert sp.expand(Ppoly**2-4*b-R.as_expr()**2*F.as_expr())==0
        same=F==expected
        row={'p':p,'genus':g,'eta_exponent':k,'eta_pole_order':a,'eta_fricke_norm':b,'trace_polynomial':str(Ppoly),
             'square_factor':str(R.as_expr()),'reconstructed_cover':str(F.as_expr()),'matches_supplied':same,
             'first_t_coeffs':[str(c) for c in t[:12]],'modular_coefficient_bound_C':str(C) if C else None}
        results.append(row);print(json.dumps(row),flush=True)
    (BASE/'records/p06_fresh_covers.json').write_text(json.dumps({'method':'Independent exact cusp-form basis (PARI mfinit/mfbasis/mfcoefs), echelon normalization, eta trace principal-part identity, exact squarefree decomposition.','results':results,'all_match':all(r['matches_supplied'] for r in results)},indent=2))
    (BASE/'records/p06_fresh_evaluation_forms.json').write_text(json.dumps(fn_data))

if __name__=='__main__':main()
