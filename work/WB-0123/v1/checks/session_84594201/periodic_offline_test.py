r"""Test of Theorem 12.1 and Corollary 12.2 of CONNES.1 where the zeros off the line are known exactly (main 84594201, Claude Opus 5.5 at effort max, 1 December 2026).
omega = imprimitive character modulo 6 induced by chi_{-3}: L(s, omega) = (1 + 2^(-s)) L(s, chi_{-3}); zeros of the first factor at i pi (2k+1)/log 2, on Re s = 0.
The theorem: the defect at such an ordinate tends to the harmonic measure of half-width 1/2; the image is asymptotically orthogonal to the window vectors exp(-(t+L)/2 - i gamma t).
Program: the theta images from their definition (as in cutoff_numeric.py of this session), test function h(t) = w/sqrt(2 pi) exp(-w^2 t^2/2) cos(tau0 t); Def = 2 L h(0) - Tr(Q V(h)).
Compared with the packet of all zeros |Im rho| <= 2 pi Lam^2/6 (window vectors exp(conj(z) t), z = rho - 1/2), the same with the off-line zeros moved to the line, and without them; and with the limit."""
import sys

import mpmath as mp
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
Q, PAR = 6, -1
OM = np.array([0, 1, 0, 0, 0, -1.0])


def gl(n):
    return np.polynomial.legendre.leggauss(n)


def images(Lam, a=4.0, dens=3.0):
    q, par = Q, PAR
    W = Lam / q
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
    o = np.argsort(-ev)
    ev, U = ev[o], U[:, o]
    N = int(np.floor(4 * Lam * Lam / q + 1e-9))
    cnt = (N + 1) // 2
    lam, Us = ev[:cnt], U[:, :cnt]
    C = (sw[:, None] * Us) / lam[None, :]

    def psi(u):
        return kern(u, x) @ C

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
    vals = np.stack([psi((cx + 1) * (edges[p + 1] - edges[p]) / 2 + edges[p]) for p in range(P)])
    Tn = np.cos(np.arange(deg)[:, None] * np.arccos(cx)[None, :])
    coef = np.einsum("kd,pdc->pkc", Tn, vals) * 2 / deg
    coef[:, 0] /= 2

    def fast(u):
        p = np.minimum((u / Lam * P).astype(int), P - 1)
        z = np.clip(2 * (u - edges[p]) / (edges[p + 1] - edges[p]) - 1, -1, 1)
        B = np.cos(np.arange(deg)[None, :] * np.arccos(z)[:, None])
        return np.einsum("nk,nkc->nc", B, coef[p])

    E = np.zeros((len(T), cnt))
    for n in range(1, int(np.floor(Lam / et.min())) + 2):
        c = OM[n % q]
        if c == 0:
            continue
        idx = np.nonzero(n * et < Lam)[0]
        for b in range(0, len(idx), 4000):
            jj = idx[b:b + 4000]
            E[jj] += c * fast(n * et[jj])
    E *= np.exp(T / 2)[:, None]
    M = np.sqrt(WT)[:, None] * E
    Qz, _ = np.linalg.qr(M)
    return L, T, WT, Qz, cnt, lam[-1]


def zeros3(Tm):
    """ordinates of L(s, chi_{-3}) up to Tm by sign changes"""
    mp.mp.dps = 18

    def Z(t):
        s = mp.mpc(0.5, t)
        g = (mp.mpf(3) / mp.pi) ** ((s + 1) / 2) * mp.gamma((s + 1) / 2)
        return float(mp.re(g * mp.dirichlet(s, [0, 1, -1])) / abs(g))

    ts = np.arange(0.5, Tm, 0.08)
    v = [Z(t) for t in ts]
    out = []
    for i in range(len(ts) - 1):
        if v[i] * v[i + 1] < 0:
            lo, hi, fl = ts[i], ts[i + 1], v[i]
            for _ in range(36):
                m = (lo + hi) / 2
                fm = Z(m)
                if fm * fl > 0:
                    lo, fl = m, fm
                else:
                    hi = m
            out.append((lo + hi) / 2)
    return np.array(out)


