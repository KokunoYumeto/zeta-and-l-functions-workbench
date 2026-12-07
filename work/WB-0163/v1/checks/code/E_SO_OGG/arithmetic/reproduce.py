#!/usr/bin/env python3
"""Regenerate every arithmetic certificate from this delivered directory alone.

Usage: GP_EXEC=/absolute/path/to/gp python reproduce.py --out /empty/directory
Dependencies: Python3, SymPy, mpmath; PARI/GP with modular symbols/forms.
The output directory must be absent or empty. No network or manuscript needed.
"""
import argparse,hashlib,json,os,shutil,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
def main(out):
    if out.exists() and any(out.iterdir()):raise SystemExit('Output directory must be empty')
    out.mkdir(parents=True,exist_ok=True);out=out.resolve()
    gp=os.environ.get('GP_EXEC') or shutil.which('gp')
    if not gp:raise SystemExit('Set GP_EXEC to a PARI/GP executable')
    versions=subprocess.check_output([gp,'--version-short'],text=True,stderr=subprocess.STDOUT).strip()
    import sympy,mpmath
    (out/'runtime_versions.json').write_text(json.dumps({'python':sys.version,'sympy':sympy.__version__,'mpmath':mpmath.__version__,'pari_gp':versions},indent=2)+'\n')
    def run(name,args):
        start=time.monotonic();print('START',name,flush=True)
        with (out/(name+'.log')).open('w') as log:
            subprocess.run(args,cwd=out,stdout=log,stderr=subprocess.STDOUT,check=True)
        text=(out/(name+'.log')).read_text()
        if any('***' in line and 'Warning:' not in line for line in text.splitlines()):raise RuntimeError('GP error in '+name)
        print('END',name,round(time.monotonic()-start,2),'seconds',flush=True)
    run('exact_arithmetic',[sys.executable,str(HERE/'exact_arithmetic.py'),'--out',str(out)])
    data=json.loads((HERE/'input_data.json').read_text());ps=[11,17,19,23,29,31,41,47,59,71]
    (out/'curve_polynomials.txt').write_text(str([[p,data['polynomials'][str(p)]] for p in ps])+'\n')
    run('modular_symbols',[gp,'-q','-f',str(HERE/'modular_symbols.gp')])
    run('fourier_coefficients',[gp,'-q','-f',str(HERE/'fourier_coefficients.gp')])
    run('finite_crosschecks',[gp,'-q','-f',str(HERE/'finite_crosschecks.gp')])
    run('derivatives17',[sys.executable,str(HERE/'rigorous_derivatives.py'),'--work',str(out),'--mode','level17'])
    run('higher_derivatives',[sys.executable,str(HERE/'rigorous_derivatives.py'),'--work',str(out),'--mode','higher'])
    run('check_results',[sys.executable,str(HERE/'check_results.py'),'--work',str(out)])
    # All stage logs are now closed. Rebuild the manifest so its log hashes
    # describe complete files, including check_results.log itself.
    (out/'output_hashes.json').write_text(json.dumps({f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(out.iterdir()) if f.is_file() and f.name!='output_hashes.json'},indent=2)+'\n')
    print('ALL ARITHMETIC CERTIFICATES REPRODUCED',flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();main(a.out)
