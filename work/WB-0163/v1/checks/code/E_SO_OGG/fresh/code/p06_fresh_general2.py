from pathlib import Path
from fractions import Fraction as Q
import sympy as sp
import ast,json,sys
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar
BASE=ar.BASE
u,t=sp.symbols('u t')

def substitute_h(cp,num,den):
    h=len(cp)-1
    return sp.Poly(sum(c*num**(h-i)*den**i for i,c in enumerate(cp)),u)

def main():
    cycles={};rows=[]
    for line in (BASE/'records/p06_fresh_polclass.txt').read_text().splitlines():
        D,cp=ast.literal_eval(line);h=len(cp)-1
        a=substitute_h(cp,(u+256)**3,u*u)
        b=substitute_h(cp,(u+16)**3,u)
        hor=sp.gcd(a,b).monic()
        c=sp.Poly(sp.resultant(hor.as_expr(),u*u-(t-24)*u+4096,u),t).monic()
        chi=int(sp.kronecker_symbol(-D,2))
        if chi==1:
            scalar,facts=sp.sqf_list(c);assert scalar==1
            assert all(e%2==0 for f,e in facts)
            c=sp.Poly(1,t)
            for f,e in facts:c*=f**(e//2)
        assert c.degree()==h,(D,hor,c)
        cycles[D]=c
    items=list(cycles.items())
    for i,(D,a) in enumerate(items):
        for d,b in items[i+1:]:
            norm=abs(int(sp.resultant(a.as_expr(),b.as_expr(),t)))
            pred=Q(1)
            exps={q:v/2 for q,v in ar.S(2,D,d).items() if v}
            assert all(v.denominator==1 for v in exps.values())
            for q,v in exps.items():pred*=Q(q)**v.numerator
            rows.append({'p':2,'D':D,'d':d,'hD':a.degree(),'hd':b.degree(),'resultant':str(norm),'predicted':str(pred),'match':norm==pred,'exponents':{q:str(e) for q,e in exps.items()}})
    report={'method':'Exact horizontal-cycle elimination using j=(u+256)^3/u² and j(2tau)=(u+16)^3/u with u=(eta/eta2)^24; Hilbert class polynomials from PARI polclass; compare absolute resultants to universal exponent formula. Controls only, not a proof for arbitrary discriminants.','cycle_polynomials':{D:str(c.as_expr()) for D,c in cycles.items()},'checks':rows,'all_match':all(r['match'] for r in rows)}
    (BASE/'records/p06_fresh_general2.json').write_text(json.dumps(report,indent=2))
    print(json.dumps({'cycles':len(cycles),'pairs':len(rows),'all_match':report['all_match'],'defects':[r for r in rows if not r['match']]},indent=2),flush=True)

if __name__=='__main__':main()
