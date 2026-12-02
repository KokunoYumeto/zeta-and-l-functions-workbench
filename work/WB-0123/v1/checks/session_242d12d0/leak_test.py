"""Is the leak of the selected prolate space controlled by weighted mass?  (fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026)
For psi = sum c_n psi_n in the span of the parity-selected prolate functions (full index n <= 4c, time [-1,1], band [-c, c] with phase 2 pi), w its band-limited extension:
   leak(psi) = ||w||^2 over |u| > 1 = sum |c_n|^2 (1 - lam_n)/lam_n     (positive half line norms).
   weight_kappa(psi) = int_0^1 |psi|^2 u^kappa du.
Printed: the largest value of leak/weight over the space, for kappa = 1, 2, 3.8, 6 and growing c.
Why: ||E_f psi||^2 >= C weight_kappa(psi) with kappa = 2 sigma_0 - 1 as soon as |f| >= const on Re s = sigma_0 (Hardy space, no Euler product, no zero-free region);
if leak <= C' weight_kappa, the tail functional at any zero is bounded by Lam^(-beta-1/2) ||E_f psi||: the Gram bound and the Moebius input are not needed any more, and the function need not have an Euler product."""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
src = open("freq_check.py", encoding="utf-8").read().split("\nif __name__")[0]
F = {}
exec(compile(src, "freq_check_functions", "exec"), F)


def data(c, par, shift=0):
    C = 2 * np.pi * c
    nmax = int(np.floor(4 * c + 1e-12)) + shift
    kk, V = F["prolate"](C, nmax, par)
    x, wq = np.polynomial.legendre.leggauss(max(400, int(1.2 * len(kk) * 2) + 200))
    xp = (x + 1) / 2                       # nodes on (0, 1)
    wp = wq / 2
    # Legendre values of the parity on (0,1)
    K = kk[-1]
    P = np.zeros((K + 1, len(xp)))
    P[0] = 1
    P[1] = xp
    for j in range(1, K):
        P[j + 1] = ((2 * j + 1) * xp * P[j] - j * P[j - 1]) / (j + 1)
    # functions orthonormal on (0,1) in the half-line norm: psi0 orthonormal on [-1,1] -> times sqrt 2
    Psi = (V * np.sqrt(kk + 0.5)[:, None]).T @ P[kk] * np.sqrt(2.0)        # (functions, nodes)
    Gr = (Psi * wp) @ Psi.T
    err = np.abs(Gr - np.eye(len(Gr))).max()
    # eigenvalues of P B P on the parity space: kernel 2c sinc on [-1,1]; lam_n = Rayleigh quotient of the integral operator restricted to the parity: use the finite Fourier transform mu_n:
    # int_{-1}^{1} e^{2 pi i c x y} psi(y) dy = mu psi(x), lam = c |mu|^2 ; evaluate by projecting on psi
    if par == 0:
        FT = 2 * np.cos(2 * np.pi * c * np.outer(xp, xp))
    else:
        FT = 2 * np.sin(2 * np.pi * c * np.outer(xp, xp))
    img = (Psi * wp) @ FT                   # (functions, nodes): finite Fourier transform of psi_n at the nodes
    mu = ((img * Psi) * wp).sum(axis=1)
    lam = c * mu ** 2
    # leak 1 - lam by its own quadrature for accuracy near 1: use 1 - lam (fine down to 1e-13)
    return xp, wp, Psi, lam, err


for par in (0, 1):
    print("parity", par)
    for c in (4, 8, 16, 32, 64, 128):
        xp, wp, Psi, lam, err = data(c, par)
        one = np.clip(1 - lam, 1e-14, None)
        D = one / lam
        out = []
        for kap in (1.0, 2.0, 3.8, 6.0):
            M = (Psi * (wp * xp ** kap)) @ Psi.T
            s = np.sqrt(D)
            X = np.linalg.solve(M, np.diag(s))
            T = s[:, None] * X
            T = (T + T.T) / 2
            ev = np.linalg.eigvalsh(T)
            out.append(ev[-1])
        print("  c %-4d functions %-4d lam last %.4f  orthonormality error %.1e | max leak/weight: kappa 1: %.3f  2: %.3f  3.8: %.3f  6: %.3f" % (c, len(lam), lam[-1], err, *out), flush=True)
