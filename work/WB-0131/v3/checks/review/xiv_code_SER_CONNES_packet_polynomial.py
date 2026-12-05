"""Build Gram and derivative matrices from a smooth compact window."""
import json
import numpy as np
from numpy.polynomial.legendre import leggauss


def main():
    x, weights = leggauss(125)
    # Flat bump. Only the local algebraic coefficient uses this example.
    w = np.exp(-1 / (1-x*x))
    derivative = -2*x*w / (1-x*x)**2
    ans = []
    for m in (1, 2, 3, 4):
        basis = np.array([x**j * w for j in range(m)])
        first = np.array([x**j * derivative + (j*x**(j-1)*w if j else 0) for j in range(m)])
        gram = (basis * weights) @ basis.T
        J = (basis * weights) @ first.T
        eig, vec = np.linalg.eigh(gram)
        whitening = (vec * eig**(-.5)) @ vec.T
        H = 1j * whitening @ J @ whitening
        assert np.max(abs(H-H.conj().T)) < 1e-9
        shifts = np.linalg.eigvalsh(H)
        target = -float(np.sum(shifts**2))/2
        measured = []
        for L in (20, 40, 80, 160):
            # The test coordinate lies one unit to the right of the carrier.
            observed = L**2 * (np.prod(1-shifts/L)-1)
            measured.append(round(float(observed), 9))
        assert abs(measured[-1]-target) < .01
        assert m==1 or abs(target)>1
        ans.append(dict(multiplicity=m, trace_square_coefficient=round(target,9),
                        L_squared_error=measured, mean_replacement_error=round(float(np.mean(shifts)),12)))
    return ans


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
