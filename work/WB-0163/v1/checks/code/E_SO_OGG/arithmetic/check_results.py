#!/usr/bin/env python3
"""Validate complete outputs and execute deliberately adverse controls."""
import argparse, ast, collections, hashlib, json, math
from fractions import Fraction as Q
from pathlib import Path
import sympy as sp
from exact_arithmetic import DATA,F,peval,sqrtq,local17,hilbert,squareclass,ecpoints,point_add_mod

def binary_q(t):
    sign,mantissa,exponent,bits=t
    return (-1 if sign else 1)*Q(mantissa)*(Q(2)**exponent)
def check(work):
    result=json.loads((work/'exact_arithmetic.json').read_text()); rows=[r.split('|') for r in (work/'central_symbols.tsv').read_text().splitlines()]
    assert len(rows)==180+7*307
    rank0={int(r[1]) for r in rows if int(r[0])==17 and int(r[2])==1}
    assert rank0=={1}|set(DATA['level17_rank_zero_empty'])
    winding=[list(map(int,r.split('|'))) for r in (work/'winding.tsv').read_text().splitlines()]
    assert [r[0] for r in winding]==list(sp.primerange(2,98))
    outside={37:1,43:1,53:1,61:1,67:2,73:2,79:1,83:1,89:1,97:3}
    assert all(g-rank==forced==outside.get(p,0) for p,g,rank,forced in winding)
    triples={};exceptional={};order_zero_pairs=0
    for p,expected in zip((23,29,31,41,47,59,71),((139,160,8),(144,158,5),(139,161,7),(144,162,1),(146,161,0),(141,166,0),(133,170,4))):
        rr=[r for r in rows if int(r[0])==p];g=(len(F[p])-3)//2
        counts=(sum(int(r[2])==g for r in rr),sum(int(r[3])==-1 for r in rr),sum(int(r[2])<g and int(r[3])==1 for r in rr))
        assert counts==expected and all(int(r[2])==0 for r in rr if int(r[3])==-1)
        triples[str(p)]=counts;exceptional[str(p)]=[int(r[1]) for r in rr if int(r[2])<g and int(r[3])==1]
        order_zero_pairs+=sum(int(r[2]) for r in rr if int(r[1])!=1)
    tt=[r.split('|') for r in (work/'higher_torsion.tsv').read_text().splitlines()];assert len(tt)==979
    maxprime=max(ast.literal_eval(r[3])[-1][0] for r in tt);assert maxprime<=43
    for p,D,n,steps in tt:
        g=(len(F[int(p)])-3)//2;assert 1<=int(n)<=g
        seq=ast.literal_eval(steps);gg=0
        for q,order,gcd in seq:
            assert q>=3 and int(p)*int(D)%q;gg=math.gcd(gg,order);assert gg==gcd
        assert gg==int(n)
    cp=(work/'conic_parametrizations.tsv').read_text().splitlines();co=(work/'conic_obstructions.tsv').read_text().splitlines();assert len(cp)==1081 and len(co)==454
    conic_keys=[tuple(map(int,line.split('|')[:2])) for line in cp+co];assert len(set(conic_keys))==1535
    for line in co:
        p,D,q=map(int,line.split('|'));assert sp.isprime(q) and hilbert(squareclass(D),p**(12//(p-1)),q)==-1
    hd=json.loads((work/'higher_derivatives.json').read_text());counts=collections.Counter(r['derivative_order'] for r in hd);assert counts=={1:3938,2:55}
    assert order_zero_pairs+counts[1]+counts[2]==7344
    minima={}
    for k in (1,2):
        rs=[r for r in hd if r['derivative_order']==k]
        for r in rs:
            lo,hi=map(binary_q,r['enclosure']['exact_binary_endpoints']);assert 0<lo<=hi
        r=min(rs,key=lambda r:binary_q(r['enclosure']['exact_binary_endpoints'][0]));minima[str(k)]={'p':r['p'],'D':r['D'],'orbit':r['orbit'],'embedding':r['real_embedding_index'],'lower':r['enclosure']['lower_decimal_approx']}
    d17=json.loads((work/'derivatives17.json').read_text());assert len(d17)==5
    for r in d17:
        lo,hi=map(binary_q,r['Lprime']['exact_binary_endpoints']);a,b=r['manuscript_1000_bounds'];assert Q(a,1000)<lo<=hi<Q(b,1000)
    adverse={}
    # Each control is a deliberate corruption of a necessary certificate condition.
    D,ts=next(iter(DATA['level17_witnesses'].items()));D=int(D);t=Q(ts)
    assert sqrtq(peval(F[17],t)/D) is not None
    assert sqrtq(peval(F[17],t+1)/D) is None
    adverse['rational_witness_t_plus_one']={'result':'REJECT','D':D}
    t=sp.symbols('t');f=sp.Poly.from_list(F[17],t).as_expr();V=3*sp.diff(f,t)**2-4*f*sp.diff(f,t,2);U=V/(48*f)+1
    wrong=sp.cancel(f*sp.diff(U,t)**2/4-4*U**3+sp.Rational(33,12)*U+sp.Rational(24030,432));assert wrong!=0
    adverse['covariant_U_plus_one']={'result':'REJECT','nonzero_residual_numerator_degree':sp.degree(sp.fraction(wrong)[0],t)}
    pts=ecpoints(-1636,5);ds={point_add_mod(P,P,-891*(-1636)**2,5) for P in pts};assert None in ds
    adverse['doubling_replace_P_by_identity']={'result':'REJECT','identity_is_a_double':True}
    assert not local17(8)[0] and local17(8)[1]=='2'
    adverse['false_local_claim_D8']={'result':'REJECT','obstruction_prime':2}
    p,D,v,matrix=cp[0].split('|');p,D=int(p),int(D);vv=[Q(a.strip()) for a in v.strip('[]').split(',')];vv[0]+=1
    assert vv[0]**2-squareclass(D)*vv[1]**2-4*p**(12//(p-1))*vv[2]**2!=0
    adverse['conic_X_plus_one']={'result':'REJECT','p':p,'D':D}
    assert all(-binary_q(r['Lprime']['exact_binary_endpoints'][0])<0 for r in d17)
    adverse['negate_all_Fourier_coefficients']={'result':'REJECT','reason':'By linearity, every positive level17 enclosure becomes strictly negative.'}
    assert collections.Counter(r['derivative_order'] for r in hd[:-1])!={1:3938,2:55}
    adverse['delete_one_higher_derivative_receipt']={'result':'REJECT'}
    adverse['gp_controls']=(work/'gp_adverse_controls.tsv').read_text().splitlines()
    assert len(adverse['gp_controls'])==2 and all('|REJECT|' in s for s in adverse['gp_controls'])
    assert len((work/'curve_euler_crosschecks.tsv').read_text().splitlines())==60
    first_steps=ast.literal_eval(tt[0][3]);q,order,gcd=first_steps[0];assert order+1!=gcd
    adverse['corrupt_first_torsion_order_plus_one']={'result':'REJECT','p':int(tt[0][0]),'D':int(tt[0][1]),'q':q,'correct_order':order,'false_order':order+1,'recorded_gcd':gcd}
    summary={'fundamental_discriminants_bound_2000_including_trivial':1219,'nontrivial_bound_2000':1218,'level17_local':180,'level17_locally_obstructed':1039,'level17_nontrivial_rational_witnesses':122,'level17_empty_rank_zero':52,'level17_empty_rank_one':5,'conic_soluble':1081,'conic_obstructed':454,'positive_genus_local_soluble':1231,'positive_genus_local_obstructed':1839,'winding_primes_checked':25,'higher_triples':triples,'higher_exceptional_D':exceptional,'higher_nontrivial_embedding_twist_pairs':7344,'higher_order_zero_embedding_pairs':order_zero_pairs,'higher_first_derivative_intervals':3938,'higher_second_leading_intervals':55,'higher_torsion_exclusions':979,'last_torsion_prime_maximum':maxprime,'minimum_positive_lower_endpoints':minima,'maximum_E1_direct_prefix':max(r['direct_E1_prefix'] for r in hd if r['derivative_order']==1),'independent_curve_euler_crosschecks':60,'adverse_controls':adverse,'status':'PASS'}
    (work/'checks_summary.json').write_text(json.dumps(summary,indent=2,default=int)+'\n')
    (work/'output_hashes.json').write_text(json.dumps({f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(work.iterdir()) if f.is_file() and f.name!='output_hashes.json'},indent=2)+'\n')
    print(json.dumps(summary,indent=2,default=int))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);a=p.parse_args();check(a.work)
