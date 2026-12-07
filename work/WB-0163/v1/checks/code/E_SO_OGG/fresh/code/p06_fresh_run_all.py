from pathlib import Path
import subprocess,sys,json,datetime,time,ast,hashlib,os,argparse
ap=argparse.ArgumentParser();ap.add_argument('--gp',default='gp');args=ap.parse_args()
B=Path(__file__).resolve().parents[1]
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
programs=['arithmetic','covers','cm','local','analytic','final_controls','general2']
start=datetime.datetime.now(datetime.timezone.utc).isoformat();checks=[]
def run(cmd,name):
 t=time.monotonic();print('START',name,flush=True)
 with open(B/'records'/('p06_fresh_rerun_'+name+'.txt'),'w') as f:
  subprocess.run(cmd,cwd=B,env=env,stdout=f,stderr=subprocess.STDOUT,check=True)
 elapsed=time.monotonic()-t;print('DONE',name,round(elapsed,3),'seconds',flush=True)
 checks.append({'program':name,'elapsed_seconds':elapsed,'exit_code':0})
run([args.gp,'-q','-f','-s','256000000','code/p06_fresh_generate_inputs.gp'],'generate_inputs')
def lines(p):return [ast.literal_eval(x) for x in p.read_text().splitlines() if x.strip()]
for generated,original in [('basis','modular_basis1500'),('coefficients','coefficients'),('polclass','polclass')]:
 a=B/'records'/('p06_fresh_regenerated_'+generated+'.txt');b=B/'records'/('p06_fresh_'+original+'.txt')
 assert lines(a)==lines(b),(generated,'literal input regeneration mismatch')
 print('EXACT INPUT MATCH',generated,flush=True)
def strip(x):
 if isinstance(x,dict):return {k:strip(v) for k,v in x.items() if k not in ['time_utc','utc']}
 if isinstance(x,list):return [strip(v) for v in x]
 return x
for name in programs:
 run([sys.executable,'code/p06_fresh_'+name+'.py'],name)
 a=json.loads((B/'records'/('p06_fresh_'+name+'.json')).read_text());b=json.loads((B/'expected'/('p06_fresh_'+name+'.json')).read_text())
 assert strip(a)==strip(b),(name,'certificate differs beyond timestamp')
 print('EXACT CERTIFICATE MATCH',name,flush=True)
receipt={'start_utc':start,'end_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'all_passed':True,'programs':checks,'comparison':'All regenerated exact PARI inputs match literal delivered inputs. All seven certificate JSON outputs match prior independent executions after removing timestamp fields only.','execution':'Serial one process at a time; started in a newly created empty directory populated only from the delivered portable package.','python':sys.version,'gp_executable':args.gp,'files':[]}
for p in sorted(B.rglob('*')):
 if p.is_file() and '__pycache__' not in p.parts:
  data=p.read_bytes();receipt['files'].append({'path':str(p.relative_to(B)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
(B/'records/p06_fresh_clean_rerun_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('CLEAN RERUN PASSED',flush=True)
