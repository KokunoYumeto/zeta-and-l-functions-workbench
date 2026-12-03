#!/usr/bin/env python3
"""Exact elimination oracles by small integer determinants and rational interpolation.
P_D(T)=Res_X(X^D-a,(T-X)^D-b)=R_D(T^D).
Independently written by /root/p01_math, 2026-12-02.
"""
from pathlib import Path
from fractions import Fraction
from math import comb
import hashlib,json,time
from flint import fmpz_mat
OUT=Path(__file__).resolve().parent

def peval(c,z):
 r=0
 for x in reversed(c):r=r*z+x
 return r

def determinant_value(D,a,b,T):
 # Coefficients of (T-X)^D-b, reduced modulo X^D-a.
 g=[comb(D,i)*T**(D-i)*(-1)**i for i in range(D)]
 g[0]+=(-1)**D*a-b
 M=[[0]*D for _ in range(D)]
 for col in range(D):
  for i,c in enumerate(g):
   power=i+col;M[power%D][col]+=c*(a if power>=D else 1)
 return int(fmpz_mat(M).det())

def interpolate(points):
 ans=[Fraction(0)];basis=[Fraction(1)]
 for x,y in points:
  correction=(Fraction(y)-peval(ans,x))/peval(basis,x)
  if len(ans)<len(basis):ans += [Fraction(0)]*(len(basis)-len(ans))
  for i,c in enumerate(basis):ans[i]+=correction*c
  nxt=[Fraction(0)]*(len(basis)+1)
  for i,c in enumerate(basis):nxt[i]-=x*c;nxt[i+1]+=c
  basis=nxt
 assert all(c.denominator==1 for c in ans)
 return [int(c) for c in ans]

def exact_quotient_verify(D,a,b,coeff):
 # Accumulate P(X+Y) while powering X+Y one step at a time.
 power={(0,0):1};result={}
 for n,c in enumerate(coeff):
  if c:
   for e,v in power.items():result[e]=result.get(e,0)+c*v
  if n+1<len(coeff):
   nxt={}
   for (i,j),v in power.items():
    ex=((i+1)%D,j);nxt[ex]=nxt.get(ex,0)+v*(a if i+1==D else 1)
    ey=(i,(j+1)%D);nxt[ey]=nxt.get(ey,0)+v*(b if j+1==D else 1)
   power={e:v for e,v in nxt.items() if v}
 return {str(e):v for e,v in result.items() if v}

def generate(D,a,b):
 points=[(t**D,determinant_value(D,a,b,t)) for t in range(D+1)]
 r=interpolate(points);assert len(r)==D+1 and r[-1]==1
 assert r[0]==((-1)**D*a-b)**D
 coeff=[0]*(D*D+1)
 for i,c in enumerate(r):coeff[D*i]=c
 # An extra exact determinant at an unused point is a diagnostic independent of interpolation constraints.
 extra_t=D+2;assert peval(r,extra_t**D)==determinant_value(D,a,b,extra_t)
 remainder=exact_quotient_verify(D,a,b,coeff);assert not remainder
 return {'id':f'D{D}_a{a}_b{b}','D':D,'a':a,'b':b,'degree':D*D,'coefficients_low_to_high':coeff,'compressed_R_coefficients_low_to_high':r,'interpolation_points':[[str(x),str(y)] for x,y in points],'extra_determinant_check_T':extra_t,'exact_quotient_remainder':remainder,'outcome':'PASS'}

def main():
 start=time.time();items=[]
 for D in list(range(1,13))+[24]:
  items.append(generate(D,2,3));print(items[-1]['id'],'PASS',flush=True)
 items.append(generate(24,3,5));print(items[-1]['id'],'PASS',flush=True)
 out={'date':'2026-12-02','reviewer':'GPT-6 Astra Pro (OpenAI), /root/p01_math; separate mode/effort not exposed','method':'exact multiplication determinant + rational interpolation in T^D; full quotient identity verification','resultant_definition':'Res_X(X^D-a,(T-X)^D-b)','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'elapsed_seconds':time.time()-start,'polynomials':items}
 (OUT/'polynomial_oracles.json').write_text(json.dumps(out,indent=2)+'\n')
 print('all',len(items),'PASS','seconds',out['elapsed_seconds'],flush=True)
if __name__=='__main__':main()
