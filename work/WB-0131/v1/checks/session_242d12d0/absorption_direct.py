r"""Copy of smooth_edge_test.py of session 84594201 with one change by session 242d12d0 (fork 3, Claude Opus 5.5 at effort max, 1 December 2026): ||Q e_tau||^2 is evaluated directly (not interpolated), and the prediction
of the packet of the zeros, 1 - ||P e_tau||^2, is printed beside it; and the eigenvalues of D^(1/2) C_g D^(1/2) with g(tau) = tau on [a, b], 0 elsewhere.

Connes's cutoff in degree four (and two) with a smooth edge in time (main 84594201, Claude Opus 5.5 at effort max, 1 December 2026): test of claude_math_notes/connes_all_degrees_20261201/NOTE_MAIN.md.
Raw functions p w, w in the spectral subspace (> nu) of B_R p B_R, p = p_delta(u/Lambda), delta = c^(-1/2), band sharp. Kernel, coefficients and zeros from fork 3's degree_d_test.py (kernel from its residues in 80 digits).
Reported: eigenvalues in [0,1]; leakage int (1-p)|w|^2 over int p^2 |w|^2 x^kappa; mass of the theta images left of -L; Def at zeros against the packet of the zeros; control: the zeros of the dual function.
usage: smooth_edge_test.py CASE NU LAMBDA ..."""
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
        Ts = 2 * np.pi * (Lam ** 2 / N) ** (1 / d)
        gam = zall[np.abs(zall) <= Ts]
        B = min(Ts * 0.75, 40)
        tw = np.arange(-B, B, 0.05)
        SS = np.abs(t) <= L
        FT = np.exp(1j * np.outer(tw, t[SS])) @ E[SS] * h
        dens = np.einsum("ij,ji->i", FT, np.linalg.solve(G, FT.conj().T)).real

        def packet(g):
            Dd = g[:, None] - g[None, :]
            Gz = np.where(np.abs(Dd) < 1e-12, 2 * L, 2 * np.sin(L * Dd) / np.where(np.abs(Dd) < 1e-12, 1, Dd))
            dd = tw[:, None] - g[None, :]
            Uz = np.where(np.abs(dd) < 1e-9, 2 * L, 2 * np.sin(L * dd) / np.where(np.abs(dd) < 1e-9, 1, dd))
            return np.einsum("ij,ji->i", Uz, np.linalg.lstsq(Gz, Uz.T, rcond=1e-10)[0])
        dz, dr = packet(gam), packet(np.sort(-gam))
        print("%s Lam %g c %.1f delta %.3f functions %d of %.1f (largest eigenvalue - 1: %.0e, last %.3f) | leak/weight kappa 0: %.2f, 2: %.2f, 4: %.2f | T* %.1f zeros inside %d | dimension count %d against %.1f | mass left of -L: %.1e | 2L %.3f smallest defect density %.4f (%.0f s)" % (
            name, Lam, c, delta, mm, c / np.pi, lams[0] - 1, lams[-1], quo[0], quo[1], quo[2], Ts, len(gam), mm + len(gam), 2 * L * 2 * Ts / (2 * np.pi), out, 2 * L, (2 * L - dens).min(), time.time() - t0), flush=True)
        # operator form: the non-zero eigenvalues of C_phi^* D C_phi, g = |phi|^2, against those of C_phi^* P_X C_phi (packet of the zeros) and against the numbers g(gamma)
        ts = t[SS]
        Z0 = E[SS] @ np.linalg.inv(np.linalg.cholesky(G)).conj().T * np.sqrt(h)
        for cen, wid in ((zall[np.argsort(np.abs(zall))][0], 1.5), (0.0, 4.0)):
            xq, wq = np.polynomial.legendre.leggauss(400)
            tq, wq = cen + 5 * wid * xq, 5 * wid * wq
            gq = np.exp(-(tq - cen) ** 2 / (2 * wid ** 2))
            Bm = np.exp(-1j * np.outer(ts, tq)) * np.sqrt(gq * wq / (2 * np.pi))[None, :] * np.sqrt(h)
            M1 = Bm.conj().T @ Bm - (Bm.conj().T @ Z0) @ (Z0.conj().T @ Bm)
            Vz = np.exp(-1j * np.outer(ts, gam)) * np.sqrt(h)
            Qz, Rz = np.linalg.qr(Vz)
            M2 = (Bm.conj().T @ Qz) @ (Qz.conj().T @ Bm)
            e1 = np.linalg.eigvalsh((M1 + M1.conj().T) / 2)[::-1][:8]
            e2 = np.linalg.eigvalsh((M2 + M2.conj().T) / 2)[::-1][:8]
            gg = np.sort(np.exp(-(zall - cen) ** 2 / (2 * wid ** 2)))[::-1][:8]
            M3 = M1 - M2
            print("    eigenvalues, centre %.3f width %.1f: D %s | packet %s | g(gamma) %s | trace norm of the difference %.4f of %.4f" % (cen, wid, np.round(e1, 4), np.round(e2, 4), np.round(gg, 4), np.abs(np.linalg.eigvalsh((M3 + M3.conj().T) / 2)).sum(), e2.sum()), flush=True)
        # absorption: ||Q e_tau||^2 for e_tau = (2L)^(-1/2) 1_[-L,L] e^(-i tau t), at the zeros and half way between neighbours
        zs_ = np.sort(zall[np.abs(zall) < min(B - 2, 16)])
        EE = E[SS] * h

        def qf(x):
            v = np.exp(1j * x * t[SS]) @ EE
            return float((v @ np.linalg.solve(G, v.conj())).real / (2 * L))

        Vq, _ = np.linalg.qr(np.exp(-1j * np.outer(t[SS], gam)) * np.sqrt(h))

        def pf_(x):
            e = np.exp(-1j * x * t[SS]) * np.sqrt(h / (2 * L))
            return float(1 - (np.abs(Vq.conj().T @ e) ** 2).sum())
        zs_ = zs_[np.argsort(np.abs(zs_))][:10]
        print("    ||Q e_tau||^2 at zeros (packet's prediction): " + " ".join("%.3f:%.2e(%.1e)" % (z, qf(z), pf_(z)) for z in np.sort(zs_)), flush=True)
        zo = np.sort(zs_)
        print("    half way between neighbours: " + " ".join("%.2f:%.3f(%.3f)" % ((u + v) / 2, qf((u + v) / 2), pf_((u + v) / 2)) for u, v in zip(zo, zo[1:])), flush=True)
        # D^(1/2) C_g D^(1/2), g = tau on [a, b]: the non-zero eigenvalues are those of g^(1/2) kernel of D in frequency g^(1/2) (a > 0)
        pos = np.sort(zall[(zall > 0)])
        for (a_, b_) in ((pos[0] / 2, (pos[1] + pos[2]) / 2), ((pos[1] + pos[2]) / 2, (pos[4] + pos[5]) / 2)):
            if b_ > B:
                continue
            xq, wq = np.polynomial.legendre.leggauss(300)
            tq, wq = a_ + (b_ - a_) * (xq + 1) / 2, wq * (b_ - a_) / 2
            Bm = np.exp(-1j * np.outer(ts, tq)) * np.sqrt(tq * wq / (2 * np.pi))[None, :] * np.sqrt(h)
            K1 = Bm.conj().T @ Bm - (Bm.conj().T @ Z0) @ (Z0.conj().T @ Bm)
            K2 = (Bm.conj().T @ Vq) @ (Vq.conj().T @ Bm)
            print("    g = tau on [%.2f, %.2f]: eigenvalues %s | packet %s | zeros there %s" % (a_, b_, np.round(np.linalg.eigvalsh((K1 + K1.conj().T) / 2)[::-1][:6], 3), np.round(np.linalg.eigvalsh((K2 + K2.conj().T) / 2)[::-1][:6], 3), np.round(pos[(pos > a_) & (pos < b_)], 3)), flush=True)
        zz = zall[np.argsort(np.abs(zall))]
        for g0 in (zz[0], zz[1], zz[2], zz[3]):
            if abs(g0) > B - 4:
                continue
            r = []
            for w in (0.3, 1.0, 2.0):
                gs = np.exp(-(tw - g0) ** 2 / (2 * w ** 2))
                I = lambda x: (gs * x).sum() * 0.05 / (2 * np.pi)
                r.append("w %.1f Def %.4f packet %.4f (%+.4f) dual %.4f" % (w, I(2 * L - dens), I(dz), I(2 * L - dens) - I(dz), I(dr)))
            print("    at %+.3f: %s" % (g0, " | ".join(r)), flush=True)


if __name__ == "__main__":
    run(sys.argv[1], float(sys.argv[2]), [float(x) for x in sys.argv[3:]])
