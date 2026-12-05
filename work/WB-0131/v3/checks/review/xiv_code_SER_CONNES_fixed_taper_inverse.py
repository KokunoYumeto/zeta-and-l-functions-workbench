"""Fixed compact physical taper. Generate held-out derivative spectra; invert cluster means."""
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.special import expit


def grid(order):
    g, a = leggauss(order)
    pieces = [(-.97, -.17), (-.17, .29), (.29, .84)]
    x = np.concatenate([lo + (g + 1)*(hi-lo)/2 for lo,hi in pieces])
    weights = np.concatenate([a*(hi-lo)/2 for lo,hi in pieces])
    w, dw = np.ones_like(x), np.zeros_like(x)
    for lo, hi, direction in [(-.97,-.17,1),(.29,.84,-1)]:
        selected = (x > lo) & (x < hi)
        v = (x[selected] - lo)/(hi-lo)
        v = v if direction == 1 else 1-v
        w[selected] = expit(1/(1-v)-1/v)
        dw[selected] = (direction/(hi-lo))*w[selected]*(1-w[selected])*(1/v**2+1/(1-v)**2)
    return x,weights,w,dw


def spectrum(data, length, centers, orders, direct):
    x, a, w, dw = data
    raw, deriv, edge = [], [], []
    for s,m in zip(centers,orders):
        carrier = np.exp(-1j*s*length*x)
        for j in range(m):
            p = x**j
            dp = j*x**(j-1) if j else np.zeros_like(x)
            raw.append(w*p*carrier)
            deriv.append((s*w*p + 1j*w*dp/length)*carrier)
            edge.append(1j*dw*p*carrier/length)
    f,d,e = (np.column_stack(columns) for columns in (raw,deriv,edge))
    gram = f.conj().T @ (a[:,None]*f)
    bulk = f.conj().T @ (a[:,None]*d)
    h = bulk + f.conj().T @ (a[:,None]*e) if direct else (bulk+bulk.conj().T)/2
    assert np.max(abs(h-h.conj().T)) < 2e-10
    return eigh(h,gram,eigvals_only=True),float(np.linalg.cond(gram)),float(np.max(abs(bulk-bulk.conj().T)))


def means(eigen, orders):
    return np.array([part.mean() for part in np.split(eigen,np.cumsum(orders)[:-1])])


def recover(y, orders, length, data):
    x = y.copy()
    history = []
    def correction(s):
        return means(spectrum(data,length,s,orders,False)[0],orders)-s
    for _ in range(30):
        new = y-correction(x)
        history.append(float(max(abs(new-x))))
        x = new
        if history[-1]<1e-13:
            break
    delta = 2e-6
    eye = np.eye(len(x))
    jac = np.column_stack([(correction(x+delta*e)-correction(x-delta*e))/(2*delta) for e in eye])
    return x, history, float(np.linalg.norm(jac,ord=np.inf))


def main():
    simulation, model = grid(176), grid(114)
    rows=[]
    for centers,orders,lengths in [
        ([-.78,.63],[2,3],[8,12,19]),
        ([-1.21,-.16,1.09],[3,2,4],[12,16,23]),
        ([.35],[4],[8,16])
    ]:
        for length in lengths:
            spectrum_obs,condition,missing_edge = spectrum(simulation,length,centers,orders,True)
            y=means(spectrum_obs,orders)
            clean,steps,norm=recover(y,orders,length,model)
            noise = 1e-8*np.cos(np.arange(len(spectrum_obs))+.3)
            measured = means(spectrum_obs+noise,orders)
            noisy,_,_ = recover(measured,orders,length,model)
            exact = np.array(centers)
            assert max(abs(clean-exact))<1e-10 and max(abs(noisy-exact))<2e-8
            assert norm<.5 and missing_edge>1e-3
            rows.append(dict(centers=centers,orders=orders,length=length,
                observed_eigenvalues=np.round(spectrum_obs,10).tolist(),
                mean_error=float(max(abs(y-exact))),recovered_error=float(max(abs(clean-exact))),
                perturbed_recovery_error=float(max(abs(noisy-exact))),iterations=len(steps),
                correction_jacobian_norm=norm,gram_condition=condition,
                hermitian_defect_when_edge_is_omitted=missing_edge))
    first, second = rows[-2:]
    error=max(abs(2*np.array(second["observed_eigenvalues"])-np.array(first["observed_eigenvalues"])-.35))
    assert error<3e-10
    print(json.dumps(dict(taper=[-.97,-.17,.29,.84],measurement_noise=1e-8,
          isolated_doubled_length_error_from_rounded_output=error,cases=rows),indent=2))

if __name__=="__main__":
    main()
