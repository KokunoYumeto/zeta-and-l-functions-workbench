r"""Theorem 6.2 numerically for the zeta function (sharp cutoff): mu_Lambda([T, T + 5]) for T up to 1.3 T*, T* = 2 pi Lambda^2, against the number of zeros there and against 5 (log(T/2 pi))/(2 pi).
fork 3, transcript 242d12d0, Claude Opus 5.5 at effort max, 1 December 2026.   usage: windows_zeta.py LAMBDA"""
import importlib.util
import sys

import mpmath as mp
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
S = importlib.util.spec_from_file_location("az", "absorption_zeta.py")
az = importlib.util.module_from_spec(S)
S.loader.exec_module(az)
for Lam in [float(x) for x in sys.argv[1:]]:
    L, T, WT, Qz, cnt, lo = az.images(Lam)
    ins = T >= -L
    t, sq, Z = T[ins], np.sqrt(WT[ins]), Qz[ins]
    Ts = 2 * np.pi * Lam ** 2
    zs = []
    k = 1
    while True:
        g = float(mp.im(mp.zetazero(k)))
        if g > 1.35 * Ts:
            break
        zs.append(g)
        k += 1
    zs = np.array(zs)
    x, w = np.polynomial.legendre.leggauss(24)
    rows = []
    for T0 in np.arange(0, 1.3 * Ts, 5.0):
        tq, wq = T0 + 5 * (x + 1) / 2, 5 * w / 2
        e = np.exp(-1j * np.outer(t, tq)) * sq[:, None]
        q = (np.abs(Z.T @ e) ** 2).sum(0)
        rows.append((T0, float(((2 * L - q) * wq).sum() / (2 * np.pi)), int(((zs >= T0) & (zs < T0 + 5)).sum()), 5 * np.log(max(T0 + 2.5, 7) / (2 * np.pi)) / (2 * np.pi), 5 * 2 * L / (2 * np.pi)))
    print("Lambda %g L %.3f T* %.1f" % (Lam, L, Ts))
    for r in rows[:: max(1, len(rows) // 24)]:
        print("   T %6.1f mu %.3f zeros %d mean density %.3f full window %.3f" % r)
    mu = np.array([r[1] for r in rows])
    md = np.array([r[3] for r in rows])
    nz = np.array([r[2] for r in rows])
    print("   largest mu - 5 log(T/2pi)/2pi for T >= 15: %.3f | total mu to T* %.2f, zeros %d | largest |mu - zeros| over five windows %.2f" % (
        (mu - md)[3:].max(), mu[[i for i, r in enumerate(rows) if r[0] + 5 <= Ts]].sum(), nz[[i for i, r in enumerate(rows) if r[0] + 5 <= Ts]].sum(), np.abs(np.convolve(mu - nz, np.ones(5), "valid")).max()))
