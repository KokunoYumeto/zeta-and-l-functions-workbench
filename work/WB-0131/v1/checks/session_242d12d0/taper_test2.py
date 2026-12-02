r"""The operator D = w C_phi (1 - Q_Lambda) C_phi w (zeta function, sharp prolate cutoff, two constraints): w a window that vanishes near +-L, C_phi the Fourier multiplier phi (a Gaussian). Its largest eigenvalues, and the
eigenvalues of i d/dt compressed to the span of its first M eigenvectors, against the zeros; beside them the same for the sharp window (the compression of i d/dt, frequencies in a band, to the sharp defect, Theorem 1.5(iii)).
Theta images from absorption_zeta.py of session 84594201. fork 3, transcript 242d12d0, Claude Opus 5.5 at effort max, 1 December 2026.   usage: taper_test2.py LAMBDA TAU0 SIGMA RHO [M]"""
import importlib.util
import sys

import mpmath as mp
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
S_ = importlib.util.spec_from_file_location("az", "absorption_zeta.py")
az = importlib.util.module_from_spec(S_)
S_.loader.exec_module(az)
zs = np.array([float(mp.im(mp.zetazero(k))) for k in range(1, 16)])
Lam = float(sys.argv[1])
L, T, WT, Qz, cnt, lo = az.images(Lam)
sq = np.sqrt(WT)
print("Lam %g L %.4f nodes %d theta images %d lowest eigenvalue %.3f" % (Lam, L, len(T), Qz.shape[1], lo), flush=True)
jobs = [[float(x) for x in a.split(",")] for a in sys.argv[2:]]
for tau0, sigma, rho in jobs:
    Lw = L - rho
    u = np.clip(T / Lw, -1, 1)
    for name, w, dw in (("cos^2", np.cos(np.pi * u / 2) ** 2, -np.pi / Lw * np.cos(np.pi * u / 2) * np.sin(np.pi * u / 2)),
                        ("cos^4", np.cos(np.pi * u / 2) ** 4, -2 * np.pi / Lw * np.cos(np.pi * u / 2) ** 3 * np.sin(np.pi * u / 2))):
        w = np.where(np.abs(T) < Lw, w, 0)
        dw = np.where(np.abs(T) < Lw, dw, 0)
        x, v = np.polynomial.legendre.leggauss(400)
        tq, wq = tau0 + 7 * sigma * x, 7 * sigma * v
        phi = np.exp(-(tq - tau0) ** 2 / (2 * sigma * sigma))
        F = np.exp(-1j * T[:, None] * tq[None, :]) * sq[:, None] * np.sqrt(wq / (2 * np.pi))[None, :]
        FZ = F.conj().T @ Qz
        core = np.eye(len(tq)) - FZ @ FZ.conj().T
        Y = phi[:, None] * (F.conj().T * w[None, :])               # n_q x n_t
        e, U = np.linalg.eigh((core + core.conj().T) / 2)
        e = np.clip(e, 0, None)
        rt = (U * np.sqrt(e)) @ U.conj().T
        YY = Y @ Y.conj().T
        lam, R = np.linalg.eigh(rt @ YY @ rt)
        lam, R = lam[::-1], R[:, ::-1]
        near = zs[np.argsort(np.abs(zs - tau0))]
        print("  tau0 %.2f sigma %.1f rho %.2f window %s | eigenvalues of D: %s" % (tau0, sigma, rho, name, " ".join("%.1e" % x for x in lam[:9])))
        for M in (1, 2, 3, 4, 5):
            p = rt @ R[:, :M] / np.sqrt(lam[:M])
            V = F @ (phi[:, None] * p)
            dV = F @ ((-1j * tq * phi)[:, None] * p)
            vv = w[:, None] * V
            dv = dw[:, None] * V * 1.0 + w[:, None] * dV
            G = vv.conj().T @ vv
            A = vv.conj().T @ (1j * dv)
            A = (A + A.conj().T) / 2
            g, X = np.linalg.eigh((G + G.conj().T) / 2)
            X = X / np.sqrt(g)
            ev = np.linalg.eigvalsh(X.conj().T @ A @ X)
            tgt = np.sort(near[:M])
            print("    M %d: %s | minus the nearest zeros %s" % (M, " ".join("%.5f" % y for y in ev), " ".join("%+.1e" % y for y in ev - tgt)))
sys.stdout.flush()
