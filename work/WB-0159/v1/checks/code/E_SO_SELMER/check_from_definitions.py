"""Exact checks for the cubic-isogeny paper, 7 December 2026 UTC.

GPT-6 Astra (ChatGPT Pro mode; reasoning effort not exposed by runtime).
The local-three oracle starts with the diagonal cubic, not the table.
SymPy is used only for exact polynomial identities. Finite tests support,
and do not replace, the Galois-cohomological and counting proofs.
"""
from itertools import product
from fractions import Fraction
import sympy as s


def valuation(n, p=3):
    n = abs(n)
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def diagonal_three(coeff):
    """Decide Q_3 solubility for a nondegenerate diagonal cubic.

    Remove cube factors. Distinct valuation residues preclude cancellation.
    Otherwise arrange the repeated residue at zero. At least two coefficients
    are units. A primitive zero has a unit coordinate at a unit coefficient;
    set it to 1. A solution modulo 27 lifts since v_3(f')=1 and v_3(f)>=3.
    """
    vv = [valuation(c) for c in coeff]
    rr = [v % 3 for v in vv]
    if len(set(rr)) == 3:
        return False
    repeated = next(r for r in rr if rr.count(r) >= 2)
    aa = [(c // (3 ** v)) * 3 ** ((r - repeated) % 3)
          for c, v, r in zip(coeff, vv, rr)]
    cubes = sorted({x ** 3 % 27 for x in range(27)})
    for j in range(3):
        if aa[j] % 3 == 0:
            continue
        k, ell = [i for i in range(3) if i != j]
        if any((aa[j] + aa[k] * u + aa[ell] * v) % 27 == 0
               for u, v in product(cubes, repeat=2)):
            return True
    return False


def claimed_L3(a, b):
    if a == 0 and b == 0:
        return {(0, 0)}
    if a == 0:
        return {(0, w) for w in range(3)}
    if a == 1:
        return set(product(range(3), repeat=2))
    return {((j * 2) % 3, (j * b) % 3) for j in range(3)}


local_counts = []
for a, b in product(range(3), repeat=2):
    D = 3 ** a * 2 ** b
    observed = {(v, w) for v, w in product(range(3), repeat=2)
                if diagonal_three((-(3 ** v * 2 ** w) ** 2,
                                   1, -8 * D * (3 ** v * 2 ** w)))}
    assert observed == claimed_L3(a, b), (a, b, observed)
    local_counts.append(len(observed))
assert not diagonal_three((1, 3, 9))
assert (1 * 0 ** 3 + 3 * 0 ** 3 + 9 * 1 ** 3) % 9 == 0
print("local3: 81 cube-class pairs match; soluble counts =", local_counts)
print("false control: (1,3,9) has a primitive zero mod9 but no Q3 point: REJECTED")


def reduce_curve(expr, x, y, b):
    numerator = s.together(expr).as_numer_denom()[0]
    return s.rem(s.Poly(numerator, y), s.Poly(y*y-x**3-b, y)).as_expr().expand()


x, y, D, b = s.symbols("x y D b", nonzero=True)
phi_x = (x**3 + 64*D**2)/x**2
phi_y = y*(x**3 - 128*D**2)/x**3
psi_x = (x**3 - 1728*D**2)/(9*x**2)
psi_y = y*(x**3 + 3456*D**2)/(27*x**3)
assert reduce_curve(phi_y**2 - phi_x**3 + 432*D**2, x, y, 16*D**2) == 0
assert reduce_curve(psi_y**2 - psi_x**3 - 16*D**2, x, y, -432*D**2) == 0
double_slope = 3*x**2/(2*y)
double_x = double_slope**2-2*x
double_y = double_slope*(x-double_x)-y
triple_slope = (double_y-y)/(double_x-x)
triple_x = triple_slope**2-double_x-x
triple_y = triple_slope*(x-triple_x)-y
triple_formula = (x**9-96*b*x**6+48*b**2*x**3+64*b**3)/(9*x**2*(x**3+4*b)**2)
assert reduce_curve(triple_x-triple_formula, x, y, b) == 0
compose_x = psi_x.subs({x:phi_x,y:phi_y}, simultaneous=True)
assert s.cancel(compose_x-triple_formula.subs(b,16*D**2)) == 0
compose_y=psi_y.subs({x:phi_x,y:phi_y}, simultaneous=True)
assert reduce_curve(compose_y-triple_y, x, y, 16*D**2)==0
assert s.cancel(s.diff(phi_x,x)-phi_y/y)==0
assert s.cancel(s.diff(psi_x,x)-3*psi_y/y)==0
u=s.symbols("u")
assert all((j**3-96*j*j+48*j+64)%5 for j in range(5))
print("isogenies: both curve equations, composition, triplication and differential identities: PASS")
print("no9torsion cubic: no root in F5: PASS")

a, bb, DD = s.symbols("a b D", nonzero=True)
c=54000*DD
pp=[a,bb,c*a+bb,c*a-bb,2*c*a-bb,c*a/2-bb]
k=DD*s.prod(pp)
up=-c*a*pp[2]/60; vp=pp[3]*pp[5]/30
uq=-pp[3]*pp[4]/60; vq=bb*pp[2]/60
assert s.expand(up+vp+bb*pp[4]/30)==0
assert s.expand(uq+vq+c*a*pp[5]/15)==0
assert s.expand(up*vp*(up+vp)-k)==0
assert s.expand(uq*vq*(uq+vq)-k)==0
lam=-bb*pp[4]/(pp[3]*pp[5])
assert s.cancel(lam*(lam-1)-k/vp**3)==0
for uu,vv in [(up,vp),(uq,vq)]:
    xx=4*k/vv; yy=4*k*(2*uu+vv)/vv
    assert s.cancel(yy**2-xx**3-16*k**2)==0
X,Y,W,alpha,beta,Z=s.symbols("X Y W alpha beta Z")
gamma=-alpha-beta
norm_difference=(4*D*(alpha+2*beta))**2*alpha-(12*D*Z)**3-16*D**2*alpha**3
assert s.expand(norm_difference+64*D**2*(27*D*Z**3+alpha*beta*gamma))==0
translation=s.Matrix([[1,0,0],[0,-s.Rational(1,2),6*D],[0,-1/(8*D),-s.Rational(1,2)]])
assert translation**3 == s.eye(3)
tx,ty,tw=translation*s.Matrix([X,Y,W])
assert s.expand(ty**2*tw-tx**3-16*D**2*tw**3-(Y**2*W-X**3-16*D**2*W**3))==0
print("rank2: both products, both points and marked parameter identity: PASS")
print("norm torsor: change of cubic equation and order-three translation matrix: PASS")

# Cohen--Pazuki v3, proof of Theorem3.1 p8: the displayed final numerator
# is missing its outer square. This control satisfies their cubic exactly.
cu,cX,cY,cZ,ca,cb=4,-1,0,1,0,2
assert cu*cX**3+Fraction(cY**3,cu)+2*cb*cZ**3-2*ca*cX*cY*cZ==0
cx=Fraction(-cX*cY,cZ**2)
cy=Fraction(cu*cX**3-Fraction(cY**3,cu),2*cZ**3)
assert cy**2==cx**3+(ca*cx+cb)**2==4
missing_square=Fraction(cu*cX**3-Fraction(cY**3,cu),4*cZ**6)
corrected=Fraction((cu*cX**3-Fraction(cY**3,cu))**2,4*cZ**6)
assert missing_square==-1 and corrected==4 and missing_square!=cy**2
print("external source control: CP p8 unsquared numerator gives-1, corrected square gives4: REJECTED/REPAIRED")


def rank3(rows):
    rows=[list(map(lambda x:int(x)%3,row)) for row in rows]
    if not rows:
        return 0
    pivot=0
    for col in range(len(rows[0])):
        source=next((j for j in range(pivot,len(rows)) if rows[j][col]),None)
        if source is None:
            continue
        rows[pivot],rows[source]=rows[source],rows[pivot]
        inv=pow(rows[pivot][col],-1,3)
        rows[pivot]=[(x*inv)%3 for x in rows[pivot]]
        for j in range(len(rows)):
            if j != pivot:
                q=rows[j][col]
                rows[j]=[(x-q*y)%3 for x,y in zip(rows[j],rows[pivot])]
        pivot+=1
        if pivot==len(rows):
            break
    return pivot


# Derive moving Kummer exponents from exact factor products, then compare
# with the nullspace of the local-condition matrix.
M=[[2,1,0,0,1,2],[0,0,1,0,1,1],[1,1,1,1,1,1]]
R=[[1,1,1,1,1,1],[1,0,1,2,0,2],[0,2,2,1,1,0]]
assert rank3(M)==rank3(R)==3
assert all(sum(a*b for a,b in zip(row,rr))%3==0 for row in M for rr in R)
assert s.det(s.Matrix(M)[:,[1,2,3]])%3==1
assert s.det(s.Matrix(R)[:,[0,1,4]])%3==1
bad_R=[row[:] for row in R]; bad_R[1][0]=(bad_R[1][0]+1)%3
assert any(sum(a*b for a,b in zip(row,rr))%3 for row in M for rr in bad_R)
print("rank2: local matrix rank3, rational Kummer rank3, kernel equality: PASS")
print("false control: corrupted marked Kummer exponent violates a local row: REJECTED")


def mul(g,h):
    v,z,e=g; w,zz,f=h
    ww=tuple(((-1 if e else 1)*x)%3 for x in w)
    return (tuple((x+y)%3 for x,y in zip(v,ww)),(z+zz+v[0]*ww[1])%3,(e+f)%2)


def inverse(g):
    v,z,e=g
    # Inverse of N_2 first, then apply the C_2 action.
    vv=tuple((-x)%3 for x in v)
    zz=(-z+v[0]*v[1])%3
    if e:
        vv=tuple((-x)%3 for x in vv)
    return (vv,zz,e)


all_n=[((v,w),z,0) for v,w,z in product(range(3),repeat=3)]
identity=((0,0),0,0)
for g,h,j in product(all_n,repeat=3):
    assert mul(mul(g,h),j)==mul(g,mul(h,j))
for v,w,z in product(range(3),repeat=3):
    g=((v,w),z,1)
    sq=mul(g,g)
    canonical=((2*sq[1])%3)
    h=((v,w),0,0)
    conj=mul(mul(h,g),inverse(h))
    assert conj==((0,0),canonical,1)
    assert sq==((0,0),(2*z-v*w)%3,0)
assert ((2*mul(((1,1),0,1),((1,1),0,1))[1])%3)==1
print("governing group: N2 associativity and all27 inert conjugation normalizations: PASS")
print("false control: raw inert centre0 becomes normalized centre1 for radical(1,1): REJECTED")
print("ALL EXACT DEFINITION CHECKS PASSED")
