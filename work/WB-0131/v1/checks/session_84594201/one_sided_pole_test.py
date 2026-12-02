r"""A datum with a pole on one side only (main 84594201, Claude Opus 5.5 at effort max, 1 December 2026), for Definition 1.1 and Theorem 1.2 of 'Connes's cutoff for L-functions of degree at most three' (fork 3, sha 9e943b4a).
omega = principal character modulo 5: f(s) = (1 - 5^(-s)) zeta(s) has a pole at 1; its dual f~(s) = 5^(-1/2) (5^(1-s) - 1) zeta(s) has none; xi(s) = 5^(s/2) Gamma_R(s) f(s) has a pole at 1 and none at 0.
Zeros of xi: the zeta zeros and 2 pi i k/log 5, k != 0 (Re s = 0). The text imposes both constraints (I psi = 0 and I K W psi = 0, i.e. psi(0) = 0) if xi has poles. With both, the closure at the lower endpoint loses one more
dimension, and the limit has the harmonic measure of the point s = 0 (half-width 1/2, centre 0) besides. With the one constraint that belongs to the non-zero residue it should be the sum over the zeros.
Def at tau0 = 0 with both, with I psi = 0 alone; packets without and with the window vector of s = 0."""
import sys

import mpmath as mp
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
Q = 5
OM = np.array([0, 1, 1, 1, 1.0])


def gl(n):
    return np.polynomial.legendre.leggauss(n)


def images(Lam, a=4.0, dens=3.0):
    W = Lam / Q
    m = int(60 + 6 * Lam * W * 2)
    x, w = gl(m)
    x = (x + 1) * Lam / 2
    w = w * Lam / 2

    def s(d):
        return 2 * W * np.sinc(2 * W * d)

    def kern(u, v):
        return s(u[:, None] - v[None, :]) + s(u[:, None] + v[None, :])

    sw = np.sqrt(w)
    A = sw[:, None] * kern(x, x) * sw[None, :]
    ev, U = np.linalg.eigh((A + A.T) / 2)
    o = np.argsort(-ev)
    ev, U = ev[o], U[:, o]
    cnt = int((ev > 0.5).sum())
    lam, Us = ev[:cnt], U[:, :cnt]
    C = (sw[:, None] * Us) / lam[None, :]

    def psi(u):
        return kern(u, x) @ C

    Ival = w @ psi(x)                       # I psi = int_0^Lam psi
    at0 = psi(np.array([0.0]))[0]           # I K W psi = psi(0)/2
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
        c = OM[n % Q]
        if c == 0:
            continue
        idx = np.nonzero(n * et < Lam)[0]
        for b in range(0, len(idx), 4000):
            jj = idx[b:b + 4000]
            E[jj] += c * fast(n * et[jj])
    E *= np.exp(T / 2)[:, None]             # the polar term is zero on the constrained space
    return L, T, WT, E, Ival, at0, cnt, lam[-1]


def null(rows):
    A = np.atleast_2d(np.array(rows))
    u, s, vt = np.linalg.svd(A)
    return vt[len(s):].T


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


def limit(on, off, w):
    s = sum(2 * np.exp(-g ** 2 / (2 * w * w)) for g in on)
    x, v = gl(6000)
    tau, v = x * 14 * w, v * 14 * w
    f = np.exp(-tau ** 2 / (2 * w * w))
    for g in off:
        s += np.sum(v * f * 0.5 / np.pi / ((tau - g) ** 2 + 0.25))
    return float(s)


if __name__ == "__main__":
    Lams = [float(x) for x in sys.argv[1:]]
    mp.mp.dps = 15
    Tmax = 2 * np.pi * max(Lams) ** 2 / Q
    on_all = []
    k = 1
    while True:
        g = float(mp.im(mp.zetazero(k)))
        if g > Tmax:
            break
        on_all.append(g)
        k += 1
    on_all = np.array(on_all)
    d5 = 2 * np.pi / np.log(5)
    off_all = np.array([s * d5 * k for k in range(1, 400) for s in (1, -1)])
    for Lam in Lams:
        L, T, WT, E, Ival, at0, cnt, lo = images(Lam)
        Tm = 2 * np.pi * Lam ** 2 / Q
        on = on_all[on_all <= Tm]
        off = off_all[np.abs(off_all) <= Tm]
        zs = [1j * s * g for g in on for s in (1, -1)] + [-0.5 + 1j * g for g in off]
        print("Lam=%g selected %d, lowest eigenvalue %.3f, nodes %d; zeta zeros %d, zeros on Re s = 0: %d" % (Lam, cnt, lo, len(T), 2 * len(on), len(off)), flush=True)
        sq = np.sqrt(WT)
        for name, rows in (("I psi = 0 alone", [Ival]), ("both constraints", [Ival, at0])):
            Qz, _ = np.linalg.qr(sq[:, None] * (E @ null(rows)))
            mass = np.sum((sq[:, None] * (E @ null(rows)))[T < -L] ** 2) / np.sum((sq[:, None] * (E @ null(rows))) ** 2)
            for w in (0.3, 0.6, 1.2):
                h0 = w / np.sqrt(2 * np.pi)
                tr = 0.0
                for b in range(0, len(T), 1500):
                    d = T[b:b + 1500, None] - T[None, :]
                    Hb = h0 * np.exp(-w * w * d * d / 2) * sq[b:b + 1500, None] * sq[None, :]
                    tr += np.sum(Qz[b:b + 1500] * (Hb @ Qz))
                print("  %-17s w=%.1f  Def %.4f | packet without s=0: %.4f, with: %.4f | limit without: %.4f, with: %.4f | mass below -L %.1e" % (
                    name, w, 2 * L * h0 - tr, packet(zs, L, 0.0, w), packet(zs + [-0.5 + 0j], L, 0.0, w), limit(on_all, off_all, w), limit(on_all, np.append(off_all, 0.0), w), mass), flush=True)
