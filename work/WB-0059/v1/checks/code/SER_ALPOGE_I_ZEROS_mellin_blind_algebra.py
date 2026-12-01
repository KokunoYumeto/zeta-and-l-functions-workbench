"""Independent exact algebra from statements-only packet M1–M4.

No producing proof or other checker proof was read. This supplements, and does
not replace, the handwritten complete arguments in the blind reproof record.
"""
import sympy as S
import json
from pathlib import Path
u,v,x,y,X=S.symbols('u v x y X',real=True)
b=x+S.I*y;t=x*x+y*y;D=9-12*x+4*t
lu=(1-4*x+4*t)/D;lv=t/D;lw=(4-4*x+t)/D
h=1-3*u+8*v;g=1-3*u+2*v
Delta=18*u+32*v-1-(9*u-16*v)**2
R=(9*u*u-16*u*v-10*u-16*v+1)/16;w=(1-u+2*v)/2;P=u*v*w
Z=S.conjugate(b)*(2-S.conjugate(b))*(1-2*b)*(3-2*b)/D**2
sub={u:lu,v:lv}
identities={
'h':S.factor(h.subs(sub)-6/D),
'g':S.factor(g.subs(sub)-6*(1-t)/D),
'w':S.factor(w.subs(sub)-lw),
'Z_real':S.factor(S.expand_complex(Z+S.conjugate(Z))-R.subs(sub)),
'J':S.factor(Z-R.subs(sub)/2-S.I*y*(lu-1)*(6/D)/8),
'inverse_y':S.factor(96*v*h-(1-9*u+32*v)**2-Delta),
}
assert all(val==0 for val in identities.values()),identities

def psi(s):
 Ts=[S.Integer(2),R]
 for k in range(1,s):Ts.append(S.expand(R*Ts[k]-P*Ts[k-1]))
 out=0
 for m in range(s+1):
  A=sum(S.binomial(s-m,p)**2*S.binomial(m,q)**2*u**p*v**(m-q)*w**q/S.Integer(p+q+1) for p in range(s-m+1) for q in range(m+1))
  B=0
  for ell in range(1,min(m,s-m)+1):
   B+=(-1)**ell*Ts[ell]*sum(S.binomial(s-m,p+ell)*S.binomial(s-m,p)*S.binomial(m,q+ell)*S.binomial(m,q)*u**p*v**(m-q-ell)*w**q/S.Integer(p+q+ell+1) for p in range(s-m-ell+1) for q in range(m-ell+1))
  out+=S.binomial(s,m)**2*(A+B)
 return S.Poly(S.expand(out),u,v)
polys={}
for s in range(8):
 q=psi(s)
 assert q.total_degree()==s
 assert q.coeff_monomial(v**s)==S.binomial(2*s+1,s)/(s+1)
 polys[str(s)]={'degree':q.total_degree(),'v_top':str(q.coeff_monomial(v**s))}
Q=-7*X**3+(549*u+669)*X**2-(6645*u**2+22746*u+8997)*X+13783*u**3+125949*u**2+138933*u+19087
assert S.factor(psi(3).as_expr().subs(v,(9*u+1-X)/16)-5*Q/16384)==0
Q0=S.Poly(Q.subs(u,0),X);disc=S.discriminant(Q0.as_expr(),X)
primes=[]
for p in list(S.primerange(2,100)):
 if p!=7 and S.Poly(Q0,X,modulus=p).is_irreducible:primes.append(p)
assert primes
assert not S.sqrt(disc).is_Rational
result={'origin':'statement-only independent derivation; no producer proof read','all_symbolic_identities_zero':True,'integer_descents_s0_through_s7':polys,'Q3_identity':True,'Q3_at_u0':str(Q0.as_expr()),'Q3_modular_irreducibility_primes':primes,'Q3_discriminant_at_u0':str(disc),'Q3_discriminant_factorization':str(S.factorint(abs(int(disc)))),'note':'Generic irreducibility and S3 proof is in the accompanying complete proof record.'}
p=Path(__file__).resolve().parents[1]/'records/SER_ALPOGE_I_ZEROS_MELLIN_BLIND_ALGEBRA.json';p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
