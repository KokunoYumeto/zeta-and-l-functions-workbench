"""Second test of E_CONNES_1_Q (fork 3, 1 Dec 2026): the asymptotic orthogonality of Theorem 6.1 (||Q v_gamma||^2 -> 0 for the window exponential at a zero, and not at a point that is no zero),
the capture of the rest (||(1-Q) S_L f||^2 for a window exponential at a point far from the zeros), and the effect of moving the index threshold by a few functions."""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
import importlib.util
s = importlib.util.spec_from_file_location("fc", "freq_check.py")
F = importlib.util.module_from_spec(s)
s.loader.exec_module(F)


def build(name, Lam, shift=0, h=0.15, tmax_factor=14, pts=()):
    q, chi, par = F.chars(name)
    c = Lam ** 2 / q
    C = 2 * np.pi * c
    nmax = int(np.floor(4 * c + 1e-12)) + shift
    kk, V = F.prolate(C, nmax, par)
    coef = V * np.sqrt(kk + 0.5)[:, None] * np.sqrt(2.0 / Lam)
    if q == 1:
        P0 = np.zeros(len(kk))
        P0[0] = 1.0
        for j in range(1, len(kk)):
            P0[j] = -P0[j - 1] * (kk[j] - 1) / kk[j]
        M = np.vstack([Lam * coef[0, :], P0 @ coef])
        _, _, vt = np.linalg.svd(M)
        coef = coef @ vt[2:].T
    d = coef.shape[1]
    L = np.log(Lam)
    Tmax = max(tmax_factor * 2 * np.pi * c, 1500.0)
    tau = np.arange(-int(Tmax / h), int(Tmax / h) + 1) * h + 0.037
    G = np.zeros((d, d), dtype=complex)
    Y = np.zeros((len(pts), d), dtype=complex)
    need = np.abs(tau) < 75
    vs = []
    for i in range(0, len(tau), 3000):
        tb = tau[i:i + 3000]
        w = F.mellin_legendre(kk, tb) @ coef * (Lam ** (0.5 + 1j * tb) * F.Lhalf(tb, q, chi))[:, None]
        G += w.conj().T @ w * h / (2 * np.pi)
        for k, g in enumerate(pts):
            # v(t) = (2L)^(-1/2) 1_[-L,L] e^{-i g t}; v^(tau) = (2L)^(-1/2) 2 sin(L(tau-g))/(tau-g)
            vh = 2 * np.sin(L * (tb - g)) / (tb - g) / np.sqrt(2 * L)
            Y[k] += vh @ w.conj() * h / (2 * np.pi)          # <v, w_n> conj convention below
        m = need[i:i + 3000]
        if m.any():
            vs.append(w[m])
    psiL = coef.sum(axis=0)
    facts = {1: (1.0, 0.0), 3: (2 / 3, np.log(3) / 2), 4: (0.5, np.log(2)), 5: (0.8, np.log(5) / 4), 7: (6 / 7, np.log(7) / 6)}[q]
    a0 = 2 * 0.5772156649 + 2 * facts[1] + np.log(q / (2 * np.pi))
    Te = np.abs(tau).max() + h / 2
    G += Lam * np.outer(psiL.conj(), psiL) * 2 * facts[0] * ((np.log(Te) + 1) + a0) / Te / (2 * np.pi)
    out = [float((y.conj() @ np.linalg.solve(G, y)).real) for y in Y]
    W = np.vstack(vs)
    dens = np.einsum("ij,ji->i", W, np.linalg.solve(G, W.conj().T)).real
    return out, tau[need], dens, L, d, q, chi, par, c


for name, Lams in (("zeta", (3, 4, 6, 8)), ("chi5c", (6, 10, 14, 18)), ("chi-4", (4, 8, 14))):
    q, chi, par = F.chars(name)
    z = F.zeros(q, chi, par, 40.0)
    zp = z[z > 0][:3]
    mid = [(zp[0] + zp[1]) / 2, (zp[1] + zp[2]) / 2] if name != "zeta" else [5.0, (zp[0] + zp[1]) / 2]
    print("==", name, "zeros", np.round(zp, 4), "other points", np.round(mid, 4))
    for Lam in Lams:
        o, tw, dens, L, d, *_ = build(name, Lam, pts=list(zp) + list(mid))
        print("  Lam %-4g ||Q v||^2 at the zeros: %s | at the other points: %s" % (Lam, " ".join("%.2e" % x for x in o[:3]), " ".join("%.4f" % x for x in o[3:])))
print("== threshold moved (Def for sigma = 0.15 against the paper's threshold)")
for name, Lam in (("chi-4", 10), ("chi5c", 14), ("zeta", 5)):
    for sh in (-6, -4, -2, 0, 2, 4, 6):
        o, tw, dens, L, d, *_ = build(name, Lam, shift=sh)
        hh = 0.15 * np.sqrt(2 * np.pi) * np.exp(-0.15 ** 2 * tw ** 2 / 2)
        print("  %-6s Lam %-3g shift %+d functions %-3d Def %.4f" % (name, Lam, sh, d, 2 * L - (hh * dens).sum() * 0.15 / (2 * np.pi)))
