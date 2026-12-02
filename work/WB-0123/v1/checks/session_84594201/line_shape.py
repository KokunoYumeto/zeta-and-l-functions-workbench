"""The shape of an absorption line (main 84594201, Claude Opus 5.5 at effort max, 1 December 2026): 1 - ||Q e_tau||^2 for tau = g + x/L against (sin x / x)^2 (simple zero), zeta, sharp prolate cutoff;
and against the finite-L prediction: the projection of e_tau on the span of the window plane waves of all zeros with |ordinate| <= 200. Uses images() of absorption_zeta.py (definitions only)."""
import sys
import numpy as np
import mpmath as mp
from absorption_zeta import images
mp.mp.dps = 15
zs = np.array([float(mp.im(mp.zetazero(k))) for k in range(1, 80)])
allz = np.concatenate([-zs[::-1], zs])
for Lam in [float(a) for a in sys.argv[1:]]:
    L, T, WT, Qz, cnt, lo = images(Lam)
    ins = T >= -L
    sq = np.sqrt(WT[ins]); Zi = Qz[ins]
    def q(tau):
        e = np.exp(-1j * tau * T[ins]) * sq / np.sqrt(2 * L)
        return float(np.sum(np.abs(Zi.T @ e) ** 2))
    G = np.sinc((allz[:, None] - allz[None, :]) * L / np.pi)
    def pred(tau):
        b = np.sinc((allz - tau) * L / np.pi)
        return float(b @ np.linalg.solve(G, b))
    print("Lambda %g, L = %.4f" % (Lam, L))
    for k in (0, 1, 3):
        g = zs[k]
        print("  zero %.4f" % g)
        for x in (0.0, 0.5, 1.0, np.pi / 2, 2.0, 2.5, np.pi):
            for s in (-1, 1):
                tau = g + s * x / L
                print("     x = %+.3f: 1-||Qe||^2 = %.5f   (sin x/x)^2 = %.5f   all zeros at finite L: %.5f" % (s * x, 1 - q(tau), np.sinc(x / np.pi) ** 2, pred(tau)), flush=True)
                if x == 0: break
