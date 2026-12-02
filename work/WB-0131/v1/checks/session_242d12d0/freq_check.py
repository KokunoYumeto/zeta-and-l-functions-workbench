"""An independent numerical check of Theorem 1.1 of E_CONNES_1_Q ("Connes's cutoff trace formula over the rationals"), in the frequency variable
(fork 3, transcript 242d12d0, Claude Opus 5.5 at effort max, 1 Dec 2026; main asked for an independent reading at 12:50 UTC, main's programs not read).

Everything from the definitions of Section 1: raw prolate functions of P_Lam B_{Lam/q} P_Lam, full indices n <= floor(4 Lam^2/q) of the parity of chi; theta images through their Mellin
transforms, (E_chi psi)^(tau) = L(1/2 + i tau, chi) (M psi)(1/2 + i tau); the Gram matrix as an integral over frequency; Q = projection on the span of the images; for the principal
character the constrained space (I psi = psi(0) = 0).  Def(h) = 2 log Lam h(0) - Tr(Q V(h)) for Gaussians h(t) = exp(-t^2/(2 sig^2)).
Comparison: Zer(h) = Tr(P_zero V(h)), P_zero = projection of L^2(-L, L) onto the span of exp(-i gamma t), |gamma| <= 2 pi Lam^2/q (found here by sign changes of the Hardy function);
and the limit, sum over the zeros of h^(gamma).
usage: python -I -B freq_check.py"""
import sys
import time

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")


def chars(name):
    if name == "zeta":
        return 1, {0: 1.0 + 0j}, 0
    if name == "chi-4":
        return 4, {1: 1 + 0j, 3: -1 + 0j}, 1
    if name == "chi-3":
        return 3, {1: 1 + 0j, 2: -1 + 0j}, 1
    if name == "chi5":                      # even quadratic
        return 5, {1: 1 + 0j, 2: -1 + 0j, 3: -1 + 0j, 4: 1 + 0j}, 0
    if name == "chi5c":                     # order four, odd: chi(2) = i
        return 5, {1: 1 + 0j, 2: 1j, 4: -1 + 0j, 3: -1j}, 1
    if name == "chi7c":                     # order three, even: chi(3) = exp(2 pi i/3)
        w = np.exp(2j * np.pi / 3)
        return 7, {1: 1 + 0j, 3: w, 2: w ** 2, 6: 1 + 0j, 4: w, 5: w ** 2}, 0
    raise ValueError(name)


B2K = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510, 43867 / 798, -174611 / 330]


def hurwitz(s, a, N):
    """zeta(s, a) by Euler-Maclaurin, vectorized in s"""
    n = np.arange(N)[None, :] + a
    out = np.exp(-s[:, None] * np.log(n)).sum(axis=1)
    x = N + a
    out += x ** (1 - s) / (s - 1) + 0.5 * x ** (-s)
    term = s * x ** (-s - 1)
    fact = 2.0
    for k in range(1, 10):
        out += B2K[k - 1] / fact * term
        term = term * (s + 2 * k - 1) * (s + 2 * k) / x ** 2
        fact *= (2 * k + 1) * (2 * k + 2)
    return out


def Lhalf(tau, q, chi):
    s = 0.5 + 1j * np.asarray(tau, dtype=float)
    out = np.zeros(s.shape, dtype=complex)
    order = np.argsort(np.abs(tau))
    blk = 400
    for i in range(0, len(s), blk):
        idx = order[i:i + blk]
        N = int(np.abs(np.asarray(tau)[idx]).max() / 3) + 25
        if q == 1:
            out[idx] = hurwitz(s[idx], 1.0, N)
        else:
            v = np.zeros(len(idx), dtype=complex)
            for a, c in chi.items():
                v += c * hurwitz(s[idx], a / q, N)
            out[idx] = q ** (-s[idx]) * v
    return out


def prolate(C, nmax, parity):
    """orthonormal (on [-1,1]) prolate functions of the parity, full index n <= nmax: rows of Legendre coefficients in the normalized basis sqrt(k+1/2) P_k"""
    K = int(1.35 * C + 160 + nmax)
    k = np.arange(parity, K, 2).astype(float)
    d = k * (k + 1) + (2 * k * (k + 1) - 1) / ((2 * k + 3) * (2 * k - 1)) * C ** 2
    e = (k[:-1] + 2) * (k[:-1] + 1) / ((2 * k[:-1] + 3) * np.sqrt((2 * k[:-1] + 1) * (2 * k[:-1] + 5))) * C ** 2
    A = np.diag(d) + np.diag(e, 1) + np.diag(e, -1)
    w, V = np.linalg.eigh(A)
    m = (nmax - parity) // 2 + 1
    return k.astype(int), V[:, :m]          # columns, increasing eigenvalue of the differential operator = increasing index


