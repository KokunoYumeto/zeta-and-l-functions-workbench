#!/usr/bin/env python3
"""Independent referee checks, paper 06, using exact integer arithmetic.

This file is audit work, not a manuscript edit. External PDF copies are kept
outside audit_work. Tsukazaki data below were transcribed from the primary
2013 thesis, Appendix A, Tables A.1--A.10, printed pp. 94--104.
Run from any directory. The accompanying model_input.json contains all literal
model inputs; no intake manuscript or cached external source is accessed.
"""
from pathlib import Path
from hashlib import sha256
import json
from math import gcd, isqrt
import sympy as sp

INPUT = Path(__file__).with_name('model_input.json')
data = json.loads(INPUT.read_text())
t = sp.Symbol('t')
u = sp.Symbol('u')
models = {int(p): sum(sp.Integer(c)*t**i for i,c in enumerate(coeffs))
          for p,coeffs in data['models'].items()}
assert len(models) == 15

# (p, constant term of u, f_p(u), printed page with model).
tsukazaki = [
    (11, 5, (u+1)*(u**3-17*u**2+19*u-7), 94),
    (17, 3, u**4-10*u**3-3*u**2+4*u-8, 95),
    (19, 2, (u+2)*(u**3-10*u**2+12*u-4), 96),
    (23, 2, (u**3-u+1)*(u**3-8*u**2+3*u-7), 97),
    (29, 1, u**6-4*u**5-12*u**4+2*u**3+8*u**2+8*u-7, 97),
    (31, 2, (u**3-6*u**2-5*u-1)*(u**3-2*u**2-u+3), 98),
    (41, 1, u**8-4*u**7-8*u**6+10*u**5+20*u**4+8*u**3-15*u**2-20*u-8, 99),
    (47, 1, (u**5-5*u**4+5*u**3-15*u**2+6*u-11)*(u**5-u**4+u**3+u**2-2*u+1), 101),
    (59, 1, (u**3-u**2-u+2)*(u**9-7*u**8+16*u**7-21*u**6+12*u**5-u**4-9*u**3+6*u**2-4*u-4), 102),
    (71, 1, (u**7-7*u**6+14*u**5-11*u**4+14*u**3-14*u**2-u-7)*(u**7-3*u**6+2*u**5+u**4-2*u**3+2*u**2-u+1), 104),
]
translation_results = []
for p, c, f, page in tsukazaki:
    diff = sp.expand(f.subs(u, t+c)-models[p])
    wrong = sp.expand(f.subs(u, t+c+1)-models[p])
    assert diff == 0
    assert wrong != 0
    translation_results.append({'p': p, 'u_equals': f't+{c}', 'printed_page': page,
                                'coefficient_identity': True,
                                'wrong_translation_plus_one_rejected': True})

