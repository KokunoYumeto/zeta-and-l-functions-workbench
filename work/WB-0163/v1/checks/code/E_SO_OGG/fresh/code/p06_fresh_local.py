from pathlib import Path
from collections import deque
from fractions import Fraction as Q
import json,sys,datetime
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar

BASE=ar.BASE
coeff=ar.polys[17]
rev=coeff[::-1]

def valpoly(cs,a):
    out=0
    for c in cs:out=out*a+c
    return out

def deriv(cs):return [c*(len(cs)-1-i) for i,c in enumerate(cs[:-1])]

def psquare(a,p):
    if not a:return True
    u,v=ar.unit(a,p)
    if v%2:return False
    if p==2:return ar.resunit(u,8)==1
    return int(ar.sp.legendre_symbol(ar.resunit(u,p),p))==1

def padic_class(a,p):
    u,v=ar.unit(a,p)
    return [v%2,ar.resunit(u,8) if p==2 else int(ar.sp.legendre_symbol(ar.resunit(u,p),p))]

def certify(d,p):
    # Integral t chart; reciprocal chart s=1/t in p Z_p, including infinity.
    queue=deque([(0,0,'t'),(0,1,'s')]);rejected=[];maxdepth=0
    while queue:
        a,k,chart=queue.popleft();maxdepth=max(k,maxdepth)
        cs=coeff if chart=='t' else rev
        v=valpoly(cs,a)
        if psquare(Q(v,d),p):
            return {'soluble':True,'witness':{'chart':chart,'coordinate':a,'value':str(v),'quotient_class':padic_class(Q(v,d),p) if v else 'zero'},'max_depth':maxdepth}
        vf=ar.valuation(v,p)
        dv=valpoly(deriv(cs),a)
        if dv and vf>2*ar.valuation(dv,p):
            return {'soluble':True,'root_hensel':{'chart':chart,'a':a,'v_f':vf,'v_df':ar.valuation(dv,p)},'max_depth':maxdepth}
        stable=(k>=vf+3 if p==2 else k>vf)
        if stable:
            rejected.append({'chart':chart,'a':a,'k':k,'value':str(v),'v_f':vf,'quotient_class':padic_class(Q(v,d),p)})
            continue
        if k>=20:raise RuntimeError(('uncertified',d,p,a,k,chart))
        queue.extend((a+j*p**k,k+1,chart) for j in range(p))
    return {'soluble':False,'rejected_disks':rejected,'max_depth':maxdepth}

def main():
    local={p:{} for p in (2,17)}
    reps={2:[1,3,5,7,2,6,10,14],17:[1,3,17,51]}
    for p in reps:
        for d in reps[p]:local[p][str(padic_class(d,p))]=dict(representative=d,**certify(d,p))
    root_cache={}
    def roots(q):
        if q not in root_cache:root_cache[q]=[a for a in range(q) if valpoly(coeff,a)%q==0]
        return root_cache[q]
    allrows=[]
    for D in range(-2000,2001):
        if not ar.isfund(D):continue
        d=ar.squareclass(D)
        obstructions=[]
        for p in (2,17):
            if not local[p][str(padic_class(d,p))]['soluble']:obstructions.append(p)
        good_roots={}
        for q in ar.fac(d):
            if q in (2,17):continue
            rr=roots(q)
            if not rr:obstructions.append(q)
            else:good_roots[q]=rr[0]
        allrows.append({'D':D,'squarefree_d':d,'obstructions':sorted(obstructions),'good_prime_root_witnesses':good_roots,'everywhere_locally_soluble':not obstructions})
    ELS=[row['D'] for row in allrows if row['everywhere_locally_soluble']]
    known={d for d,t in ar.points}
    remaining=[d for d in ELS if d not in known]
    report={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'method':'Exact p-adic squareclass disk certificates at 2 and 17; simple roots modulo each other prime dividing the squarefree twist; good-reduction Hasse bound at remaining primes; real point at infinity for positive twists, t=0 for negative twists.',
            'special_local_certificates':local,'all_twists':allrows,'ELS':ELS,'ELS_without_supplied_points':remaining,
            'counts':{'universe':len(allrows),'local_obstruction':len(allrows)-len(ELS),'ELS':len(ELS),'provided_soluble':len(known),'ELS_without_provided_point':len(remaining)},
            'provided_points_with_local_obstruction':sorted(known-set(ELS))}
    p=BASE/'records/p06_fresh_local.json';p.write_text(json.dumps(report,indent=2,sort_keys=True))
    print(json.dumps({'counts':report['counts'],'remaining':remaining,'special_criteria':{p:{cl:v['soluble'] for cl,v in data.items()} for p,data in local.items()},'report':str(p)},indent=2))

if __name__=='__main__':main()
