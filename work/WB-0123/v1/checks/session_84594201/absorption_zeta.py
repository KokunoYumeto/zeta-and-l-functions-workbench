r"""Absorption (main 84594201, Claude Opus 5.5 at effort max, 1 December 2026): ||Q_Lambda e_tau||^2 for e_tau = (2L)^(-1/2) 1_[-L,L] exp(-i tau t), zeta function, sharp prolate cutoff with the two constraints
(I psi = 0, psi(0) = 0), theta images summed from their definition. The statement: the limit is 0 if 1/2 + i tau is a zero of xi and 1 otherwise, for every real tau, without a hypothesis.
usage: absorption_zeta.py LAMBDA ...   (conductor 1; band [-Lambda, Lambda]; selected: the even psi_n with n <= 4 Lambda^2, as in the paper)"""
import sys

import mpmath as mp
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")


def gl(n):
    return np.polynomial.legendre.leggauss(n)


def images(Lam, dens=3.0, a=3.0):
    W = Lam
    m = int(80 + 6 * Lam * W * 2)
    x, w = gl(m)
    x, w = (x + 1) * Lam / 2, w * Lam / 2

    def s(d):
        return 2 * W * np.sinc(2 * W * d)

    def kern(u, v):
        return s(u[:, None] - v[None, :]) + s(u[:, None] + v[None, :])
    sw = np.sqrt(w)
    A = sw[:, None] * kern(x, x) * sw[None, :]
    ev, U = np.linalg.eigh((A + A.T) / 2)
    o = np.argsort(-ev)
    ev, U = ev[o], U[:, o]
    cnt = int(np.floor(4 * Lam * Lam + 1e-9)) // 2 + 1      # the even psi_n, n <= 4 Lambda^2
    lam = ev[:cnt]
    C = (sw[:, None] * U[:, :cnt]) / lam[None, :]
    psi = lambda u: kern(u, x) @ C
    rows = np.array([w @ psi(x), psi(np.array([0.0]))[0]])
    rows /= np.linalg.norm(rows, axis=1)[:, None]
    NS = np.linalg.svd(rows)[2][2:].T
    L = np.log(Lam)
    nmax = int(np.floor(Lam * np.exp(L + a)))
    br = np.concatenate([np.log(Lam / np.arange(1, nmax + 2)), [-L - a, -L]])
    br = np.unique(np.round(br[br >= -L - a - 1e-12], 14))[::-1]
    T, WT = [], []
    for k in range(len(br) - 1):
        hi, lo = br[k], br[k + 1]
        if hi - lo < 1e-13:
            continue
        nd = int(np.ceil(4 + dens * 2 * W * Lam * min(1.0, hi - lo) * 1.2))
        y, v = gl(nd)
        T.append((y + 1) * (hi - lo) / 2 + lo)
        WT.append(v * (hi - lo) / 2)
    T, WT = np.concatenate(T), np.concatenate(WT)
    et = np.exp(T)
    P, deg = int(np.ceil(4 * W * Lam)) + 4, 24
    cx = np.cos(np.pi * (np.arange(deg) + 0.5) / deg)
    edges = np.linspace(0, Lam, P + 1)
    vals = np.stack([psi((cx + 1) * (edges[p + 1] - edges[p]) / 2 + edges[p]) @ NS for p in range(P)])
    Tn = np.cos(np.arange(deg)[:, None] * np.arccos(cx)[None, :])
    coef = np.einsum("kd,pdc->pkc", Tn, vals) * 2 / deg
    coef[:, 0] /= 2

    def fast(u):
        p = np.minimum((u / Lam * P).astype(int), P - 1)
        z = np.clip(2 * (u - edges[p]) / (edges[p + 1] - edges[p]) - 1, -1, 1)
        B = np.cos(np.arange(deg)[None, :] * np.arccos(z)[:, None])
        return np.einsum("nk,nkc->nc", B, coef[p])
    E = np.zeros((len(T), NS.shape[1]))
    for n in range(1, int(np.floor(Lam / et.min())) + 2):
        idx = np.nonzero(n * et < Lam)[0]
        for b in range(0, len(idx), 4000):
            jj = idx[b:b + 4000]
            E[jj] += fast(n * et[jj])
    E *= np.exp(T / 2)[:, None]
    M = np.sqrt(WT)[:, None] * E
    Qz, _ = np.linalg.qr(M)
    return L, T, WT, Qz, cnt, lam[-1]


if __name__ == "__main__":
    mp.mp.dps = 15
    zs = [float(mp.im(mp.zetazero(k))) for k in range(1, 12)]
    for Lam in [float(x) for x in sys.argv[1:]]:
        L, T, WT, Qz, cnt, lo = images(Lam)
        ins = T >= -L
        sq = np.sqrt(WT[ins])
        Zi = Qz[ins]

        def q(tau):
            e = np.exp(-1j * tau * T[ins]) * sq / np.sqrt(2 * L)
            return float(np.sum(np.abs(Zi.T @ e) ** 2))
        print("Lambda %g: selected %d (last eigenvalue %.3f), 2L = %.3f, nodes %d" % (Lam, cnt, lo, 2 * L, len(T)), flush=True)
        print("   at the zeros: " + "  ".join("%.3f: %.2e" % (z, q(z)) for z in zs), flush=True)
        mids = [0.0, 2.5, 5.0, 10.0] + [(u + v) / 2 for u, v in zip(zs, zs[1:])]
        print("   elsewhere:    " + "  ".join("%.2f: %.3f" % (m, q(m)) for m in mids), flush=True)
