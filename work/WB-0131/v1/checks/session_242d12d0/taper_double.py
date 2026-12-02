r"""SPLITTING AT A DOUBLE ZERO (made by make_taper_double.py from taper_direct.py, fork 3, 1 December 2026). f = L(s, chi_-4)^2; windows bump and cos^2; the compression to the first two eigenfunctions against gamma -+ mu/Lw (Theorem 1.9, text 534158ffaa2f)."""
import importlib.util
import sys
import time

import numpy as np
from scipy.linalg import solve_triangular

sys.stdout.reconfigure(encoding="utf-8")
S = importlib.util.spec_from_file_location("ddt", "degree_d_test.py")
ddt = importlib.util.module_from_spec(S)
S.loader.exec_module(ddt)
CASES = dict(ddt.CASES)
CASES["d4"] = [(-3, 0.5), (-4, 0.3), (5, -0.8), (-3, -1.3)]
CASES["d5"] = [(-3, 0.5), (-4, 0.3), (5, -0.8), (-3, -1.3), (5, 0.2)]
ddt.CH[1] = [1]
CASES["d4pole"] = [(1, 0.0), (5, 0.7), (-3, -0.4), (-4, 1.1)]      # zeta(s) times three shifted L-functions: poles at 0 and 1
CASES["d2pole"] = [(1, 0.0), (5, 0.7)]
CASES["d2double"] = [(-4, 0.0), (-4, 0.0)]        # L(s, chi_-4)^2: every zero double (the kernel needs simple poles: not usable)
CASES["d2near"] = [(-4, 1e-4), (-4, -1e-4)]     # L(s + i eps, chi_-4) L(s - i eps, chi_-4), eps = 1e-4: zeros in pairs 2e-4 apart
CASES["d4even"] = [(5, 0.5), (8, -0.2), (5, -0.6), (8, 0.9)]


def step(x):
    """smooth, 0 for x <= 0, 1 for x >= 1"""
    x = np.clip(x, 1e-9, 1 - 1e-9)
    a, b = np.exp(-1 / x), np.exp(-1 / (1 - x))
    return a / (a + b)


