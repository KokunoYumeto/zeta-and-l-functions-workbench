#!/usr/bin/env python3
"""Explicit replacement flat-RIT experiments. Written independently by /root/p01_math.
Not a replay of unavailable historical programs; not the theoretical X sampler.
Dependencies: python-flint. All accepted test primes use its proven is_prime().
"""
from pathlib import Path
import hashlib,itertools,json,math,random,time,sys
import flint
from flint import fmpz,fmpz_mat
OUT=Path(__file__).resolve().parent
RNG=random.Random(202612020508)

def powerbase(n):
 for h in range(n.bit_length(),1,-1):
  lo,hi=1,1<<((n.bit_length()+h-1)//h)
  while lo<=hi:
   mid=(lo+hi)//2;v=mid**h
   if v==n:return mid,h
   if v<n:lo=mid+1
   else:hi=mid-1
 return n,1

def normalize(roots):
 D=math.lcm(*(d for a,d in roots)) if roots else 1
 bs=set(a for a,d in roots if a>1 and d>1)
 while True:
  old=sorted(bs);change=False
  for i,x in enumerate(old):
   for y in old[i+1:]:
    g=math.gcd(x,y)
    if g>1:
     bs.remove(x);bs.remove(y)
     bs.update(z for z in [g,x//g,y//g] if z>1)
     change=True;break
   if change:break
  if not change:break
 basis=sorted(bs);bh=[powerbase(x) for x in basis]
 powers=[]
 for a,d in roots:
  if a<=1 or d==1:powers.append(('integer',a));continue
  rem=a;ex=[]
  for x,(b,h) in zip(basis,bh):
   e=0
   while rem%x==0:rem//=x;e+=1
   ex.append(h*e*(D//d))
  assert rem==1;powers.append(('powers',ex))
 return D,[b for b,h in bh],powers

class Field:
 def __init__(self,p):self.p=p;self.q=p*p;self.one=(1,0);self.zero=(0,0)
 def int(self,n):return (n%self.p,0)
 def add(self,x,y):return((x[0]+y[0])%self.p,(x[1]+y[1])%self.p)
 def neg(self,x):return((-x[0])%self.p,(-x[1])%self.p)
 def mul(self,x,y):
  p=self.p;return((x[0]*y[0]-x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
 def pow(self,x,n):
  z=self.one
  while n:
   if n&1:z=self.mul(z,x)
   x=self.mul(x,x);n>>=1
  return z
 def sqrt(self,x,rng):
  if x==self.zero:return x
  assert self.pow(x,(self.q-1)//2)==self.one
  qodd=self.q-1;s=0
  while qodd%2==0:qodd//=2;s+=1
  while True:
   z=(rng.randrange(self.p),rng.randrange(self.p))
   if z!=self.zero and self.pow(z,(self.q-1)//2)==self.neg(self.one):break
  c=self.pow(z,qodd);t=self.pow(x,qodd);v=self.pow(x,(qodd+1)//2);m=s
  while t!=self.one:
   tt=t;i=0
   while tt!=self.one:tt=self.mul(tt,tt);i+=1
   assert 0<i<m
   b=self.pow(c,1<<(m-i-1));v=self.mul(v,b);c=self.mul(b,b);t=self.mul(t,c);m=i
  assert self.mul(v,v)==x
  return self.neg(v) if rng.getrandbits(1) else v

def evaluate(fixture,p,seed):
 rng=random.Random(seed);D,bs,exps=normalize(fixture['roots']);e=0;m=D
 while m%2==0:m//=2;e+=1
 assert p%(1<<max(3,e+1))==(1<<max(3,e+1))-1
 assert math.gcd(m,p*(p-1))==1 and all(b%p for b in bs)
 F=Field(p);ys=[];v=pow(m,-1,p-1)
 for b in bs:
  y=F.int(pow(b,v,p))
  for _ in range(e):y=F.sqrt(y,rng)
  assert F.pow(y,D)==F.int(b);ys.append(y)
 values=[]
 for typ,data in exps:
  if typ=='integer':values.append(F.int(data))
  else:
   x=F.one
   for y,a in zip(ys,data):x=F.mul(x,F.pow(y,a))
   values.append(x)
 for gate in fixture['gates']:
  if gate[0]=='c':values.append(F.int(gate[1]))
  elif gate[0]=='+':values.append(F.add(values[gate[1]],values[gate[2]]))
  else:values.append(F.mul(values[gate[1]],values[gate[2]]))
 return values[fixture['output']],{'D':str(D),'bases':bs,'exponents':exps,'chosen_base_roots':ys}

class Circuit:
 def __init__(self,roots):self.roots=roots;self.g=[]
 def gate(self,*x):i=len(self.roots)+len(self.g);self.g.append(list(x));return i
 def c(self,x):return self.gate('c',x)
 def add(self,x,y):return self.gate('+',x,y)
 def mul(self,x,y):return self.gate('*',x,y)
 def neg(self,x):return self.mul(self.c(-1),x)
 def sub(self,x,y):return self.add(x,self.neg(y))
 def pw(self,x,n):
  y=self.c(1)
  while n:
   if n&1:y=self.mul(y,x)
   n>>=1
   if n:x=self.mul(x,x)
  return y
 def poly(self,x,coeff):
  y=self.c(coeff[-1])
  for a in coeff[-2::-1]:y=self.add(self.mul(y,x),self.c(a))
  return y
 def fixture(self,id,out,zero,oracle,category):return {'id':id,'category':category,'roots':self.roots,'gates':self.g,'output':out,'expected_zero':zero,'oracle':oracle}

class Quotient:
 def __init__(self,D,b):
  self.D=D;self.b=b;self.mons=list(itertools.product(range(D),repeat=len(b)));self.idx={a:i for i,a in enumerate(self.mons)};self.z=(0,)*len(b)
 def add(self,x,y):
  v=x.copy()
  for a,c in y.items():v[a]=v.get(a,0)+c
  return {a:c for a,c in v.items() if c}
 def scale(self,x,c):return {a:c*v for a,v in x.items() if c*v}
 def mul(self,x,y):
  z={}
  for a,c in x.items():
   for b,d in y.items():
    exp=[];v=c*d
    for u,w,base in zip(a,b,self.b):q,t=divmod(u+w,self.D);v*=base**q;exp.append(t)
    ex=tuple(exp);z[ex]=z.get(ex,0)+v
  return {a:c for a,c in z.items() if c}
 def matrix(self,x):
  rows=[[0]*len(self.mons) for _ in self.mons]
  for j,m in enumerate(self.mons):
   for a,c in self.mul(x,{m:1}).items():rows[self.idx[a]][j]=c
  return rows

def fixtures():
 fs=[]
 for k in range(56):
  D=[2,3,4,6][k%4];bases=[2,3][:1+(k//4)%2];Q=Quotient(D,bases);C=Circuit([(b,D) for b in bases]);coef=[RNG.randint(-4,4) for _ in range(len(bases)+2)]
  x=C.c(coef[0]);a={Q.z:coef[0]}
  for j in range(len(bases)):
   x=C.add(x,C.mul(C.c(coef[j+1]),j));ex=list(Q.z);ex[j]=1;a=Q.add(a,{tuple(ex):coef[j+1]})
  if len(bases)==2:
   x=C.add(x,C.mul(C.c(coef[-1]),C.mul(0,1)));a=Q.add(a,{(1,1):coef[-1]})
  matrix=Q.matrix(a);ch=[int(t) for t in fmpz_mat(matrix).charpoly()]
  test={}
  for v in reversed(ch):test=Q.add(Q.mul(test,a),{Q.z:v})
  assert not test
  y=C.poly(x,ch);oracle={'kind':'exact multiplication-matrix characteristic polynomial','D':D,'bases':bases,'linear_product_coefficients':coef,'characteristic_coefficients_low_to_high':ch,'matrix_sha256':hashlib.sha256(json.dumps(matrix).encode()).hexdigest(),'exact_quotient_remainder':0}
  fs.append(C.fixture(f'char_{k:02}_zero',y,True,oracle,'characteristic polynomial'))
  y=C.add(y,C.c(1));fs.append(C.fixture(f'char_{k:02}_plus_one',y,False,{'kind':'preceding exact characteristic identity plus one','value':1},'characteristic polynomial perturbation'))
 # Eight dependent-radicand identities, each with a +1 perturbation.
 deps=[([(8,2),(2,2)],[(1,0),(-2,1)]), ([(4,3),(2,3)],None), ([(12,2),(3,2)],[(1,0),(-2,1)]), ([(81,4),(3,1)],[(1,0),(-1,1)]), ([(72,2),(2,2)],[(1,0),(-6,1)]), ([(32,5),(2,1)],[(1,0),(-1,1)]), ([(128,7),(2,1)],[(1,0),(-1,1)]), ([(4,2),(8,3),(16,4)],[(1,0),(1,1),(-2,2)])]
 for k,(roots,terms) in enumerate(deps):
  C=Circuit(roots)
  if terms is None:y=C.sub(C.pw(1,2),0)
  else:
   y=C.c(0)
   for a,i in terms:y=C.add(y,C.mul(C.c(a),i))
  fs.append(C.fixture(f'dependent_{k}_zero',y,True,{'kind':'exact positive-root power relation','relation':'nonnegative powers identify the indicated radicals'},'dependent radicands'))
  y=C.add(y,C.c(1));fs.append(C.fixture(f'dependent_{k}_plus_one',y,False,{'kind':'preceding identity plus one','value':1},'dependent perturbation'))
 for k in range(8):
  C=Circuit([(0,3),(1,6),(17,1)]);x=C.c(k+2)
  for j in range(k+4):x=C.mul(x,x)
  y=C.sub(x,x) if k%2==0 else C.add(x,C.c(1))
  fs.append(C.fixture(f'integer_{k}',y,k%2==0,{'kind':'integer repeated squaring; exact self-subtraction or positive integer plus one'},'r=0 and repeated squaring'))
 for k in range(4):
  if k<2:
   C=Circuit([(2,2)]);y=C.pw(C.sub(0,C.c(1)),8192*(k+1));oracle={'kind':'positive power of sqrt2-1; nonzero algebraic unit','exponent':8192*(k+1),'magnitude_upper_bound':'less than 10^-1900 since 0<sqrt2-1<1/2 and exponent>=8192'}
  else:
   n=1<<(70+10*k);C=Circuit([(n*n+1,2)]);y=C.sub(0,C.c(n));oracle={'kind':'sqrt(n²+1)-n positive; squares differ by1','n':str(n)}
  fs.append(C.fixture(f'tiny_{k}',y,False,oracle,'tiny positive values and cancellation'))
 for k in range(4):
  d=(1<<(80+8*k))+1;C=Circuit([(2,d)]);y=C.sub(C.pw(0,d),C.c(2))
  if k%2:y=C.add(y,C.c(1))
  fs.append(C.fixture(f'binary_degree_{k}',y,k%2==0,{'kind':'defining binomial with binary degree; optional plus one','degree':str(d)},'large binary degrees'))
 assert len(fs)==144
 return fs

def main():
 start=time.time();fs=fixtures();(OUT/'flat_fixtures.json').write_text(json.dumps(fs,indent=2)+'\n');primes=[];attempts=0
 # All mod48 primes satisfy the small-degree fixtures; separately require all large odd degrees coprime to p(p-1).
 M=math.lcm(*(d for f in fs for a,d in f['roots'] if d%2))
 while len(primes)<8:
  n=RNG.getrandbits(159)+(1<<159);n+=(47-n)%48;attempts+=1
  if n.bit_length()==160 and math.gcd(M,n*(n-1))==1 and fmpz(n).is_prime()==1:primes.append(n)
 results=[]
 for j,f in enumerate(fs):
  evaluations=[]
  for k,p in enumerate(primes):
   val,norm=evaluate(f,p,202612020000+j*31+k)
   assert (val==(0,0))==f['expected_zero'],(f['id'],p,val)
   evaluations.append({'prime_index':k,'value':[str(v) for v in val],'normalization':norm})
  results.append({'id':f['id'],'expected_zero':f['expected_zero'],'outcome':'PASS','evaluations':evaluations})
 # Without normalization the true relation sqrt8=2sqrt2 fails for deliberately incompatible choices.
 p=primes[0];F=Field(p);x=F.sqrt(F.int(2),random.Random(1));wrong=F.neg(F.mul(F.int(2),x));bad=F.add(wrong,F.neg(F.mul(F.int(2),x)));assert bad!=F.zero and F.mul(wrong,wrong)==F.int(8)
 out={'date':'2026-12-02','reviewer':'GPT-6 Astra Pro (OpenAI), /root/p01_math; separate mode/effort not exposed','classification':'explicit verified replacement experiments; independent implementation, not historical replay or formal certificate','python':sys.version,'python_flint':flint.__version__,'fixture_count':len(fs),'prime_count':len(primes),'modular_evaluations':len(fs)*len(primes),'primes':[str(p) for p in primes],'prime_validation':'fmpz.is_prime()==1 (proven primality, not probable-prime predicate)','candidate_draws':attempts,'sampling_scope':'seeded admissible 160-bit test primes; not implementation of proposition with unspecified effective absolute constants','negative_control_without_normalization':{'prime':str(p),'sqrt2':list(x),'incompatible_sqrt8':list(wrong),'nonzero_difference':list(bad),'outcome':'expected failure reproduced'},'elapsed_seconds':time.time()-start,'results':results,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'fixtures_sha256':hashlib.sha256((OUT/'flat_fixtures.json').read_bytes()).hexdigest()}
 (OUT/'flat_results.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({k:out[k] for k in ['fixture_count','prime_count','modular_evaluations','candidate_draws','elapsed_seconds','source_sha256','fixtures_sha256']}),flush=True)
if __name__=='__main__':main()
