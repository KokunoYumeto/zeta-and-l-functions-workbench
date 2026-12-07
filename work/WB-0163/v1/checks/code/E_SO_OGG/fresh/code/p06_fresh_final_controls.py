from pathlib import Path
from fractions import Fraction as Q
import json,sys,datetime
import sympy as s
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar
B=ar.BASE
x,t,y,d=s.symbols('x t y d')
F=t**4+2*t**3-39*t**2-176*t-212
X=2*y+2*t*t+2*t-23
Y=(X-17)*(2*t+1)-136
identity=s.rem(s.expand(Y*Y-X**3-30*X*X-289*X),y*y-F,y)
assert identity==0
A=json.load(open(B/'records/p06_fresh_arithmetic.json'))
integ=[]
for row in A['pair_checks']:
 if 'principal' not in row:continue
 for dd,cc in row['principal'].items():
  dd=int(dd);cc=Q(cc);beta=ar.root(row['p'],dd)
  coeff=cc*(2 if (2*beta)%(2*row['p'])==0 else 1)
  assert coeff.denominator==1
 integ.append({'p':row['p'],'a':row['a'],'b':row['b'],'integral_principal_part':True})
R=json.load(open(B/'records/p06_fresh_analytic.json'))
rootchecks=[]
for r in R['results']:
 D=r['D'];w=-s.sign(D) if D%17==0 else s.kronecker_symbol(D,-17)
 assert int(w)==r['root_number']
 rootchecks.append({'D':D,'root_number':int(w),'formula':'-sign(D)' if D%17==0 else 'Kronecker(D,-17)'})
data=[(-409,Q(26176,9),Q(6691240,27),Q(-452863,47089),Q(-32640,47089),19,3),(-353,Q(29482913,5776),Q(88769582465,438976),Q(-1689988207,114254721),Q(-50956480,114254721),59,1),(-281,Q(42993),Q(8054022),Q(137,25),Q(-24,25),3,1),(901,Q(202725),Q(97416120),Q(9571,338),Q(-255,338),3,1),(323,Q(581667054241,81812025),Q(763153433540220086,739989766125),Q(101007094095573620153,52500624264241609),Q(-5619965647361115960,52500624264241609),7,1)]
cert=[]
for dd,gx,gy,aa,bb,p,z in data:
 assert gy*gy==gx**3+30*dd*gx*gx+289*dd*dd*gx
 assert (z*z-dd)%p==0
 # x(Q+T)=(y(Q)-136)^2/(x(Q)-17)^2-30-x(Q)-17.
 qx=gx/dd; qyc=gy/(dd*dd)
 a=(dd*qyc*qyc+136**2)/(qx-17)**2-47-qx
 b=-272*qyc/(qx-17)**2
 assert (a,b)==(aa,bb)
 av=ar.resunit(aa+bb*z,p)
 f=s.Poly((x*x-289)**2-4*av*x*(x*x+30*x+289),x,modulus=p)
 # Rabin irreducibility: gcd(f,x^(p^2)-x)=1 and x^(p^4)=x modf.
 xx=s.Poly(x,x,modulus=p);h=xx
 residues=[]
 for i in range(1,5):
  h=s.rem(h**p,f);residues.append([int(c)%p for c in h.all_coeffs()])
  if i==2:g=s.gcd(f,h-xx); assert g.degree()==0
 assert s.rem(h-xx,f).is_zero
 cert.append({'squarefree_twist':dd,'G':[str(gx),str(gy)],'A_x':[str(aa),str(bb)],'split_prime':p,'sqrt_d_mod_prime':z,'quartic_coefficients_mod_p':[int(c)%p for c in f.all_coeffs()],'frobenius_residues':residues,'gcd_at_p2':str(g.as_expr()),'irreducible':True,'G_x_squareclass':ar.squareclass(gx)})
# Last rank-one point requires a separate mod2-basis certificate.
dd=323;gx=data[-1][1];b=Q(289*dd*dd);tx=b/gx
halves=[]
for v in [gx,tx]:
 f=s.Poly((x*x-int(b))**2-4*ar.resunit(v,41)*x*(x*x+30*dd*x+int(b)),x,modulus=41)
 vals=[int(f.eval(j))%41 for j in range(41)]
 assert all(vals)
 halves.append({'target_x':str(v),'prime':41,'quartic_coefficients':[int(c)%41 for c in f.all_coeffs()],'values_at_all_residues':vals})
# Rational 2-isogeny descent and torsion reduction controls.
counts={}
for p in [3,5]:
 counts[str(p)]=1+sum(1+int(s.legendre_symbol((xx**3+30*xx*xx+289*xx)%p,p)) for xx in range(p))
assert counts=={'3':4,'5':8}
out={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'quartic_map_identity':True,'integral_vector_principal_parts':integ,'root_number_checks':rootchecks,'rank_one_halving_certificates':cert,'last_mod2_basis_certificates':halves,'torsion_reduction_counts':counts}
(B/'records/p06_fresh_final_controls.json').write_text(json.dumps(out,indent=2))
print('All final controls passed',len(integ),'principal parts;',len(rootchecks),'root numbers;',len(cert),'rank-one halving certificates')
