"""Definition-level controls for polar Gram limits, Legendre jets and adjoint smoothing.
No zero data or spectral approximations enter these model normalizations.
"""
import json, math
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
from scipy.special import eval_legendre, factorial2

def scalar_test(t):
    return math.exp(-1/(1-(t-1)**2)) if abs(t-1)<1 else 0.

def auto(t,sgn):
    # Translation V(t)f(v)=f(v-t), integrated on the intersection of the rays.
    bound=max(0,t) if sgn==1 else min(0,t)
    if sgn==1: return quad(lambda v: math.exp(-v+t/2),bound,np.inf)[0]
    return quad(lambda v: 0.25*math.exp(v-t/2),-np.inf,bound)[0]

def main():
    control={}
    for sgn,scale in [(1,1.),(-1,.25)]:
        errors=[abs(auto(t,sgn)-scale*math.exp(-abs(t)/2)) for t in [-3,-.4,0.,.4,3]]
        assert max(errors)<3e-12
    H=lambda y:quad(lambda t:scalar_test(t)*math.exp(t*y),0,2)[0]
    K=quad(lambda t:scalar_test(t)*math.exp(-abs(t)/2),0,2)[0]
    polar=1.25*K-.25*H(-.5)-H(.5); assert polar<0
    trace_tests=[]
    for aperture in [10,10000,10000000]:
        X=np.diag([.5,1])/np.sqrt(aperture); B=np.linalg.inv(np.eye(2)+X.T@X)
        P=np.vstack((X,np.eye(2)))@B@np.hstack((X.T,np.eye(2)))
        diff=P-np.diag([0,0,1,1]); vals=eigvalsh(diff)
        trace=np.trace(diff@np.diag([K,K,H(-.5),H(.5)]))*aperture
        trace_tests.append([aperture,float(np.sqrt(aperture)*sum(abs(vals))),float(trace)])
    assert abs(trace_tests[-1][1]-3)<1e-6 and abs(trace_tests[-1][2]-polar)<1e-6
    control['polar']={'limiting_scaled_trace_norm':3,'test_limit':polar,'graph_models':trace_tests}
    jets=[]
    for m in range(1,7):
        # Project the degree-m Taylor coefficient onto its normalized top Legendre component.
        integral=quad(lambda u:u**m*eval_legendre(m,u),-1,1)[0]/(2*math.factorial(m))
        coeff=(2*m+1)*integral**2
        predicted=(2*m+1)/float(factorial2(2*m+1))**2
        assert abs(coeff/predicted-1)<5e-12
        jets.append([m,coeff])
    control['legendre_central_coefficients']=jets
    control['simple_line_doubled_halfwidth']=2*brentq(lambda x:(math.sin(x)/x)**2-.5,1,2)
    return control
if __name__=='__main__':print(json.dumps(main(),indent=2))