def packet(zs, L, tau0, w):
    n = int(300 + 3 * L * max(abs(z.imag) for z in zs))
    y, v = gl(n)
    t, v = y * L, v * L
    cols = []
    for z in zs:
        c = np.exp(np.conj(z) * t)
        cols.append(c / np.sqrt(np.sum(v * np.abs(c) ** 2)) * np.sqrt(v))
    B, S, _ = np.linalg.svd(np.stack(cols, axis=1), full_matrices=False)
    B = B[:, S > 1e-9 * S[0]]
    h = lambda d: w / np.sqrt(2 * np.pi) * np.exp(-w * w * d * d / 2) * np.cos(tau0 * d)
    H = h(t[:, None] - t[None, :]) * np.sqrt(v)[:, None] * np.sqrt(v)[None, :]
    return float(np.real(np.sum(B.conj() * (H @ B))))


def limit(on, off, tau0, w):
    s = sum(np.exp(-(g - tau0) ** 2 / (2 * w * w)) + np.exp(-(g + tau0) ** 2 / (2 * w * w)) for g in on)
    x, v = gl(4000)
    tau, v = tau0 + x * 14 * w, v * 14 * w
    f = np.exp(-(tau - tau0) ** 2 / (2 * w * w))
    for g in off:
        for sg in (1, -1):
            s += np.sum(v * f * 0.5 / np.pi / ((tau - sg * g) ** 2 + 0.25))
    return float(s)


if __name__ == "__main__":
    Lams = [float(x) for x in sys.argv[1:]]
    allon = zeros3(2 * np.pi * max(Lams) ** 2 / Q + 1)
    alloff = np.array([np.pi * (2 * k + 1) / np.log(2) for k in range(400)])
    print("zeros of L(s, chi_-3):", len(allon), "up to", round(allon[-1], 3), "main term", round(allon[-1] / 2 / np.pi * np.log(3 * allon[-1] / 2 / np.pi / np.e), 2), "; first", allon[:3].round(4))
    for Lam in Lams:
        L, T, WT, Qz, cnt, lo = images(Lam)
        Tm = 2 * np.pi * Lam ** 2 / Q
        on, off = allon[allon <= Tm], alloff[alloff <= Tm]
        zs_on = [1j * s * g for g in on for s in (1, -1)]
        zs_off = [-0.5 + 1j * s * g for g in off for s in (1, -1)]
        zs_line = [1j * s * g for g in off for s in (1, -1)]
        print("Lam=%g rank=%d lowest eigenvalue %.3f nodes %d; zeros on the line %d, on Re s = 0: %d" % (Lam, cnt, lo, len(T), 2 * len(on), 2 * len(off)), flush=True)
        for tau0 in (alloff[0], alloff[1]):
            for w in (0.4, 0.8, 1.6):
                h0 = w / np.sqrt(2 * np.pi)
                tr, sq = 0.0, np.sqrt(WT)
                for b in range(0, len(T), 1500):
                    d = T[b:b + 1500, None] - T[None, :]
                    Hb = h0 * np.exp(-w * w * d * d / 2) * np.cos(tau0 * d) * sq[b:b + 1500, None] * sq[None, :]
                    tr += np.sum(Qz[b:b + 1500] * (Hb @ Qz))
                print("  tau0=%.4f w=%.1f  Def %.4f  packet %.4f  on the line %.4f  none %.4f  limit %.4f" % (
                    tau0, w, 2 * L * h0 - tr, packet(zs_on + zs_off, L, tau0, w), packet(zs_on + zs_line, L, tau0, w), packet(zs_on, L, tau0, w), limit(allon, alloff, tau0, w)), flush=True)
