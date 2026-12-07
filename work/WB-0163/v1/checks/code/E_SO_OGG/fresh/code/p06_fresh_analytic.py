from pathlib import Path
from fractions import Fraction as Q
from math import isqrt,ceil
import json,ast,re,datetime,sys
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar

BASE=ar.BASE
B=10**40

def ceildiv(a,b):return -((-a)//b)
def ifrac(q):return [q.numerator*B//q.denominator,ceildiv(q.numerator*B,q.denominator)]
def mul(a,b):return [a[0]*b[0]//B,ceildiv(a[1]*b[1],B)]
def div(a,b):return [a[0]*B//b[1],ceildiv(a[1]*B,b[0])]
def add(a,b):return [a[0]+b[0],a[1]+b[1]]

def atan_bounds(x,k):
    s=sum(((-1)**j)*x**(2*j+1)/(2*j+1) for j in range(k))
    nxt=((-1)**k)*x**(2*k+1)/(2*k+1)
    return min(s,s+nxt),max(s,s+nxt)

a=atan_bounds(Q(1,5),40);b=atan_bounds(Q(1,239),12)
PI=(16*a[0]-4*b[1],16*a[1]-4*b[0])

def lam_q(N):
    scale=10**50
    s=isqrt(N*scale*scale)
    lo=2*PI[0]*scale/(s+1);hi=2*PI[1]*scale/s
    return lo,hi

def exp_minus_bounds(x):
    assert 0<x<1
    term=Q(1);ss=Q(1)
    for k in range(1,42):
        term*=-x/k;ss+=term
        if k==40:upper=ss
    return ss,upper

def qbounds(N):
    lo,hi=lam_q(N)
    low=exp_minus_bounds(hi)[0];up=exp_minus_bounds(lo)[1]
    return [ifrac(low)[0],ifrac(up)[1]], [ifrac(lo)[0],ifrac(hi)[1]]

def dec(x):
    neg=x<0;x=abs(x)
    return ('-' if neg else '')+str(x//B)+'.'+str(x%B).zfill(40)

def cf(x,n):
    t=[0,0]
    for j in range(n,0,-1):
        den=add([B,B] if j%2 else x,t)
        num=((j+1)//2)*B
        t=[num*B//den[1],ceildiv(num*B,den[0])]
    den=add(x,t)
    return [B*B//den[1],ceildiv(B*B,den[0])]

def e1bounds(x,qn,weight_num,weight_den,term_tol):
    # Stieltjes continued fraction: even convergents upper, odd lower.
    lower=0;upper=div(qn,x)[1]
    if ceildiv((upper-lower)*weight_num,weight_den)<=term_tol:return [lower,upper],0
    n=2
    while True:
        hlow=cf(x,n-1)[0];hupp=cf(x,n)[1]
        bounds=mul(qn,[hlow,hupp])
        if ceildiv((bounds[1]-bounds[0])*weight_num,weight_den)<=term_tol:return bounds,n
        n*=2
        if n>2**22:raise RuntimeError(('continued fraction limit',x,n))

def main():
    coeff=ast.literal_eval((BASE/'records/p06_fresh_coefficients.txt').read_text())
    local=json.loads((BASE/'records/p06_fresh_local.json').read_text())
    ds=local['ELS_without_supplied_points']
    negsign={-1636,-1412,-1124,901,1292}
    results=[]
    for D in ds:
        N=D*D*(1 if D%17==0 else 17)
        q,lam=qbounds(N)
        chi=[int(ar.sp.kronecker_symbol(D,n)) for n in range(abs(D))]
        sign=-1 if D in negsign else 1
        M=ceildiv((40 if sign==-1 else 80)*B,lam[0])
        assert M+1<=len(coeff)
        total=[0,0];qn=[B,B];cfmax=0;cfwork=0;terms=0
        term_tol=B//(10000*M) # Total continued-fraction width <= 1e-4.
        for n in range(1,M+1):
            qn=mul(qn,q)
            an=coeff[n-1]*chi[n%abs(D)]
            if an==0:continue
            terms+=1
            if sign==1:kernel=qn
            else:
                kernel,depth=e1bounds([lam[0]*n,lam[1]*n],qn,2*abs(an),n,term_tol)
                cfmax=max(cfmax,depth);cfwork+=depth
            if an>0:
                total[0]+=(2*an*kernel[0])//n
                total[1]+=ceildiv(2*an*kernel[1],n)
            else:
                total[0]+=(2*an*kernel[1])//n
                total[1]+=ceildiv(2*an*kernel[0],n)
        qnext=mul(qn,q)
        tail=ceildiv(4*qnext[1]*B,B-q[1])
        if sign==-1:tail=ceildiv(tail*B,lam[0]*(M+1))
        total=[total[0]-tail,total[1]+tail]
        row={'D':D,'conductor':N,'root_number':sign,'derivative_order':0 if sign==1 else 1,
             'terms_cutoff':M,'nonzero_terms':terms,'interval_lower':dec(total[0]),'interval_upper':dec(total[1]),
             'positive_certified':total[0]>0,'tail_bound':dec(tail),'fixed_point_scale':str(B),
             'max_CF_depth':cfmax,'total_CF_depth':cfwork}
        results.append(row)
        (BASE/'records/p06_fresh_analytic.json').write_text(json.dumps({'method':'Exact rational/fixed-point outward intervals: Machin pi; integer sqrt; alternating exp Taylor; functional equation; positive Stieltjes continued-fraction bounds for E1; |a_n|<=2n tail. Coefficients and root numbers use exact PARI elliptic algorithms.','results':results,'complete':len(results)==len(ds)},indent=2))
        print(json.dumps({k:row[k] for k in ('D','derivative_order','interval_lower','interval_upper','positive_certified','terms_cutoff','max_CF_depth')}),flush=True)
    print('All complete:',len(results),'; all positive:',all(r['positive_certified'] for r in results),flush=True)

if __name__=='__main__':main()