def mellin_legendre(kk, tau):
    """int_0^1 P_k(x) x^(sigma) dx, sigma = -1/2 + i tau, for k = kk[0], kk[0]+2, ...; shape (len(tau), len(kk))"""
    sg = -0.5 + 1j * tau
    out = np.empty((len(tau), len(kk)), dtype=complex)
    out[:, 0] = 1 / (sg + 1) if kk[0] == 0 else 1 / (sg + 2)
    for j in range(1, len(kk)):
        k = kk[j - 1]
        out[:, j] = out[:, j - 1] * (sg - k) / (sg + k + 3)
    return out


def zeros(q, chi, par, T):
    """ordinates of zeros with |gamma| <= T, by sign changes of the Hardy function; the phase from the functional equation is fixed numerically"""
    from math import ceil
    step = 0.02
    tau = np.arange(-T, T + step, step) + 0.0041
    L = Lhalf(tau, q, chi)
    # Hardy: Z = exp(i theta) L real, theta = Im log Gamma((1/2 + i tau + par)/2) + (tau/2) log(q/pi) + const
    z = (0.5 + par + 1j * tau) / 2

    def lgam(z):
        r = np.zeros(z.shape, dtype=complex)
        w = z.copy()
        for _ in range(12):
            r -= np.log(w)
            w = w + 1
        return r + (w - 0.5) * np.log(w) - w + 0.5 * np.log(2 * np.pi) + 1 / (12 * w) - 1 / (360 * w ** 3) + 1 / (1260 * w ** 5)
    th = lgam(z).imag + tau / 2 * np.log(q / np.pi)
    Z = np.exp(1j * th) * L
    ph = 0.5 * np.angle((Z ** 2).sum())
    Z = Z * np.exp(-1j * ph)
    assert np.abs(Z.imag).max() < 1e-6 * max(1, np.abs(Z.real).max()), np.abs(Z.imag).max()
    x = Z.real
    g = []
    i = np.where(x[:-1] * x[1:] < 0)[0]
    for j in i:
        a, b, fa = tau[j], tau[j + 1], x[j]
        g.append(a + (b - a) * x[j] / (x[j] - x[j + 1]))
    return np.array(g)


