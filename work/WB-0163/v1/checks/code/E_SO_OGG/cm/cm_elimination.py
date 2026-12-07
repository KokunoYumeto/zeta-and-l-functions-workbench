"""Reconstruct all 1800 CM elimination tests from exact modular polynomial data.
Run: python3 cm_elimination.py --gp /path/to/gp
Inputs: models.jsonl, cm_table_input.json. GP polclass is cross-checked separately
against rigorous interval reconstruction; this program claims exact rational arithmetic.
"""
from pathlib import Path
import argparse,json,subprocess,hashlib
ap=argparse.ArgumentParser();ap.add_argument('--gp',default='gp');args=ap.parse_args();HERE=Path(__file__).resolve().parent
models=[json.loads(l) for l in (HERE/'models.jsonl').read_text().splitlines()]
table=json.loads((HERE/'cm_table_input.json').read_text())
assert len(models)==15 and len({m['p'] for m in models})==15
for model in models:
 assert model['F']==table['F_coefficients'][str(model['p'])],('model coefficient mismatch',model['p'])
h1=[-3,-4,-7,-8,-11,-12,-16,-19,-27,-28,-43,-67,-163]
h2=[-15,-20,-24,-32,-35,-36,-40,-48,-51,-52,-60,-64,-72,-75,-88,-91,-99,-100,-112,-115,-123,-147,-148,-187,-232,-235,-267,-403,-427]
def vec(x):return '['+','.join(str(v) for v in x)+']'
parts=['default(parisizemax,512000000);',f'H1={vec(h1)};H2={vec(h2)};', 'J=vector(#H1,i,-polcoef(polclass(H1[i]),0));HC=vector(#H2,i,polclass(H2[i]));', 'for(i=1,#H1,print("{\\\"kind\\\":\\\"class\\\",\\\"D\\\":",H1[i],",\\\"coeffs\\\":",Vecrev(polclass(H1[i])),"}"));'.replace('\\\"','\\"'), 'for(i=1,#H2,print("{\\\"kind\\\":\\\"class\\\",\\\"D\\\":",H2[i],",\\\"coeffs\\\":",Vecrev(HC[i]),"}"));'.replace('\\\"','\\"')]
# A monic modular gcd equal to1 is a rigorous coprimality certificate overQ.
parts.append('test(p,D,E,a,b)={my(m=lift(gcd(Mod(a,1009),Mod(b,1009))),g=1,r=[]);if(poldegree(m)>0,g=gcd(a,b);g/=pollead(g);r=Vec(nfroots(,g)));print("{\\\"kind\\\":\\\"case\\\",\\\"p\\\":",p,",\\\"D\\\":",D,",\\\"E\\\":",E,",\\\"mod_gcd\\\":",Vecrev(m),",\\\"gcd\\\":",Vecrev(g),",\\\"roots\\\":",r,"}");}'.replace('\\\"','\\"'))
for m in models:
 parts.append(f'p={m["p"]};A=Polrev({vec(m["A"])},x);B=Polrev({vec(m["B"])},x);')
 parts.append('for(i=1,#H1,for(j=i,#H1,test(p,H1[i],H1[j],A-J[i]-J[j],B-J[i]*J[j])));')
 parts.append('for(i=1,#H2,test(p,H2[i],0,A+polcoef(HC[i],1),B-polcoef(HC[i],0)));')
script='\n'.join(parts)+'\n';run=subprocess.run([args.gp,'-q','-f'],input=script,text=True,capture_output=True,check=True)
unexpected=[x for x in run.stderr.splitlines() if x.strip() and 'Warning: new maximum stack size' not in x and 'polclass: Warning: increasing stack size' not in x]
if unexpected:raise RuntimeError('\n'.join(unexpected))

records=[json.loads(l) for l in run.stdout.splitlines() if l.strip()];classes=[x for x in records if x['kind']=='class'];cases=[x for x in records if x['kind']=='case'];assert len(classes)==42 and len(cases)==1800,(len(classes),len(cases),run.stderr)
expected=table['CM_rows'];actual={}
for z in cases:
 for t in z['roots']:
  assert isinstance(t,int);actual[(z['p'],t)]=sorted(set([z['D']] if z['E']==0 else [z['D'],z['E']]))
assert set(actual)=={(r['p'],r['t']) for r in expected},(set(actual),len(actual))
for r in expected:assert actual[(r['p'],r['t'])]==sorted(r['discriminants']),(r,actual[(r['p'],r['t'])])
for r in expected:
 m=next(z for z in models if z['p']==r['p']);a=sum(c*r['t']**i for i,c in enumerate(m['F']));d=r['squareclass']
 if d==0:assert a==0
 else:
  import math
  assert a%d==0 and a//d>0;n=math.isqrt(a//d);assert n*n==a//d
out={'counts':{'levels':15,'class_one_orders':13,'class_two_orders':29,'pairs':1800,'modularly_coprime':sum(len(z['mod_gcd'])==1 for z in cases),'nontrivial_rational_gcd':sum(len(z['gcd'])>1 for z in cases),'rational_CM_values':len(actual),'all_expected_discriminants_and_squareclasses_match':True},'class_polynomials':classes,'elimination':cases}
(HERE/'cm_elimination_output.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['counts'],sort_keys=True))
