"""Checks of the steps of the proof of the leakage inequality (fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026), on extremal and random elements of the selected space N_c.
Grid on the line with the band projection done by FFT on a long periodic interval (period X0, so that frequencies are multiples of 1/X0).
Step 1:  ||(1-P) w|| <= sqrt3 ||P (1-chi) w|| + (3 sqrt3 + 3) ||r||,  r = (1-B) chi w.
Step 2:  [chi, B] chi_a w = -(1-chi) B (chi_a w)   and   ||chi B y_out|| <= 1.1 sqrt(rho) ||y_out||."""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
src = open("leak_test.py", encoding="utf-8").read().split("\nfor par in (0, 1):")[0]
src = src.replace("max(400, int(1.2 * len(kk) * 2) + 200)", "NODES")
NODES = 2600
exec(compile(src, "leak_functions", "exec"))


def step(x):
    x = np.clip(x, 0, 1)
    f = np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-12)), 0.0)
    g = np.where(x < 1, np.exp(-1 / np.maximum(1 - x, 1e-12)), 0.0)
    return f / (f + g)


def cut(x, a, b):                     # 1 for |x| <= a, 0 for |x| >= b
    return 1 - step((np.abs(x) - a) / (b - a))


rng = np.random.default_rng(3)
for par in (0, 1):
    for c in (8, 16, 32, 48):
        xp, wp, Psi, lam, err = data(c, par)
        # grid: period X0 = 64, spacing 1/(16 c) ; band |y| <= c
        X0, h = 32.0, 1 / (16 * c)
        n = int(X0 / h)
        x = (np.arange(n) - n // 2) * h
        y = np.fft.fftfreq(n, h)
        band = np.abs(y) <= c
        B = lambda g: np.fft.ifft(np.fft.fft(np.fft.ifftshift(g)) * band)
        Bf = lambda g: np.fft.fftshift(B(g))
        # w_n on the grid: w = B psi / lam ; psi_n from the Legendre expansion by interpolation at high accuracy: use the finite Fourier transform of psi (exact band extension)
        yy = xp * c
        kern = 2 * np.cos(2 * np.pi * np.outer(x, yy)) if par == 0 else 2 * np.sin(2 * np.pi * np.outer(x, yy))
        # psi_n(y/c) has the transform mu_n psi_n: w_n(x) = (1/mu_n) int e^{2 pi i c x t} psi_n(t) dt over (-1,1)
        mu = np.array([((Psi[i] * wp) @ (2 * (np.cos if par == 0 else np.sin)(2 * np.pi * c * np.outer(xp, xp))) * Psi[i] * wp).sum() for i in range(len(lam))])
        Wn = (kern @ (Psi * wp).T) / mu[None, :]
        rho = 0.12
        chi = cut(x, rho, 2 * rho)
        chia = cut(x, rho / 4, rho / 2)
        inn = np.abs(x) <= 1
        nor = lambda g: np.sqrt((np.abs(g) ** 2).sum() * h)
        D = np.clip(1 - lam, 1e-14, None) / lam
        worst = 0
        M = (Psi * (wp * xp ** 3.8)) @ Psi.T
        s = np.sqrt(D)
        ev, U = np.linalg.eigh((lambda Z: (Z + Z.T) / 2)(s[:, None] * np.linalg.solve(M, np.diag(s))))
        ext = np.linalg.solve(M, s * U[:, -1])
        tests = [("extremal", ext)] + [("random", rng.normal(size=len(lam))) for _ in range(4)] + [("top", np.eye(len(lam))[-1]), ("second", np.eye(len(lam))[-2])]
        for lab, co in tests:
            w = Wn @ co
            r = chi * w - Bf(chi * w).real
            lhs = nor(w * (~inn))
            rhs = np.sqrt(3) * nor(inn * (1 - chi) * w) + (3 * np.sqrt(3) + 3) * nor(r)
            worst = max(worst, lhs / rhs)
            if lab == "extremal":
                wa = chia * w
                lhs2 = chi * Bf(wa).real - Bf(chi * wa).real
                e2 = nor(lhs2 + (1 - chi) * Bf(wa).real)
                yo = w * (~inn)
                print("  par %d c %-3d extremal (kappa 3.8): leak %.4g  in-mass %.4g  weight %.4g  ratio %.3f | ||P(1-chi)w|| %.4g ||r|| %.4g | step 1: %.3f <= 1 | identity of step 2: %.1e | ||chi B y_out||/||y_out|| %.3f <= %.3f" % (
                    par, c, lhs ** 2, nor(w * inn) ** 2, (np.abs(w * inn) ** 2 * np.abs(x) ** 3.8).sum() * h, lhs ** 2 / ((np.abs(w * inn) ** 2 * np.abs(x) ** 3.8).sum() * h), nor(inn * (1 - chi) * w), nor(r), lhs / rhs, e2 / nor(w), nor(chi * Bf(yo).real) / nor(yo), 1.1 * np.sqrt(rho)))
        print("     largest left/right of step 1 over the tests: %.3f" % worst, flush=True)
