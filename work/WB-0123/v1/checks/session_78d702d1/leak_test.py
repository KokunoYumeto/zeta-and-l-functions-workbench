"""Own test of Theorem 5.3 (leakage) of paper_v2 (sha ab65f91f): largest quotient of leakage to weighted mass on the selected space.
Sinc kernel on Gauss-Legendre nodes, parity-reduced; N = the first selected eigenfunctions of the parity; generalized eigenproblem.
fork 2 (dd887cb0), Claude Opus 5.5 at effort max, 1 Dec 2026, written from the definitions, without fork 3's or main's programs."""
import math
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh


def setup(c, parity, nodes):
    x, w = leggauss(2 * nodes)
    x, w = x[nodes:], w[nodes:]                      # positive half; parity reduction, norm on [-1,1] = 2 * half
    d = x[:, None] - x[None, :]
    s = x[:, None] + x[None, :]
    C = 2 * math.pi * c
    with np.errstate(invalid="ignore", divide="ignore"):
        A = np.where(d == 0, C / math.pi, np.sin(C * d) / (math.pi * d))
    B = np.sin(C * s) / (math.pi * s)
    K = A + B if parity == 0 else A - B
    rw = np.sqrt(w)
    ev, V = eigh(rw[:, None] * K * rw[None, :])
    return x, w, ev[::-1], V[:, ::-1]


def quotient(c, parity, kappas, shift=0.0, nodes=None):
    nodes = nodes or int(5 * c + 120)
    x, w, ev, V = setup(c, parity, nodes)
    top = math.floor(4 * c + shift * math.log(c)) if shift else math.floor(4 * c)
    idx = [n for n in range(top + 1) if n % 2 == parity]
    k = len(idx)
    nu, N = ev[:k], V[:, :k]
    lam = (1 - nu) / nu                               # leakage form on functions normalized inside the window
    out = []
    for kap in kappas:
        G = N.T @ (x[:, None] ** kap * N)
        mu, U = eigh(np.diag(lam), G)
        a = U[:, -1]
        f = N @ a
        out.append((kap, mu[-1], a, f, lam, x, w))
    return nu[-1], ev[k], out


if __name__ == "__main__":
    print("c, parity, last selected eigenvalue, first omitted, largest quotients for kappa = 1, 2, 3, 3.8")
    for parity in (0, 1):
        for c in (4, 8, 16, 32, 64, 128):
            a, b, out = quotient(c, parity, (1, 2, 3, 3.8))
            print(c, "even" if parity == 0 else "odd", "%.4f %.4f" % (a, b), " ".join("%.4f" % o[1] for o in out), flush=True)
    print("moved thresholds (shift b: index <= 4c + b log c), kappa = 3")
    for sh in (-0.3, -0.15, 0.15, 0.3):
        for parity in (0, 1):
            print(sh, parity, [(c, "%.3f/%.3f" % (r[0], r[1]), "%.3f" % r[2][0][1]) for c in (8, 16, 32, 64, 128) for r in [quotient(c, parity, (3,), sh)]], flush=True)
    a, b, out = quotient(64, 1, (3.8,))
    kap, mu, v, f, lam, x, w = out[0]
    leak = float(v @ (lam * v))
    f2 = f * f
    mass, wm = f2.sum(), (f2 * x ** kap).sum()
    near = f2[x < .1].sum()
    print("remark: c=64 kappa=3.8 odd: quotient %.4f; normalized to leakage 1: weighted mass %.4f, mass %.4g, share outside |x|<0.1: %.6f" % (mu, wm / leak, mass / leak, 1 - near / mass))
