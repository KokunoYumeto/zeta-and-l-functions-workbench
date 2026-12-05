"""Independent finite checks of formulas in the third version. Run with Python/SciPy."""
from itertools import permutations
import json
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import spherical_jn
from scipy.linalg import eigvalsh

def central(size):
    matrix = np.eye(size, dtype=complex)/2
    for a in range(size):
        for b in range(size):
            if (a-b)%2:
                matrix[a,b] = 1j*np.sqrt((2*a+1)*(2*b+1))/(np.pi*(b-a)*(a+b+1))
    return matrix

def overlap(a,b):
    # The finite Wronskian at R gives the exact tail correction for two Bessel functions.
    radius=35
    def u(k): return radius*spherical_jn(k,radius)
    def du(k): return spherical_jn(k,radius)+radius*spherical_jn(k,radius,derivative=True)
    tail=(np.sin((b-a)*np.pi/2)-(u(a)*du(b)-du(a)*u(b)))/((b-a)*(a+b+1))
    value=quad(lambda x:spherical_jn(a,x)*spherical_jn(b,x),0,radius,epsabs=1e-12)[0]+tail
    return 1j**(b-a)*np.sqrt((2*a+1)*(2*b+1))*value/np.pi

jerr=max(abs(central(8)[a,b]-overlap(a,b)) for a in range(8) for b in range(8) if a!=b)
ev=eigvalsh(central(8))
assert jerr<1e-10 and np.min(ev)>0 and np.max(ev)<1 and np.max(abs(ev+ev[::-1]-1))<1e-12
half=brentq(lambda x:np.sinc(x/np.pi)**2-.5,1,2)
lines=np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
for p in permutations(range(4)):
    action=lines[:,p]@lines.T/4
    assert np.all(np.sum(np.abs(action),axis=0)==1) and np.all(np.sum(np.abs(action),axis=1)==1)
    assert np.trace(action)==sum(j==p[j] for j in range(4))-1
# One off-line zero. In Re w>0, B(w)=(w-b)/(w+b).
# Choose a meromorphic raw datum with unit residue at t and the prescribed zero.
b=.2; t=.5; B=lambda w:(w-b)/(w+b); B0=B(t)
def D(w): return (B(w)/B0-1)/(w-t)
def F(w): return 1/(w-t)+D(w)
def gram(x):
    return abs(F(1j*x))**2/(2*np.pi)
polar_mass=quad(gram,-np.inf,np.inf,epsabs=1e-12)[0]
assert abs(polar_mass-1/B0**2)<1e-11
opposite=lambda w:np.conj(B(w))*D(w)-(1/B0-np.conj(B(w)))/(w-t)
assert max(abs(opposite(1j*x)) for x in np.arange(-10,11)/3)<1e-13
g=lambda a:2*quad(lambda x:gram(x),0,np.inf,weight='cos',wvar=a,epsabs=1e-11)[0]
a=1.4; autocorr=g(a)
assert abs(autocorr-np.exp(-a/2)/B0**2)<1e-10 and abs(polar_mass-1)>1
print(json.dumps(dict(Bessel_matrix_worst_abs_error=jerr,m8_eigenvalues=ev.tolist(),m2_eigenvalues=eigvalsh(central(2)).tolist(),sinc_squared_FWHM=2*half,quartic_permutations_checked=24,polar_mass=polar_mass,polar_offline_mass_prediction=1/B0**2,polar_autocorrelation_at_1point4=autocorr,polar_false_control_no_Blaschke=1.0),indent=2))
