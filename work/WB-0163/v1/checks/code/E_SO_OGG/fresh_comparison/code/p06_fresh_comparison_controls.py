from pathlib import Path
from fractions import Fraction as Q
from math import isqrt,gcd
import json,sys
import sympy as sp
import p06_fresh_arithmetic as ar
BASE=Path(__file__).resolve().parents[1]
L=json.loads((BASE/'records/p06_fresh_literal_comparison_inputs.json').read_text())
def norm(a):return {str(q):str(e) for q,e in sorted(a.items()) if e}
def sqrtq(x):
 x=Q(x); assert x>=0
 a=isqrt(x.numerator);b=isqrt(x.denominator)
 assert a*a==x.numerator and b*b==x.denominator
 return Q(a,b)
def eadd(P,R,A,q=None):
 if P is None:return R
 if R is None:return P
 x,y=P;u,v=R
 if q:
  x%=q;y%=q;u%=q;v%=q
  if x==u and (y+v)%q==0:return None
  m=((3*x*x+A)*pow(2*y,-1,q) if x==u else (v-y)*pow(u-x,-1,q))%q
  xx=(m*m-x-u)%q;return xx,(m*(x-xx)-y)%q
 if x==u and y==-v:return None
 m=(3*x*x+A)/(2*y) if x==u else (v-y)/(u-x)
 xx=m*m-x-u;return xx,m*(x-xx)-y
def modq(x,q):
 x=Q(x);return x.numerator*pow(x.denominator,-1,q)%q
out={}
assert ar.cm==L['cm_rows'];out['cm_table_equal']=len(ar.cm)
orientations=[];pairs=[]
for i,A in enumerate(ar.cm):
 for B in ar.cm[i+1:]:
  if A['p']!=B['p']:continue
  choices=[]
  for C,E in [(A,B),(B,A)]:
   if len(C['ds'])!=1:continue
   D,pp,divisor=ar.transformed_eval(C,E)
   ex,zc,zt=ar.eval_exponents(A['p'],D,pp)
   correction={}
   for v in zt:correction=ar.add(correction,ar.fac(v['conductor']),Q(v['c'])*v['z'])
   correction=ar.scale(correction,1/divisor)
   actual=ar.fac(abs(A['t']-B['t']))
   assert zc==0 and ar.scale(ex,1/divisor)==actual
   row={'p':A['p'],'eval_t':C['t'],'other_t':E['t'],'eval_D':D,'eval_conductor':ar.fund(C['ds'][0])[1],'difference':abs(A['t']-B['t']),'prime_exponents':norm(actual),'correction':norm(correction),'zero_terms':zt}
   orientations.append(row);choices.append(row)
  if choices:pairs.append(min(choices,key=lambda r:(r['eval_conductor'],r['eval_t'])))
assert len(orientations)==952 and len(pairs)==502
assert sum(bool(r['correction']) for r in pairs)==34
out['all_952_orientations']=orientations;out['canonical_502_pairs']=pairs
out['counts']={'orientations':952,'canonical_pairs':502,'nonzero_correction':34}
out['level_one_coefficients']=[]
for D,d,expected in L['level_one_S']:
 value=ar.S(1,D,d);assert norm(value)==norm({int(q):v for q,v in expected.items()})
 out['level_one_coefficients'].append({'D':D,'d':d,'S':norm(value)})
t,z=sp.symbols('t z');F=t**4+2*t**3-39*t**2-176*t-212
V=3*sp.diff(F,t)**2-4*F*sp.diff(F,t,2);U=V/(48*F)
assert sp.cancel(F*sp.diff(U,t)**2/4-(4*U**3-sp.Rational(33,12)*U-sp.Rational(24030,432)))==0
out['covariant_curve_identity']=True
R=t**4*F.subs(t,1/t);R=sp.expand(R)
out['mod32_obstructions']=[]
for d in [2,10]:
 squares={d*y*y%32 for y in range(32)}
 affine={int(F.subs(t,x))%32 for x in range(32)}
 recip={int(R.subs(t,x))%32 for x in range(0,32,2)}
 assert not squares&affine and not squares&recip
 out['mod32_obstructions'].append({'d':d,'d_squares':sorted(squares),'affine_values':sorted(affine),'reciprocal_even_values':sorted(recip)})
exprs=[(F,(t-4)**2*(t+5)**2,t),(sp.expand(F.subs(t,-5+17*z)/17),4,z),(sp.expand(F.subs(t,4+17*z)/17**2),13*(z+1)**2,z),(sp.expand(F.subs(t,-13+17**2*z)/17**3),4,z)]
for a,b,x in exprs:
 assert all(c.q==1 and int(c)%17==0 for c in sp.Poly(a-b,x).all_coeffs())
out['mod17_expansions']=True
out['five_covariant_certificates']=[]
for D,xs,dq,fq,interval in L['five_covariant_rows']:
 x=Q(xs);A=-891*D**2;B=-648810*D**3
 y=sqrtq(x**3+A*x+B);P=(x,y);T=(Q(90*D),Q(0));PT=eadd(P,T,A)
 cert={'D':D,'P':[str(v) for v in P],'P_plus_T':[str(v) for v in PT],'finite_checks':[]}
 for target,q,r in zip([P,PT],dq,fq):
  assert (4*A**3+27*B**2)%q
  points=[None]+[(a,b) for a in range(q) for b in range(q) if (b*b-a*a*a-A*a-B)%q==0]
  doubles={eadd(QQ,QQ,A,q) for QQ in points}
  targetmod=tuple(modq(a,q) for a in target)
  assert targetmod in points and targetmod not in doubles
  poly=sp.Poly(4*sp.Rational(target[0].numerator,target[0].denominator)*F-3*D*V,t)
  _,poly=poly.clear_denoms();_,poly=poly.primitive()
  residues=[int(poly.eval(a))%r for a in range(r)]
  assert all(residues) and int(poly.LC())%r
  cert['finite_checks'].append({'doubling_prime':q,'target_mod_q':targetmod,'group_order':len(points),'doubling_image':sorted((str(a) for a in doubles)),'fiber_prime':r,'primitive_fiber_coefficients':[int(a) for a in poly.all_coeffs()],'fiber_residues':residues,'fiber_leading_residue':int(poly.LC())%r})
 lo,hi=map(Q,L['independent_derivative_intervals'][str(D)])
 assert Q(interval[0])<1000*lo<1000*hi<Q(interval[1])
 cert['manuscript_derivative_interval_contains_independent_interval']=True
 out['five_covariant_certificates'].append(cert)
result=BASE/'records/p06_fresh_comparison_controls.json'
result.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({'cm_table_rows':out['cm_table_equal'],**out['counts'],'level_one_rows':len(out['level_one_coefficients']),'covariant_identity':True,'local_congruences':True,'five_covariant_rows':5,'all_assertions_passed':True},indent=2))
