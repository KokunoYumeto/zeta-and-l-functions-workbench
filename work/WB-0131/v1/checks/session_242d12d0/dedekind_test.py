"""Degree two with poles: the Dedekind zeta function of Q(i) (a(n) = r_2(n)/4, N = 4, alpha = 0), selected functions with eigenvalue > 1/2 and the two constraints I psi = psi(0) = 0.
Packet: the zeros of zeta and of L(s, chi_-4) with |gamma| <= 2 pi Lam/sqrt N = pi Lam.  Second part: a combination without an Euler product, Epstein-type: forms of discriminant -20 (class number two):
a(n) = (r_{Q1}(n) + i c r_{Q2}(n)) style combinations of the two genus characters of Q(sqrt -5) have a pole; the pole-free one is the single L-function; so for zeros off the line the combination of two newforms of one level and weight is used:
level 37, weight 2: the two newforms 37a (sign -1) and 37b (sign +1): f = f_a + theta f_b with the dual f~ = -f_a + theta f_b (theta real): N = 37, alpha = 1.
Fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026."""
import sys
import time

import numpy as np
from scipy.special import jv

sys.stdout.reconfigure(encoding="utf-8")
src = open("freq_check.py", encoding="utf-8").read().split("\nif __name__")[0]
F = {}
exec(compile(src, "freq", "exec"), F)


def r2(M):
    a = np.zeros(M + 1)
    k = int(np.sqrt(M)) + 1
    for x in range(-k, k + 1):
        for y in range(-k, k + 1):
            n = x * x + y * y
            if 0 < n <= M:
                a[n] += 0.25
    return a


def cutoff(a, alpha, N, Lam, poles, hgrid=1 / 1500.0, pad=3.0):
    c = 4 * np.pi * Lam / np.sqrt(N)
    L = np.log(Lam)
    Nn = int(c / np.pi * 1.3) + 220
    xg, wg = np.polynomial.legendre.leggauss(Nn)
    xg, wg = (xg + 1) / 2, wg / 2
    K = np.sqrt(c * np.outer(xg, xg)) * jv(alpha, c * np.outer(xg, xg))
    sw = np.sqrt(wg)
    mu, U = np.linalg.eigh(sw[:, None] * K * sw[None, :])
    lam = c * mu ** 2
    o = np.argsort(-lam)
    sel = o[lam[o] > 0.5]
    mu, U, lams = mu[sel], U[:, sel], lam[sel]
    W = U / sw[:, None]
    nf = 60001
    xf = np.linspace(0, 1, nf)
    # psi(u) = w(x)/sqrt(2 x Lam): for small x use psi = (1/mu) int sqrt(c x_k/(2 Lam)) J_alpha(c x x_k) w(x_k) dx_k  (no division by sqrt x)
    pf = np.zeros((nf, len(mu)))
    for i in range(0, nf, 4000):
        Kx = np.sqrt(c * xg / (2 * Lam))[None, :] * jv(alpha, c * np.outer(xf[i:i + 4000], xg))
        pf[i:i + 4000] = (Kx * wg[None, :]) @ W / mu[None, :]
    if poles:
        I = (pf * (2 * Lam * xf)[:, None]).sum(axis=0) / (nf - 1)          # int psi du, u = Lam x^2
        M = np.vstack([I / np.sqrt(Lam), pf[0] / np.sqrt(Lam / N)])
        _, _, vt = np.linalg.svd(M)
        pf = pf @ vt[2:].T
    t = np.arange(-L - pad, L, hgrid) + hgrid / 2
    E = np.zeros((len(t), pf.shape[1]))
    uu = np.exp(t)
    nm = np.minimum((Lam / uu).astype(int), len(a) - 1)
    for i in range(len(t)):
        n = np.arange(1, nm[i] + 1)
        if not len(n):
            continue
        x = np.sqrt(n * uu[i] / Lam) * (nf - 1)
        k = np.minimum(x.astype(int), nf - 2)
        fr = x - k
        E[i] = np.exp(t[i] / 2) * ((a[1:nm[i] + 1] * (1 - fr)) @ pf[k] + (a[1:nm[i] + 1] * fr) @ pf[k + 1])
    return t, E, L, c, lams


def packet(zs, L, tw):
    z = np.array(zs)
    sc = np.exp(-np.abs(z.real) * L)
    D = z[:, None] + z.conj()[None, :]
    G = np.where(np.abs(D) < 1e-13, 2 * L, 2 * np.sinh(D * L) / np.where(np.abs(D) < 1e-13, 1, D)) * sc[:, None] * sc[None, :]
    Ee = z.conj()[None, :] + 1j * tw[:, None]
    V = np.where(np.abs(Ee) < 1e-13, 2 * L, 2 * np.sinh(Ee * L) / np.where(np.abs(Ee) < 1e-13, 1, Ee)) * sc[None, :]
    return np.einsum("ij,ji->i", V, np.linalg.solve(G, V.conj().T)).real


def report(name, t, E, L, zs, centers, lams, c, h):
    G = E.conj().T @ E * h
    tw = np.arange(-2.0, max(centers) + 8, 0.1)
    S = np.abs(t) <= L
    FT = np.exp(1j * np.outer(tw, t[S])) @ E[S] * h
    dens = np.einsum("ij,ji->i", FT, np.linalg.solve(G.T if np.iscomplexobj(G) else G, FT.conj().T)).real
    dz = packet(zs, L, tw)
    ev = np.linalg.eigvalsh(G)
    print("%s c %.1f functions %d (last eigenvalue %.3f) eig G %.3g..%.3g smallest defect density %.4f" % (name, c, E.shape[1], lams[-1], ev[0], ev[-1], (2 * L - dens).min()), flush=True)
    for g0 in centers:
        r = []
        for w in (0.3, 1.0, 2.0):
            gs = np.exp(-(tw - g0) ** 2 / (2 * w ** 2))
            I = lambda x: (gs * x).sum() * 0.1 / (2 * np.pi)
            r.append("w %.1f Def %.4f packet %.4f (%+.4f)" % (w, I(2 * L - dens), I(dz), I(2 * L - dens) - I(dz)))
        print("    at %.3f: %s" % (g0, " | ".join(r)), flush=True)


if __name__ == "__main__":
    h = 1 / 1500.0
    a = r2(30000)
    for Lam in [float(x) for x in sys.argv[1:]] or [8.0, 14.0]:
        Ts = np.pi * Lam
        z1 = F["zeros"](1, {0: 1.0 + 0j}, 0, Ts)
        q, chi, par = F["chars"]("chi-4")
        z2 = F["zeros"](q, chi, par, Ts)
        zs = [1j * x for x in np.concatenate([z1, z2])]
        t, E, L, c, lams = cutoff(a, 0, 4, Lam, True, h)
        report("Q(i) Lam %g T* %.1f zeros %d" % (Lam, Ts, len(zs)), t, E, L, zs, [c0 for c0 in (0.0, 6.0209, 8.13, 14.1347) if c0 < Ts * 0.7], lams, c, h)