def reduced_forms(d):
    """All positive definite reduced integral forms of discriminant -d.

    Content is deliberately unrestricted: Kim's class products include it.
    """
    out = []
    for a in range(1, isqrt(d//3)+2):
        for b in range(-a, a+1):
            if (b*b+d) % (4*a):
                continue
            c = (b*b+d)//(4*a)
            if a > c or ((abs(b)==a or a==c) and b < 0):
                continue
            out.append((a,b,c))
    return out

def act_form(Q, M):
    a,b,c = Q
    r,s,v,w = M
    return (a*r*r+b*r*v+c*v*v,
            2*a*r*s+b*(r*w+s*v)+2*c*v*w,
            a*s*s+b*s*w+c*w*w)

def full_aut_psl(Q):
    # A finite search certified here by exact agreement with the known maximum
    # unit counts of imaginary quadratic orders (1, 2 or 3 modulo +/-1).
    mats = []
    content = gcd(gcd(Q[0], abs(Q[1])), Q[2])
    delta = (Q[1]**2-4*Q[0]*Q[2])//content**2
    expected = 3 if delta == -3 else 2 if delta == -4 else 1
    for r in range(-6,7):
        for s in range(-6,7):
            for v in range(-6,7):
                for w in range(-6,7):
                    M = (r,s,v,w)
                    if r*w-s*v != 1 or act_form(Q,M) != Q:
                        continue
                    if next(x for x in M if x) < 0:
                        continue
                    mats.append(M)
    assert len(mats) == expected, (Q,mats,expected)
    return mats

def norm_line(x, y, p):
    x,y = x%p,y%p
    return (1,0) if y==0 else ((x*pow(y,-1,p))%p,1)

vertical = []
for p,d in [(2,12),(2,16),(2,28),(3,27)]:
    beta = min(b for b in range(2*p) if (b*b+d)%(4*p)==0)
    classes = []
    for Q in reduced_forms(d):
        content = gcd(gcd(Q[0],abs(Q[1])),Q[2])
        auto = full_aut_psl(Q)
        candidates = {}
        for v in [(1,0)]+[(r,1) for r in range(p)]:
            M = (1,0,0,1) if v==(1,0) else (v[0],-1,1,0)
            Q1 = act_form(Q,M)
            if Q1[0]%p==0 and (Q1[1]-beta)%(2*p)==0:
                candidates[v] = Q1
        remaining = set(candidates)
        while remaining:
            v=min(remaining)
            orbit={norm_line(M[0]*v[0]+M[1]*v[1],M[2]*v[0]+M[3]*v[1],p)
                   for M in auto}
            assert orbit <= set(candidates)
            remaining -= orbit
            stab = len(auto)//len(orbit)
            assert len(auto)%len(orbit)==0
            classes.append({'reduced_form':Q,'content':content,
                            'primitive_discriminant':-d//(content*content),
                            'representative_level_form':candidates[v],
                            'projective_line_orbit':sorted(orbit),
                            'PSL2_stabilizer_order':len(auto),
                            'Gamma0_stabilizer_order':stab,
                            'weight':str(sp.Rational(1,stab))})
    vertical.append({'p':p,'d':d,'beta':beta,'classes':classes,
                     'total_weight':str(sum(sp.Rational(c['weight']) for c in classes))})
assert [r['total_weight'] for r in vertical] == ['2','5/2','4','7/3']
assert any(c['PSL2_stabilizer_order']!=c['Gamma0_stabilizer_order']
           for r in vertical for c in r['classes'])

def class_number(d):
    return len([Q for Q in reduced_forms(d) if gcd(gcd(Q[0],abs(Q[1])),Q[2])==1])
ogg = []
for p,g in zip([2,3,5,7,11,13,17,19,23,29,31,41,47,59,71],
               [0,0,0,0,1,0,1,1,2,2,2,3,4,5,6]):
    terms={str(-4*p):class_number(4*p)}
    if p%4==3: terms[str(-p)]=class_number(p)
    if p==2: terms['-4']=class_number(4)
    # At p=3 the extra automorphism description in Ogg has overlapping
    # fixed-point classes; the usual two order classes already give two.
    assert sum(terms.values())==2*g+2
    ogg.append({'p':p,'g':g,'class_numbers':terms,'fixed_points':sum(terms.values())})

# Source-formula controls independent of the all-pairs calculation.
def valuation(x, p):
    x = sp.Rational(x)
    if not x:
        raise ValueError('valuation of zero')
    n,d=abs(int(x.p)),int(x.q)
    answer=0
    while n%p==0: n//=p; answer+=1
    while d%p==0: d//=p; answer-=1
    return answer

def hilbert(a,b,p):
    a,b=sp.Rational(a),sp.Rational(b)
    va,vb=valuation(a,p),valuation(b,p)
    ua,ub=a/sp.Rational(p)**va,b/sp.Rational(p)**vb
    modulus=8 if p==2 else p
    ar=(int(ua.p)*pow(int(ua.q),-1,modulus))%modulus
    br=(int(ub.p)*pow(int(ub.q),-1,modulus))%modulus
    if p==2:
        exponent=((ar-1)//2)*((br-1)//2)+va*((br*br-1)//8)+vb*((ar*ar-1)//8)
        return -1 if exponent%2 else 1
    exponent=va*vb*((p-1)//2)
    return (-1 if exponent%2 else 1)*int(sp.legendre_symbol(ar,p))**(vb%2)*int(sp.legendre_symbol(br,p))**(va%2)

def rho(D,n):
    n=sp.Rational(n)
    if n.q!=1 or n<=0: return 0
    return sum(int(sp.kronecker_symbol(-D,k)) for k in sp.divisors(int(n)))

assert [q for q in [2,3,7] if hilbert(-7,-3,q)==-1] == [3]
assert valuation(sp.Rational(3,7),3)==1 and rho(7,1)==1
extra_square_control={'p':7,'D':7,'d':19,'r':[7,-7],
                      'm':'3/7','Diff':[3],'o':0,'B':2,
                      'correct_exponent':2,'incorrect_extra_square_exponent':1,
                      'actual_absolute_difference':abs(-10-(-1))}
assert 3**extra_square_control['correct_exponent']==extra_square_control['actual_absolute_difference']
assert 3**extra_square_control['incorrect_extra_square_exponent']!=extra_square_control['actual_absolute_difference']
assert hilbert(-8,-1,2)==-1 and rho(8,4)==1
ramified_control={'p':2,'D':8,'m':'1/2','Diff':[2],
                  'v_q_m':valuation(sp.Rational(1,2),2),
                  'v_q_mD':valuation(4,2),'rho_mD':rho(8,4)}
assert ramified_control['v_q_m']==-1 and ramified_control['v_q_mD']==2

j=sp.Symbol('j')
u=sp.Symbol('u')
minpoly_u=(u+256)**3-j*u**2
vertical_norms=[]
for value,j1,j2 in [(-248,0,54000),(544,1728,287496),(-4073,-3375,16581375)]:
    norm=sp.factor(sp.resultant(minpoly_u,u*u+(24-value)*u+4096,u)/(-256**3))
    expected=-(j-j1)*(j-j2)
    assert sp.expand(norm-expected)==0
    vertical_norms.append({'t':value,'j_endpoints':[j1,j2],'norm_coefficients':[int(c) for c in sp.Poly(norm,j).all_coeffs()]})
repeated_poly=sp.Poly(sp.resultant(minpoly_u,u*u+1152*u+4096,u),j).monic().as_expr()
assert sp.expand(repeated_poly-(j*j-1264000*j-681472000))==0
assert class_number(20)==2
# For a^2+5b^2=2, |b|<=0 and a^2=2, which has no integer solution.
assert isqrt(2//5)==0 and isqrt(2)**2!=2

level_one_products={4:j-1728,16:(j-287496)**2*(j-1728),
                    28:(j+3375)**2*(j-16581375)**2}
assert sp.expand(level_one_products[4]*level_one_products[16]-((j-287496)*(j-1728))**2)==0
assert sp.expand(level_one_products[28]-((j+3375)*(j-16581375))**2)==0
assert abs(level_one_products[4].subs(j,0))==2**6*3**3
assert abs(level_one_products[16].subs(j,0))==2**12*3**9*11**6
assert abs(level_one_products[28].subs(j,0))==3**12*5**12*17**6
assert abs(level_one_products[28].subs(j,1728))==3**28*7**4*19**4

output={'intake_sha256_provenance':data['intake_sha256'],
        'literal_input_sha256':sha256(INPUT.read_bytes()).hexdigest(),
        'parsed_models':len(models),'tsukazaki_translations':translation_results,
        'vertical_stabilizer_orbits':vertical,'ogg_fixed_point_class_numbers':ogg,
        'extra_square_source_control':extra_square_control,
        'ramified_valuation_source_control':ramified_control,
        'three_vertical_norm_identities':vertical_norms,
        'level_one_double_weight_products':{str(k):str(v) for k,v in level_one_products.items()},
        'repeated_class_D_minus20':{'class_number':2,'norm_two_principal':False,
                                  't':-1128,'endpoint_polynomial':str(repeated_poly)}}
target=Path(__file__).with_name('referee_checks_output.json')
target.write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({'models_parsed':len(models),'translations_passed':len(translation_results),
                  'bad_translations_rejected':len(translation_results),
                  'vertical_total_weights':[x['total_weight'] for x in vertical],
                  'fixed_point_counts_verified':len(ogg),'output':str(target)},indent=2))
