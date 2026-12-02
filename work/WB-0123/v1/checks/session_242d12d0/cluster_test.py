"""Attack on Lemma 9.2 of E_CONNES_1_Q (main's "next attack": an artificial cluster of zeros in the contour step). Fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026.
Model: F a polynomial with a cluster of zeros near the real axis (inside the plateau of a), a a smooth bump, b = a/F (real zeros with the negative-time prescription).
Boundary operator after translation: K(t,s) = m(t) kappa(t-s), s in [-2L, 0], followed on the right by the projection W off the span of s^j exp(-i conj(z_k) s) (all packet zeros).
Printed: the Hilbert-Schmidt norm of K (not projected), of K W (all zeros), of K W' (only the zeros with Im z > 0 removed: the wrong half of the packet for this endpoint), and of the gap-free kernel A (contour below the packet).
Everything with 60 digits where the cluster is tight."""
import sys

import mpmath as mp
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
mp.mp.dps = 40


def step(x):                       # smooth 0 -> 1 on [0, 1]
    x = np.clip(x, 0, 1)
    with np.errstate(divide="ignore", over="ignore"):
        f = np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0.0)
        g = np.where(x < 1, np.exp(-1 / np.maximum(1 - x, 1e-300)), 0.0)
    return f / (f + g)


def bump(tau):                     # 1 on |tau| <= .75, 0 for |tau| >= 1.25
    return 1 - step((np.abs(tau) - 0.75) / 0.5)


def mcut(t):                       # 1 - p(e^t): 0 for t < log .5, 1 for t > log .9
    return step((np.exp(t) - 0.5) / 0.4)


def smooth_part(zs, u):
    """A(u) = (1/2 pi) [ integral over the transition parts of a/F e^{-i tau u} + integral over the half circle below the packet of e^{-izu}/F ]"""
    xg, wg = np.polynomial.legendre.leggauss(400)
    out = np.zeros(len(u), dtype=complex)
    for lo, hi in ((-1.25, -0.75), (0.75, 1.25)):
        x = (hi - lo) / 2 * xg + (hi + lo) / 2
        w = (hi - lo) / 2 * wg
        F = np.ones_like(x, dtype=complex)
        for z in zs:
            F *= x - z
        out += np.exp(-1j * np.outer(u, x)) @ (w * bump(x) / F)
    th = np.pi * (xg + 1) / 2                      # angle from pi to 2 pi: -.75 -> .75 below
    z = 0.75 * np.exp(1j * (np.pi + th))
    dz = 0.75j * np.exp(1j * (np.pi + th)) * np.pi / 2 * wg
    F = np.ones_like(z)
    for zz in zs:
        F = F * (z - zz)
    out += np.exp(-1j * np.outer(u, z)) @ (dz / F)
    return out / (2 * np.pi)


def Rplus(zs, u):
    """R_+(u) = -i sum over zeros with Im z < 0 of res e^{-izu}/F; computed from a small contour around them with mpmath-free quadrature: circle chosen by hand is not possible for tight clusters, so use distinct zeros only"""
    low = [k for k, z in enumerate(zs) if z.imag < 0]
    out = np.zeros(len(u), dtype=complex)
    for k in low:
        c = 1.0 + 0j
        for j, z in enumerate(zs):
            if j != k:
                c *= zs[k] - z
        out += -1j * np.exp(-1j * zs[k] * u) / c
    return out


def packet(zs, s, sel):
    cols = []
    done = []
    for k, z in enumerate(zs):
        if not sel(z):
            continue
        cols.append(z)
    # columns: divided differences of e^{-i conj(z) s} would be better conditioned; build by Newton recursion in high precision
    V = []
    if not cols:
        return np.zeros((len(s), 0), dtype=complex)
    # moments: use products of first-order integrations: an equivalent spanning set is the Newton basis, computed with Taylor expansion of divided differences
    n = len(cols)
    for m in range(1, n + 1):
        nodes = [mp.conj(mp.mpc(z)) for z in cols[:m]]
        # divided difference of f(x) = exp(-i x s) at the nodes by the integral over a circle around all nodes
        cen = sum(nodes) / m
        rad = 2 * max([abs(x - cen) for x in nodes] + [mp.mpf(0)]) + mp.mpf('0.04')
        K = 64
        zz = np.array([complex(cen + rad * mp.e ** (2j * mp.pi * k / K)) for k in range(K)])
        den = np.ones(K, dtype=complex)
        for nd in nodes:
            den *= zz - complex(nd)
        w = (zz - complex(cen)) / K
        V.append(np.exp(-1j * np.outer(s, zz)) @ (w / den))
    return np.array(V).T


def test(name, zs, L, h=0.02, tmax=40.0):
    s = -2 * L + (np.arange(int(2 * L / h)) + 0.5) * h
    t = -0.7 + (np.arange(int((tmax + 0.7) / (2 * h))) + 0.5) * 2 * h
    uniq = np.round(np.unique(np.round((t[:, None] - s[None, :]).ravel(), 6)), 6)
    A = smooth_part(zs, uniq)
    idx = np.searchsorted(uniq, np.round(t[:, None] - s[None, :], 6))
    KA = mcut(t)[:, None] * A[idx]
    nA = np.sqrt((np.abs(KA) ** 2).sum() * h * 2 * h)
    distinct = len(set(zs)) == len(zs) and all(abs(z.imag) > 0 for z in zs)
    res = {}
    if distinct:
        R = Rplus(zs, uniq)
        K = KA + mcut(t)[:, None] * R[idx]
        res["K"] = np.sqrt((np.abs(K) ** 2).sum() * h * 2 * h)
    else:
        K = KA                      # real or multiple zeros: R_+ annihilates the input exactly; the projected norm is that of KA W
    for lab, sel in (("KW", lambda z: True), ("KW'", lambda z: z.imag > 0)):
        V = packet(zs, s, sel)
        if V.shape[1]:
            Q, _ = np.linalg.qr(V)
            P = K - (K @ Q) @ Q.conj().T
        else:
            P = K
        res[lab] = np.sqrt((np.abs(P) ** 2).sum() * h * 2 * h)
    print("  %-34s L %-4g |A| %.4f   K %s   KW %.4f   KW' %.4g" % (name, L, nA, "%.4g" % res["K"] if "K" in res else "   -   ", res["KW"], res["KW'"]), flush=True)


for eps in (0.3, 0.1, 0.03, 0.01, 0.003):
    test("pair 0 +- i eps, eps = %g" % eps, [1j * eps, -1j * eps], 10)
for eps in (0.3, 0.1, 0.03):
    test("two pairs (0, .05) +- i eps, %g" % eps, [1j * eps, -1j * eps, 0.05 + 1j * eps, 0.05 - 1j * eps], 10)
for eps in (0.3, 0.1, 0.03):
    test("hexagon of radius eps at .1, %g" % eps, [0.1 + eps * np.exp(1j * np.pi * (k + 0.5) / 3) for k in range(6)], 10)
for L in (3, 10, 30):
    test("pair, eps = .03", [0.03j, -0.03j], L)
test("double real zero", [0j, 0j], 10)
test("triple real zero", [0j, 0j, 0j], 10)
print("done")
