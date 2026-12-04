#!/usr/bin/env python3
"""Nonauthor exact check of the A047 limiting kernels, from their rational numerators.

GPT-6 Astra (OpenAI), ChatGPT Pro mode, 1 December 2026; no separate effort metadata exposed.
CC0 1.0. This verifies finite identities, not the analytic mean-value inputs.
No archive files or external data are read. Requires SymPy.
"""
import json
import itertools
from pathlib import Path
import sympy as s

A, B, C = s.symbols("A B C")
l1, l2, l3, l4, r1, r2, r3, r4 = s.symbols("l1 l2 l3 l4 r1 r2 r3 r4")

def el(x):
    return 1 + l1*x + l2*x**2 + l3*x**3 + l4*x**4

def er(x):
    return 1 + r1*x + r2*x**2 + r3*x**3 + r4*x**4

def exponential(x, degree):
    return sum(x**n/s.factorial(n) for n in range(degree+1))

def truncate(expr, degree):
    p = s.Poly(s.expand(expr), A, B, C)
    return s.Add(*(coef*A**a*B**b*C**c
                   for (a,b,c), coef in p.terms() if a+b+c <= degree))

jn = truncate(el(B)*er(A)-exponential(-A-B,3)*el(-A)*er(-B),3)
jq, jr = s.div(jn,A+B,A,B,C)
assert s.expand(jr) == 0
j_actual = s.Poly(jq,A,B,C).coeff_monomial(A*B)
j_printed = (l1*r1+l1*r2+l1/s.Integer(2)+l2*r1-l3
             +r1/s.Integer(2)-r3+s.Rational(1,3))
assert s.expand(j_actual-j_printed) == 0

inum = truncate(
    B*(A-C)*el(B)*er(A)*er(C)
    -A*(B+C)*exponential(-A-B,4)*el(-A)*er(-B)*er(C)
    +C*(A+B)*exponential(-B-C,4)*el(-C)*er(A)*er(-B),6)
iq, ir = s.div(inum,(A+B)*(B+C)*(A-C),A,B,C)
assert s.expand(ir) == 0
i_actual = s.Poly(iq,A,B,C).coeff_monomial(A*B*C)
i_printed = (
    l1*r1**2+l1*r1*r2+l1*r3-l1/s.Integer(3)
    +l2*r1**2-l2*r1-l2*r2-l2/s.Integer(2)
    -2*l3*r1+l4+r1**2/s.Integer(2)+r1*r2-r1*r3
    +r1/s.Integer(6)+r2**2+r2/s.Integer(2)-r4-s.Rational(1,8))
assert s.expand(i_actual-i_printed) == 0

x1,x2,y1,y2 = s.symbols("x1 x2 y1 y2")
def half_product(k,x,y):
    return sum(s.binomial(s.Rational(1,2),h)
               *s.binomial(s.Rational(1,2),k-h)*x**h*y**(k-h)
               for h in range(k+1))
sub = {v:half_product(k,x1,x2) for k,v in enumerate((l1,l2,l3,l4),1)}
sub.update({v:half_product(k,y1,y2) for k,v in enumerate((r1,r2,r3,r4),1)})
kernel = s.Poly(s.expand((j_actual+2*i_actual).subs(sub)),x1,x2,y1,y2)
assert len(kernel.terms()) == 62
assert kernel.total_degree() == 4

# Reconstruct the real four-vertex kernel directly from this Taylor result.
z1,z2,z3,z4,S,D,E,X,Y = s.symbols("z1 z2 z3 z4 S D E X Y")
def vertex(k,z):
    gamma_ratio=s.factorial(2*k+2)/(4**(k+1)*s.factorial(k+1))
    return 2*z**k/gamma_ratio*(1-z/s.Rational(2*k+3,2))
Qz=s.Add(*(coef*s.Rational(1,4)**(sum(powers)-1)
           *s.prod(vertex(k,z) for k,z in zip(powers,(z1,z2,z3,z4)))
           for powers,coef in kernel.terms()))
Qxy=s.Poly(s.expand(Qz.subs({
    z1:(S+X)/2,z2:(S-X)/2,z3:(S+Y)/2,z4:(S-Y)/2})),X,Y)
