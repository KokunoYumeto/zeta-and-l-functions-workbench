"""Two simultaneous nontrivial polynomial packets under the calibrated taper."""
import json
import numpy as np
from scipy.linalg import eigvalsh

n_grid = 8192
x = np.linspace(-2,2,n_grid,endpoint=False)
dx = 4/n_grid
freq = 2*np.pi*np.fft.fftfreq(n_grid,dx)


def step(u):
    y = np.clip(u,0,1)
    a = np.exp(-1/np.maximum(y,1e-100))
    b = np.exp(-1/np.maximum(1-y,1e-100))
    return a/(a+b)


def taper_inputs():
    r=np.abs(x)
    w=1-.5*step((r-.1)/.15)-.5*step((r-.7)/.18)
    q=step((r-.26)/.045)*(1-step((r-.65)/.04))*(1+.15*x)
    return w,q


def cal(n,w,q,K=4):
    powers=np.array([x**j for j in range(K+1)])
    filt=np.sinc(.014*freq/(n*np.pi))**n
    def smooth(v):
        return np.fft.ifft(np.fft.fft(v)*filt).real
    base=smooth(w)
    bumps=np.array([smooth(w*q*p) for p in powers])
    desired=powers@(w*w)*dx
    z=np.zeros(K+1)
    for _ in range(5):
        v=base+z@bumps
        err=powers@(v*v)*dx-desired
        jac=2*(powers*v)@bumps.T*dx
        z-=np.linalg.solve(jac,err)
    v=base+z@bumps
    return v,float(np.max(np.abs(powers@(v*v)*dx-desired))),float(np.sum(np.abs(z)))


def packet_matrix(w,L,centers,orders):
    derivative=np.fft.ifft(1j*freq*np.fft.fft(w)).real
    columns=[]; derivatives=[]
    for carrier,order in zip(centers,orders):
        phase=np.exp(-1j*carrier*L*x)
        for j in range(order):
            p=x**j
            deriv=p*derivative+(j*x**(j-1)*w if j else 0)
            col=phase*w*p
            columns.append(col)
            derivatives.append(carrier*col+1j*phase*deriv/L)
    columns=np.asarray(columns).T
    derivatives=np.asarray(derivatives).T
    gram=columns.conj().T@columns*dx
    pencil=columns.conj().T@derivatives*dx
    assert np.max(np.abs(pencil-pencil.conj().T))<1e-10
    return eigvalsh((pencil+pencil.conj().T)/2,gram)


w,q=taper_inputs()
centers=np.array([-3.6,2.8])
orders=[2,3]
repeated=np.repeat(centers,orders)
fixed=np.concatenate([packet_matrix(w,1,[0],[j]) for j in orders])
rows=[]; observed={}
for L in [8,16,32,64,128]:
    v,res,change=cal(L,w,q)
    assert res<2e-14
    t=packet_matrix(v,L,centers,orders)
    observed[L]=t
    row={"L":L,"max_matched_moment_residual":res,"coefficient_l1":change,
        "full_two_packet_vs_fixed_block":float(np.max(np.abs(t-(repeated+fixed/L))))}
    if L//2 in observed:
        row["two_length_individual_center_error"]=float(np.max(np.abs(2*t-observed[L//2]-repeated)))
    rows.append(row)
assert rows[-1]["two_length_individual_center_error"]<1e-8
print(json.dumps({"model":"Direct physical derivative pencil for two different simultaneous clusters",
    "multiplicities":orders,"fixed_splittings":fixed.tolist(),"results":rows},indent=2))
