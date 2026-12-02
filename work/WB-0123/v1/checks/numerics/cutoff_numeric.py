"""Numerical check of Theorem 1.1 of "The prolate trace formula over Q ..." (CONNES_AFTER_RH, 25 Nov 2026): for a primitive Dirichlet character chi mod q,
2 log(Lam) h(0) - Tr(Q_Lam V(h))  ->  sum over the zeros of the harmonic averages of H; with GRH (a theorem) the sum over gamma of H(i gamma).
Written by Claude Opus 5.5 at effort max (main, session 84594201), 1 December 2026, from the definitions in the paper's introduction only; no program of the run was read.

Raw space: functions on (0, Lam) of the parity of chi, norm^2 = integral over (0, Lam) (the half-line norm). The concentration kernel on [-Lam, Lam] with band [-Lam/q, Lam/q]:
sin(2 pi (Lam/q)(x-y)) / (pi (x-y)); on the parity subspace, in half-line form, k(x,y) = s(x-y) +- s(x+y).
Selection: prolate index n <= floor(4 Lam^2 / q), of the parity (index 0 even, 1 odd, ...): the first floor(N/2)+1 even ones or the first floor((N+1)/2) odd ones, N = floor(4 Lam^2/q).
E psi(t) = e^(t/2) sum chi(n) psi(n e^t) - [chi=1] I psi e^(-t/2); principal: restrict to I psi = psi(0) = 0.
Tr(Q V(h)) = sum over an orthonormal basis of the image of the double integral of h(t-s) z(t) z(s)."""
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")


def gl(n):
    return np.polynomial.legendre.leggauss(n)


def characters(name):
    if name == "1":
        return 1, 1, lambda n: np.ones_like(n, dtype=float)
    if name == "-4":
        t = np.array([0, 1, 0, -1.0])
        return 4, -1, lambda n: t[n % 4]
    if name == "-3":
        t = np.array([0, 1, -1.0])
        return 3, -1, lambda n: t[n % 3]
    if name == "5":
        t = np.array([0, 1, -1, -1, 1.0])
        return 5, 1, lambda n: t[n % 5]
    if name == "8":
        t = np.array([0, 1, 0, -1, 0, -1, 0, 1.0])
        return 8, 1, lambda n: t[n % 8]
    raise SystemExit(name)