assert all(a%2==0 and b%2==0 for (a,b),coef in Qxy.terms())
Q=s.expand(sum(coef*D**(a//2)*E**(b//2)
               for (a,b),coef in Qxy.terms()))
Q0=s.Poly(Q.subs(E,0),D)
q0=Q0.coeff_monomial(1)
qd=Q0.coeff_monomial(D)
q0_printed=s.Rational(8,245581875)*(
    776*S**8+75340*S**7+287460*S**6-5504100*S**5
    -11151525*S**4+151420500*S**3+43659000*S**2
    -1746360000*S+2619540000)
qd_printed=-s.Rational(8,245581875)*(
    5207*S**6-140*S**5+948840*S**4+1451100*S**3
    -49075950*S**2+30492000*S+261954000)
assert s.expand(q0-q0_printed) == 0
assert s.expand(qd-qd_printed) == 0
U=q0+qd*D-(2-s.Rational(3,4)*S)*E
Apoly=-Q0.coeff_monomial(D**2)-Q0.coeff_monomial(D**3)*D
Bpoly=s.cancel(-(2-s.Rational(3,4)*S)-(Q-Q.subs(E,0))/E)
assert s.expand(U-Q-D**2*Apoly-E*Bpoly) == 0

def bernstein(expr,variables):
    p=s.Poly(s.expand(expr),*variables)
    degrees=p.degree_list()
    answer=[]
    for k in itertools.product(*(range(n+1) for n in degrees)):
        value=s.S.Zero
        for j,coef in p.terms():
            if all(jj<=kk for jj,kk in zip(j,k)):
                value+=coef*s.prod(s.binomial(kk,jj)/s.binomial(nn,jj)
                                  for jj,kk,nn in zip(j,k,degrees))
        answer.append(s.factor(value))
    return answer

uu,vv,ww=s.symbols("uu vv ww")
minimums={}
for side,sexpr in (("low",uu),("high",2-uu)):
    mapping={S:sexpr,D:uu**2*vv,E:uu**2*ww}
    for name,p in (("A",Apoly),("B",Bpoly)):
        variables=(uu,vv) if name=="A" else (uu,vv,ww)
        values=bernstein(p.subs(mapping),variables)
        assert min(values)>0
        minimums[f"{name}_{side}"]=str(min(values))
    edge=q0+qd*uu**2-(2-s.Rational(3,4)*S)*(2-S)**2
    values=bernstein(edge.subs(S,sexpr),(uu,))
    assert min(values)>0
    minimums[f"U_{side}"]=str(min(values))
assert minimums == {
    "A_low":"5060984/81860625",
    "B_low":"4133699/13097700",
    "U_low":"167144539/6682500",
    "A_high":"64264/3898125",
    "B_high":"38706253/491163750",
    "U_high":"1492032128/245581875"}
assert max(bernstein(qd.subs(S,2*uu),(uu,))) < 0

# Exact beta integration after the justified enlargement of the domain.
R1,R2=s.symbols("R1 R2")
Sex=2-R1-R2
integrand=s.Poly(s.expand(
    Sex/2*(q0.subs(S,Sex)+qd.subs(S,Sex)*(R1-R2)**2
    -(2-s.Rational(3,4)*Sex)*s.Rational(2,3)*(R1**2+R2**2))),R1,R2)
beta_expectation=sum(coef*s.rf(s.Rational(1,2),j)/s.rf(2,j)
                     *s.rf(s.Rational(1,2),k)/s.rf(2,k)
                     for (j,k),coef in integrand.terms())
upper_numerator=s.factor(beta_expectation/4)
assert upper_numerator == s.Rational(1505515846753,536481792000)

z=s.symbols("z")
P=2*z-z**2
Ip=s.integrate(P,(z,0,1))
Jp=s.integrate((1-z)*P,(z,0,1))
nu=s.Rational(1,4)
a0=s.Rational(1,2)+nu*Ip+nu**2*(Ip**2-Jp)/4
assert a0 == s.Rational(1543,2304)
b_bound=s.Rational(1505515846753,536481792000)/s.Rational(314159,100000)
gap=2*a0**2-b_bound
assert gap == s.Rational(5046955580047,1348324666343424)
astar=a0-s.Rational(1,2000)
bstar=b_bound+s.Rational(1,2000)
eta=s.Rational(1,50)
peta=1/(2*(1-eta**2))
assert 0 < astar < 1 and 0 < bstar < 1
assert astar**2-bstar*peta > s.Rational(1,2000)
lower=eta**2*s.Rational(1,4000)**2/(4*3**4)
assert lower == s.Rational(1,12960000000000)
assert lower > s.Rational(1,10**14)

# Deliberate false alternatives must be rejected.
assert s.expand(j_actual-(j_printed+s.Rational(1,6))) != 0
assert s.expand(i_actual-(-i_printed)) != 0
assert s.expand((j_actual+i_actual)-(j_actual+2*i_actual)) != 0
assert (U-Q-1).subs({S:0,D:0,E:0}) < 0
result = {
    "date":"2026-12-01",
    "model":"GPT-6 Astra (OpenAI), ChatGPT Pro mode",
    "effort":"ChatGPT Pro mode",
    "status":"PASS",
    "scope":"Exact Taylor divisions from rational J/I numerators; full vertex polynomial; tensor Bernstein bounds; beta integration; rational gap and count constants.",
    "analytic_inputs_reproved":False,
    "bernstein_certificate_repeated_here":True,
    "kernel_monomials":len(kernel.terms()),
    "kernel_degree":kernel.total_degree(),
    "bernstein_minimums":minimums,
    "upper_integral_numerator":str(upper_numerator),
    "a0":str(a0),
    "rational_gap":str(gap),
    "count_lower_fraction":str(lower),
    "false_controls_rejected":4
}
target=Path("SER_ALPOGE_I_ZEROS_papers_hurwitz_kernel_identity_check.json")
target.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
