"""leak/weight again, without forming the weight matrix: M = F^T F with F = (sqrt(w_k) x_k^(kappa/2) psi_n(x_k)) and a QR factorization, so that the conditioning is c^(kappa/2) and not c^kappa
(main's question of 14:10 UTC: leak_test.out has 257.2 at parity 0, kappa 6, c = 128).  Largest value of sum |c_n|^2 (1 - lam_n)/lam_n over int_0^1 |psi|^2 x^kappa = ||R^(-T) D^(1/2)||^2.
Fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026."""
import sys
import time

import numpy as np
from scipy.linalg import solve_triangular

sys.stdout.reconfigure(encoding="utf-8")
src = open("leak_test.py", encoding="utf-8").read().split("\nfor par in (0, 1):")[0]
src = src.replace("max(400, int(1.2 * len(kk) * 2) + 200)", "max(600, int(1.3 * len(kk) * 2) + 300)")
exec(compile(src, "leak_functions", "exec"))
for par in (0, 1):
    print("parity", par)
    for c in (4, 8, 16, 32, 64, 128, 256):
        t0 = time.time()
        xp, wp, Psi, lam, err = data(c, par)
        D = np.clip(1 - lam, 1e-15, None) / lam
        out = []
        for kap in (1.0, 2.0, 3.8, 6.0, 8.0):
            Fm = (np.sqrt(wp) * xp ** (kap / 2))[:, None] * Psi.T
            R = np.linalg.qr(Fm, mode="r")
            X = solve_triangular(R, np.diag(np.sqrt(D)), trans="T", lower=False)
            out.append(np.linalg.norm(X, 2) ** 2)
        print("  c %-4d functions %-4d last eigenvalue %.4f orthonormality %.1e | kappa 1: %.3f  2: %.3f  3.8: %.3f  6: %.3f  8: %.3f   (%.0f s)" % (c, len(lam), lam[-1], err, *out, time.time() - t0), flush=True)