def run(name, Lam, sigmas, a=4.0, dens=3.0):
    q, par, chi = characters(name)
    W = Lam / q
    # quadrature on (0, Lam)
    m = int(60 + 6 * Lam * W * 2)
    x, w = gl(m)
    x = (x + 1) * Lam / 2
    w = w * Lam / 2

    def s(d):
        return 2 * W * np.sinc(2 * W * d)

    def kern(u, v):
        return s(u[:, None] - v[None, :]) + par * s(u[:, None] + v[None, :])

    sw = np.sqrt(w)
    A = sw[:, None] * kern(x, x) * sw[None, :]
    ev, U = np.linalg.eigh((A + A.T) / 2)
    order = np.argsort(-ev)
    ev, U = ev[order], U[:, order]
    N = int(np.floor(4 * Lam * Lam / q + 1e-9))
    cnt = N // 2 + 1 if par == 1 else (N + 1) // 2
    lam = ev[:cnt]
    Us = U[:, :cnt]
    # values of psi at arbitrary points by Nystroem: psi(u) = (1/lam) sum_j w_j k(u, x_j) psi(x_j), psi(x_j) = U_j / sqrt(w_j)
    C = (sw[:, None] * Us) / lam[None, :]

    def psi(u):
        return kern(u, x) @ C

    L = np.log(Lam)
    # break points t = log(Lam / n), down to -L - a
    nmax = int(np.floor(Lam * np.exp(L + a)))
    br = np.log(Lam / np.arange(1, nmax + 2))
    br = np.concatenate([br, [-L - a]])
    br = br[br >= -L - a - 1e-12]
    br = np.unique(np.round(br, 14))[::-1]
    T, WT, KN = [], [], []
    for k in range(len(br) - 1):
        hi, lo = br[k], br[k + 1]
        if hi - lo < 1e-13:
            continue
        nd = int(np.ceil(4 + dens * 2 * W * Lam * min(1.0, (hi - lo)) * 1.2))
        y, v = gl(nd)
        T.append((y + 1) * (hi - lo) / 2 + lo)
        WT.append(v * (hi - lo) / 2)
    T = np.concatenate(T)
    WT = np.concatenate(WT)
    # theta sums: for each n, the t with n e^t < Lam
    Eimg = np.zeros((len(T), cnt))
    et = np.exp(T)
    I = (w[None, :] @ (Us / sw[:, None]))[0]
    # a fine table of psi on (0, Lam) for speed: piecewise Chebyshev is replaced by direct evaluation in blocks
    nmaxt = int(np.floor(Lam / et.min())) + 1
    # dense interpolation grid (cubic is not enough; use barycentric on Gauss-Legendre panels)
    P = int(np.ceil(4 * W * Lam)) + 4
    deg = 24
    cx = np.cos(np.pi * (np.arange(deg) + 0.5) / deg)
    edges = np.linspace(0, Lam, P + 1)
    vals = np.zeros((P, deg, cnt))
    for p in range(P):
        u = (cx + 1) * (edges[p + 1] - edges[p]) / 2 + edges[p]
        vals[p] = psi(u)
    Tn = np.cos(np.arange(deg)[:, None] * np.arccos(cx)[None, :])
    coef = np.einsum("kd,pdc->pkc", Tn, vals) * 2 / deg
    coef[:, 0] /= 2

    def psifast(u):
        p = np.minimum((u / Lam * P).astype(int), P - 1)
        z = 2 * (u - edges[p]) / (edges[p + 1] - edges[p]) - 1
        z = np.clip(z, -1, 1)
        th = np.arccos(z)
        B = np.cos(np.arange(deg)[None, :] * th[:, None])
        return np.einsum("nk,nkc->nc", B, coef[p])

    for n in range(1, nmaxt + 1):
        c = chi(np.array([n]))[0]
        if c == 0:
            continue
        idx = np.nonzero(n * et < Lam)[0]
        if len(idx) == 0:
            break
        for b in range(0, len(idx), 4000):
            jj = idx[b:b + 4000]
            Eimg[jj] += c * psifast(n * et[jj])
    Eimg *= np.exp(T / 2)[:, None]
    psi0 = psi(np.array([0.0]))[0]
    if name == "1":
        Eimg -= np.exp(-T / 2)[:, None] * I[None, :]
        cons = np.vstack([I, psi0])
        _, _, Vt = np.linalg.svd(cons)
        Eimg = Eimg @ Vt[2:].T
    M = np.sqrt(WT)[:, None] * Eimg
    G = M.T @ M
    ge = np.linalg.eigvalsh(G)
    Qz, _ = np.linalg.qr(M)
    Sin = T >= -L
    out = []
    for sg in sigmas:
        tr = 0.0
        # trace of Q V(h): sum_ab h(t_a - t_b) sqrt(w_a w_b) (Qz Qz^T)_ab, in blocks
        H0 = 0.0
        sqw = np.sqrt(WT)
        for b in range(0, len(T), 1500):
            Hb = np.exp(-(T[b:b + 1500, None] - T[None, :]) ** 2 / (2 * sg * sg)) * sqw[b:b + 1500, None] * sqw[None, :]
            tr += np.sum(Qz[b:b + 1500] * (Hb @ Qz))
        out.append(2 * L - tr)
    outside = np.sum(Qz[~Sin] ** 2)
    return cnt, lam[-1], ge[0], outside, len(T), out


GAM = {"1": [14.134725141734693790, 21.022039638771554993, 25.010857580145688763, 30.424876125859513210, 32.935061587739189691, 37.586178158825671257, 40.918719012147495187, 43.327073280914999519, 48.005150881167159727, 49.773832477672302181, 52.970321477714460644, 56.446247697063394804, 59.347044002602353079, 60.831778524609809844, 65.112544048081606660, 67.079810529494173714, 69.546401711173979252, 72.067157674481907582, 75.704690699083933168, 77.144840068874805372],
       "-4": [6.020948904697596655, 10.243770304166555, 12.988098012312422507, 16.342607104587222194, 18.291993196123534838, 21.450611343983460497, 23.278376520459451, 25.728756425088727567, 28.359634343025328, 29.656384014593152722, 32.592186527117155, 34.199957509213146],
       "-3": [8.039737155681467, 11.24920620777294, 15.704619176721626, 18.26199749569614, 20.455770807742493, 24.059414856493451, 26.57786873577454, 28.218164506233, 30.74504026138241, 33.89738892735],
       "5": [6.64845334472771, 9.83144443288769, 11.95884562608351, 16.03382135, 17.5669943, 19.5407654, 22.22713, 24.6246]}


def zerosum(name, sg):
    g = np.array(GAM[name])
    return 2 * np.sum(sg * np.sqrt(2 * np.pi) * np.exp(-sg * sg * g * g / 2))


if __name__ == "__main__":
    name = sys.argv[1]
    sigmas = [0.25, 0.2, 0.15, 0.1]
    print("chi", name, "zero sums", [round(zerosum(name, s), 6) for s in sigmas])
    for Lam in map(float, sys.argv[2:]):
        r = run(name, Lam, sigmas)
        print(f"Lam={Lam}  rank={r[0]}  lowest selected eigenvalue={r[1]:.4f}  least Gram eigenvalue={r[2]:.3e}  mass outside window={r[3]:.4f}  nodes={r[4]}")
        print("   defect:", [round(v, 6) for v in r[5]], flush=True)
