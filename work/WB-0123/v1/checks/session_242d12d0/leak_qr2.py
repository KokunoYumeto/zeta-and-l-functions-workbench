"""leak_qr.py with the small leaks computed directly: for functions with 1 - lam < 1e-9 the leak is the integral of |w|^2 over 1 < x < 3 from the exact band extension (absolute accuracy 1e-26), times 1.5 for the part beyond 3;
1 - lam in double precision has a floor of 1e-15, which a weight of order c^(-kappa) multiplies up (kappa = 6, c = 256; kappa = 8, c >= 64).  Fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026."""
import sys
import time

import numpy as np
from scipy.linalg import solve_triangular

sys.stdout.reconfigure(encoding="utf-8")
src = open("leak_test.py", encoding="utf-8").read().split("\nfor par in (0, 1):")[0]
src = src.replace("max(400, int(1.2 * len(kk) * 2) + 200)", "max(600, int(1.5 * len(kk) * 2) + 600)")
exec(compile(src, "leak_functions", "exec"))
for par in (0, 1):
    print("parity", par)
    for c in [float(x) for x in sys.argv[1:]] or [16, 64, 128]:
        t0 = time.time()
        xp, wp, Psi, lam, err = data(c, par)
        trig = np.cos if par == 0 else np.sin
        mu = np.sqrt(lam / c)
        sgn = np.sign(((Psi * wp) @ (2 * trig(2 * np.pi * c * np.outer(xp, xp))) * Psi * wp).sum(axis=1))
        D = np.clip(1 - lam, 1e-18, None) / lam
        small = np.where(1 - lam < 1e-9)[0]
        gx, gw = np.polynomial.legendre.leggauss(40)
        edges = np.linspace(1, 3, int(2 * c) + 1)
        xs = np.concatenate([(b - a) / 2 * gx + (a + b) / 2 for a, b in zip(edges[:-1], edges[1:])])
        ws = np.concatenate([(b - a) / 2 * gw for a, b in zip(edges[:-1], edges[1:])])
        acc = np.zeros(len(small))
        for i in range(0, len(xs), 2000):
            K = 2 * trig(2 * np.pi * c * np.outer(xs[i:i + 2000], xp))
            w = (K * wp[None, :]) @ Psi[small].T / (mu[small] * sgn[small])[None, :]
            acc += (w ** 2 * ws[i:i + 2000, None]).sum(axis=0)
        D[small] = 1.5 * acc
        k = small[-1] if len(small) else 0
        out = []
        for kap in (3.8, 6.0, 8.0, 10.0):
            Fm = (np.sqrt(wp) * xp ** (kap / 2))[:, None] * Psi.T
            R = np.linalg.qr(Fm, mode="r")
            X = solve_triangular(R, np.diag(np.sqrt(D)), trans="T", lower=False)
            out.append(np.linalg.norm(X, 2) ** 2)
        print("  c %-5g functions %-4d small leaks from %.1e to %.1e | kappa 3.8: %.3f  6: %.3f  8: %.3f  10: %.3f   (%.0f s)" % (c, len(lam), D[small].min() if len(small) else 0, D[small].max() if len(small) else 0, *out, time.time() - t0), flush=True)