def run(name, nu, Lams):
    case = CASES[name]
    d = len(case)
    N = int(np.prod([abs(D) for D, _ in case]))
    cmax = 2 * np.pi * d * (max(Lams) ** 2 / N) ** (1 / d)
    t0 = time.time()
    ker, tail = ddt.kernel(case, cmax * 1.02)
    print("case", name, case, "d", d, "N", N, "nu", nu, "| kernel to z = %.1f (%.0f s), modulus on the last 8 units %.4f to %.4f" % (cmax, time.time() - t0, np.abs(tail).min(), np.abs(tail).max()), flush=True)
    pad = 0.8
    M = int(max(Lams) ** 2 * np.exp(pad)) + 10
    a = ddt.coeffs(case, M)
    Tmax = 2 * np.pi * (max(Lams) ** 2 / N) ** (1 / d) + 4
    zs = {D: ddt.zeros_char(D, Tmax + 3) for D in {D for D, _ in case}}
    zall = np.sort(np.concatenate([np.concatenate([zs[D] - r, -zs[D] - r]) for D, r in case]))
    print("   coefficients to", M, "| zeros", len(zall), "first", np.round(zall[np.argsort(np.abs(zall))][:6], 3), "(%.0f s)" % (time.time() - t0), flush=True)
    for Lam in Lams:
        t0 = time.time()
        c = 2 * np.pi * d * (Lam ** 2 / N) ** (1 / d)
        delta = c ** -0.5
        L = np.log(Lam)
        p = lambda x: step((1 - np.asarray(x) ** d) / delta)          # 1 for u <= (1 - delta) Lam, 0 for u >= Lam
        Nn = int(c / np.pi * 1.6) + 200
        xg, wg = np.polynomial.legendre.leggauss(Nn)
        xg, wg = (xg + 1) / 2, wg / 2
        x2, w2 = xg ** 2, 2 * xg * wg
        F0 = np.sqrt(c) * np.sqrt(w2)[:, None] * ker(c * np.outer(x2, x2)) * np.sqrt(w2)[None, :]
        F = F0 * np.sqrt(p(x2))[None, :]
        U, sg, Vh = np.linalg.svd(F)
        lam = sg ** 2
        sel = lam > nu
        sg, U, lams = sg[sel], U[:, sel], lam[sel]
        mm = len(sg)
        Gl = U / np.sqrt(w2)[:, None]

        def wfun(x):
            return (np.sqrt(c) * ker(c * np.outer(x, x2)).conj() * w2[None, :]) @ Gl / sg[None, :]     # int p |w|^2 = 1
        Wn = wfun(x2)
        D = np.clip(1 - lams, 1e-15, None) / lams                                                     # int (1-p)|w|^2
        quo = []
        for kap in (0.0, 2.0, 4.0):
            R = np.linalg.qr((np.sqrt(w2) * p(x2) * x2 ** (kap / 2))[:, None] * Wn, mode="r")
            X = solve_triangular(R.conj().T, np.diag(np.sqrt(D)).astype(complex), lower=True)
            quo.append(np.linalg.norm(X, 2) ** 2)
        nf = 24000
        xf = np.arange(nf + 1) / nf
        pf = np.zeros((nf + 1, mm), dtype=complex)
        for i in range(1, nf + 1, 2000):
            idx = np.arange(i, min(i + 2000, nf + 1))
            pf[idx] = wfun(xf[idx]) * p(xf[idx])[:, None] / np.sqrt(d * Lam * xf[idx][:, None] ** (d - 1))
        pf[0] = pf[1]
        h = 1 / 600.0
        t = np.arange(-L - pad, L, h) + h / 2
        uu = np.exp(t)
        E = np.zeros((len(t), mm), dtype=complex)
        nm = np.minimum((Lam / uu).astype(int), M)
        for i in range(len(t)):
            n = np.arange(1, nm[i] + 1)
            if not len(n):
                continue
            x = (n * uu[i] / Lam) ** (1 / d) * nf
            k = np.minimum(x.astype(int), nf - 1)
            fr = x - k
            an = a[1:nm[i] + 1]
            nz = an != 0
            E[i] = np.exp(t[i] / 2) * ((an[nz] * (1 - fr[nz])) @ pf[k[nz]] + (an[nz] * fr[nz]) @ pf[k[nz] + 1])
        if any(D == 1 for D, _ in case):                       # constraints: I psi = 0 and I K w = 0
            r1 = (w2 * p(x2) * x2 ** ((d - 1) / 2)) @ Wn
            r2 = ((w2 * x2 ** ((d - 1) / 2)) @ Gl) / sg
            u_, s_, vt_ = np.linalg.svd(np.array([r1 / np.linalg.norm(r1), r2 / np.linalg.norm(r2)]))
            NS = vt_[2:].conj().T
            E = E @ NS
            mm = E.shape[1]
            print("   two constraints imposed (singular values %.3f %.3f)" % tuple(s_))
        G = E.conj().T @ E * h
        out = float((np.abs(E[t < -L]) ** 2).sum() / (np.abs(E) ** 2).sum())
        Zf = E @ np.linalg.inv(np.linalg.cholesky(G)).conj().T * np.sqrt(h)      # orthonormal columns on the whole grid
        print("%s Lam %g L %.3f c %.1f delta %.3f functions %d of %.1f | left of -L %.1e" % (name, Lam, L, c, delta, mm, c / np.pi, out), flush=True)
        order = zall[np.argsort(np.abs(zall))]
        for cen, sig in JOBS(order):
            for rho in (0.3, 0.6):
                Lw = L - rho
                u = np.clip(t / Lw, -1, 1)
                ins = np.abs(t) < Lw
                for wname in ('bump', 'cos^2'):
                    if wname == 'bump':
                        uu_ = np.where(ins, u, 0.0)
                        w = np.where(ins, np.exp(1 - 1 / np.clip(1 - uu_ ** 2, 1e-300, None)), 0)
                        dw = np.where(ins, w * (-2 * uu_ / np.clip(1 - uu_ ** 2, 1e-300, None) ** 2) / Lw, 0)
                        wx = lambda x_: np.exp(1 - 1 / (1 - x_ ** 2))
                    else:
                        w = np.where(ins, np.cos(np.pi * u / 2) ** 2, 0)
                        dw = np.where(ins, -np.pi / Lw * np.cos(np.pi * u / 2) * np.sin(np.pi * u / 2), 0)
                        wx = lambda x_: np.cos(np.pi * x_ / 2) ** 2
                    xq_, wq_ = np.polynomial.legendre.leggauss(400)
                    Mk = [float(np.sum(wq_ * wx(xq_) ** 2 * xq_ ** k)) for k in range(3)]
                    mu_ = Mk[0] / 2 / np.sqrt(Mk[0] * Mk[2] - Mk[1] ** 2)
                    x, v = np.polynomial.legendre.leggauss(300)
                    tq, wq = cen + 7 * sig * x, 7 * sig * v
                    phi = np.exp(-(tq - cen) ** 2 / (2 * sig ** 2))
                    F_ = np.exp(-1j * np.outer(t, tq)) * np.sqrt(h * wq / (2 * np.pi))[None, :]
                    FZ = F_.conj().T @ Zf
                    core = np.eye(len(tq)) - FZ @ FZ.conj().T
                    Y = phi[:, None] * (F_.conj().T * w[None, :])
                    e, Uu = np.linalg.eigh((core + core.conj().T) / 2)
                    rt = (Uu * np.sqrt(np.clip(e, 0, None))) @ Uu.conj().T
                    la, R_ = np.linalg.eigh(rt @ (Y @ Y.conj().T) @ rt)
                    la, R_ = la[::-1], R_[:, ::-1]
                    print("    phi centred at %.3f, sigma %.2f, window %s on |t| < L - %.1f (mu/Lw = %.4f): eigenvalues of D %s" % (cen, sig, wname, rho, mu_ / Lw, " ".join("%.1e" % q for q in la[:8])))
                    near = order[np.argsort(np.abs(order - cen))]
                    for M_ in (1, 2, 3, 4):
                        pp = rt @ R_[:, :M_] / np.sqrt(la[:M_])
                        V_ = F_ @ (phi[:, None] * pp)
                        dV = F_ @ ((-1j * tq * phi)[:, None] * pp)
                        vv, dv = w[:, None] * V_, dw[:, None] * V_ + w[:, None] * dV
                        Gg = vv.conj().T @ vv
                        Aa = vv.conj().T @ (1j * dv)
                        g_, X_ = np.linalg.eigh((Gg + Gg.conj().T) / 2)
                        X_ = X_ / np.sqrt(g_)
                        ev = np.linalg.eigvalsh(X_.conj().T @ ((Aa + Aa.conj().T) / 2) @ X_)
                        tg = np.sort(near[:M_])
                        print("      M %d: %s | zeros %s | differences %s" % (M_, " ".join("%.5f" % q for q in ev), " ".join("%.5f" % q for q in tg), " ".join("%+.1e" % q for q in ev - tg)), flush=True)


def JOBS(order):
    u_ = np.unique(np.round(order, 2))
    g0 = u_[np.argmin(np.abs(u_))]
    gap = np.sort(np.abs(u_ - g0))[1]
    return [(g0, gap / 3.5)]


if __name__ == "__main__":
    run(sys.argv[1], float(sys.argv[2]), [float(x) for x in sys.argv[3:]])