def run(name, Lams, sigs=(0.25, 0.2, 0.15, 0.1), tmax_factor=14, h=0.15):
    q, chi, par = chars(name)
    print("==", name, "q =", q, "parity", par)
    lim = None
    for Lam in Lams:
        t0 = time.time()
        c = Lam ** 2 / q
        C = 2 * np.pi * c
        nmax = int(np.floor(4 * c + 1e-12))
        kk, V = prolate(C, nmax, par)
        # functions on [-1,1] orthonormal there; positive-half-line norm on (0, Lam): psi(u) = sqrt(2/Lam) * psi0(u/Lam)
        sc = np.sqrt(2.0 / Lam)
        coef = V * np.sqrt(kk + 0.5)[:, None] * sc      # coefficients of P_k(x), x = u/Lam
        Lg = np.log(Lam)
        # constraints in the principal case: I psi = int_0^Lam psi du ; psi(0)
        if q == 1:
            P0 = np.zeros(len(kk))                      # P_k(0), k even
            P0[0] = 1.0
            for j in range(1, len(kk)):
                kj = kk[j]
                P0[j] = -P0[j - 1] * (kj - 1) / kj
            Ivec = Lam * coef[0, :]                     # int_0^1 P_k = 0 for even k > 0
            Evec = P0 @ coef
            M = np.vstack([Ivec, Evec])
            _, _, vt = np.linalg.svd(M)
            N = vt[2:].T                                # orthonormal basis of the kernel
            coef = coef @ N
        d = coef.shape[1]
        Tstar = 2 * np.pi * c
        Tmax = max(tmax_factor * Tstar, 1500.0)
        tau = np.arange(-int(Tmax / h), int(Tmax / h) + 1) * h + 0.037
        G = np.zeros((d, d), dtype=complex)
        need = np.abs(tau) < 75
        vs, ls = [], []
        blk = 3000
        for i in range(0, len(tau), blk):
            tb = tau[i:i + blk]
            v = mellin_legendre(kk, tb) @ coef * (Lam ** (0.5 + 1j * tb))[:, None]
            l = Lhalf(tb, q, chi)
            w = (v * l[:, None])
            G += w.conj().T @ w * h / (2 * np.pi)
            m = need[i:i + blk]
            if m.any():
                vs.append(w[m])
        # tail: v ~ Lam^(1/2 + i tau) psi(Lam-)/(i tau); mean square of L(1/2+i tau, chi): (phi/q)(log(q tau/2pi) + 2 gamma + 2 sum log p/(p-1))
        psiL = coef.sum(axis=0)                         # P_k(1) = 1
        facts = {1: (1.0, 0.0), 3: (2 / 3, np.log(3) / 2), 4: (0.5, np.log(2)), 5: (0.8, np.log(5) / 4), 7: (6 / 7, np.log(7) / 6)}[q]
        a0 = 2 * 0.5772156649 + 2 * facts[1] + np.log(q / (2 * np.pi))
        Te = np.abs(tau).max() + h / 2
        tail = facts[0] * ((np.log(Te) + 1) + a0) / Te  # int_Te^infty (log t + a0)/t^2 dt
        G += Lam * np.outer(psiL.conj(), psiL) * 2 * tail / (2 * np.pi)
        W = np.vstack(vs)
        tw = tau[need]
        ev = np.linalg.eigvalsh(G)
        X = np.linalg.solve(G, W.conj().T)              # G = sum conj(w_m) w_n: q(tau) = w G^{-1} w^*
        dens = np.einsum("ij,ji->i", W, X).real
        gam = zeros(q, chi, par, max(Tstar, 60.0))
        if lim is None:
            lim = {}
            gl = zeros(q, chi, par, 70.0)
            for s in sigs:
                lim[s] = (s * np.sqrt(2 * np.pi) * np.exp(-s ** 2 * gl ** 2 / 2)).sum()
        gz = gam[np.abs(gam) <= Tstar]
        # P_zero on L^2(-L, L): Gram matrix of exp(-i g t): 2 sin(L (g - g'))/(g - g')
        D = gz[:, None] - gz[None, :]
        Gz = np.where(np.abs(D) < 1e-12, 2 * Lg, 2 * np.sin(Lg * D) / np.where(np.abs(D) < 1e-12, 1, D))
        Uz = np.where(np.abs(tw[:, None] - gz[None, :]) < 1e-9, 2 * Lg, 2 * np.sin(Lg * (tw[:, None] - gz[None, :])) / np.where(np.abs(tw[:, None] - gz[None, :]) < 1e-9, 1, (tw[:, None] - gz[None, :])))
        densz = np.einsum("ij,ji->i", Uz, np.linalg.solve(Gz, Uz.T))
        row, rowz = [], []
        for s in sigs:
            hh = s * np.sqrt(2 * np.pi) * np.exp(-s ** 2 * tw ** 2 / 2)
            row.append(2 * Lg - (hh * dens).sum() * h / (2 * np.pi))
            rowz.append((hh * densz).sum() * h / (2 * np.pi))
        # local masses of the defect density over unit intervals below 60, against the zero count there
        masses = []
        for T in range(0, 60, 10):
            mm = (tw >= T) & (tw < T + 10)
            masses.append(((2 * Lg - dens[mm]).sum() * h / (2 * np.pi), int(((gam >= T) & (gam < T + 10)).sum())))
        neg = (2 * Lg - dens).min()
        print("Lam %-4g c %-6.1f functions %-4d rank ratio %.3f  eig(G) %.2e..%.2e  T* %.0f  min density of 2L - q: %.3f  (%.0f s)" % (Lam, c, d, d / (2 * c), ev[0], ev[-1], Tstar, neg, time.time() - t0))
        print("   Def ", " ".join("%8.4f" % x for x in row))
        print("   Zer ", " ".join("%8.4f" % x for x in rowz), "  Def - Zer", " ".join("%7.4f" % (a - b) for a, b in zip(row, rowz)))
        print("   lim ", " ".join("%8.4f" % lim[s] for s in sigs))
        print("   defect mass on [T, T+10) | zeros there:", "  ".join("%d: %.2f | %d" % (T, m[0], m[1]) for T, m in zip(range(0, 60, 10), masses)), flush=True)


if __name__ == "__main__":
    which = sys.argv[1:] or ["chi-4", "zeta"]
    for w in which:
        n, _, l = w.partition(":")
        run(n, [float(x) for x in l.split(",")] if l else ([4, 6, 8, 10] if n != "zeta" else [3, 4, 5]))
