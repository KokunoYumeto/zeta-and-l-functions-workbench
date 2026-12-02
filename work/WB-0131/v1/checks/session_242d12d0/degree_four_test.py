"""Connes's cutoff in degree four: zeta(s) times three Dirichlet L-functions (with poles), and four Dirichlet L-functions (without: use 'free'), made from degree_d_polar_test.py (fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026).
The two constraints I psi = 0 and I(K W psi) = 0 are imposed; D = 1 is the trivial character. Control: without the constraints ("free").
f(s) = prod_j L(s + i r_j, chi_j), chi_j real primitive characters of parity a_j: gamma factor prod Gamma_R(s + mu_j), mu_j = a_j + i r_j, conductor N = prod q_j; complex coefficients; zeros on the line at gamma - r_j.
Raw space L^2((0, Lam), du), transform with the kernel k_d(uv), Mellin transform of k_d: kappa(s) = prod Gamma_R(s + conj mu_j) / Gamma_R(1 - s + mu_j); band v <= Lam / N.  With u = Lam x^d the transform is T w(y) = int k(xy) w(x) dx,
k(z) = d (2 pi d)^(-d/2) z^((d-1)/2) k_d((z/(2 pi d))^d), band y <= c = 2 pi d (Lam^2/N)^(1/d).  k_d from its residues at s = -conj mu_j - 2m (simple poles), in 80 digits.
Checked: unitarity through the eigenvalues (0 to 1), the leakage quotient; the defect measure against the packet of the zeros; control: the zeros of the dual function (reflected ordinates).
usage: degree_d_test.py CASE LAMBDA ..."""
import sys
import time

import mpmath as mp
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_triangular

sys.stdout.reconfigure(encoding="utf-8")
mp.mp.dps = 80
CH = {1: [1], -3: [0, 1, -1], -4: [0, 1, 0, -1], 5: [0, 1, -1, -1, 1], 8: [0, 1, 0, -1, 0, -1, 0, 1], -7: [0, 1, 1, -1, 1, -1, -1]}
CASES = {"d2even": [(5, 0.7), (8, -0.7)], "d2odd": [(-3, 0.4), (-4, -0.9)], "d2mixed": [(-3, 0.35), (5, -0.6)], "d3": [(-3, 0.5), (-4, 0.3), (5, -0.8)], "d3even": [(5, 0.5), (8, -0.2), (5, -0.6)], "d1": [(5, 0.0)], "d2pole": [(1, 0.0), (5, 0.7)], "d2poleodd": [(1, 0.0), (-3, 0.5)], "d3pole": [(1, 0.0), (-3, 0.4), (5, -0.8)], "d4pole": [(1, 0.0), (5, 0.7), (-3, -0.5), (-4, 0.9)], "d4": [(5, 0.7), (8, -0.4), (-3, -0.5), (-4, 0.9)]}


def parity(D):
    return 0 if D > 0 else 1


def coeffs(case, M):
    """a = the Dirichlet convolution of chi_j(n) n^(-i r_j)"""
    a = None
    for D, r in case:
        q = abs(D)
        n = np.arange(M + 1)
        b = np.zeros(M + 1, dtype=complex)
        ch = np.array(CH[D], dtype=float)
        b[1:] = ch[n[1:] % q] * np.exp(-1j * r * np.log(n[1:]))
        if a is None:
            a = b
        else:
            c = np.zeros(M + 1, dtype=complex)
            for m in range(1, M + 1):
                if a[m] != 0:
                    k = M // m
                    c[m:m * k + 1:m] += a[m] * b[1:k + 1]
            a = c
    return a


def kernel(case, zmax):
    d = len(case)
    mu = [mp.mpc(parity(D), r) for D, r in case]
    mub = [mp.conj(x) for x in mu]
    GR = lambda s: mp.pi ** (-s / 2) * mp.gamma(s / 2)
    M = int(zmax * 0.75) + 60                               # terms (X^2 series)
    co = []
    for j in range(d):
        row = []
        for m in range(M):
            s = -mub[j] - 2 * m
            v = 2 * (-1) ** m * mp.pi ** m / mp.factorial(m)
            for i in range(d):
                if i != j:
                    v *= GR(s + mub[i])
                v *= mp.rgamma((1 - s + mu[i]) / 2) * mp.pi ** ((1 - s + mu[i]) / 2)
            row.append(v)
        co.append(row)
    C = d * (2 * mp.pi * d) ** (-mp.mpf(d) / 2)

    def k(z):
        z = mp.mpf(z)
        X = (z / (2 * mp.pi * d)) ** d
        X2 = X * X
        t = mp.mpc(0)
        for j in range(d):
            t += X ** mub[j] * mp.polyval(co[j][::-1], X2)
        return C * z ** (mp.mpf(d - 1) / 2) * t
    lz = np.arange(np.log(1e-9), np.log(1.2), 0.02)
    v1 = np.array([complex(k(mp.exp(x))) for x in lz])
    zz = np.arange(0.8, zmax + 0.2, 0.02)
    v2 = np.array([complex(k(x)) for x in zz])
    s1, s2 = CubicSpline(lz, v1), CubicSpline(zz, v2)

    def ker(z):
        z = np.asarray(z)
        out = np.empty(z.shape, dtype=complex)
        lo = z < 1.0
        out[lo] = s1(np.log(np.maximum(z[lo], 1e-9)))
        out[~lo] = s2(z[~lo])
        return out
    return ker, v2[-400:]


def zeros_char(D, T):
    q, a = abs(D), parity(D)
    chi = CH[D]
    mp.mp.dps = 20

    def Z(t):
        s = mp.mpc(0.5, t)
        return (mp.exp(1j * mp.arg((q / mp.pi) ** (s / 2) * mp.gamma((s + a) / 2))) * mp.dirichlet(s, chi)).real
    ts = np.arange(0.05, T, 0.1)
    v = [Z(t) for t in ts]
    out = []
    for i in range(len(ts) - 1):
        if v[i] * v[i + 1] < 0:
            out.append(float(mp.findroot(Z, (ts[i], ts[i + 1]), solver="anderson", tol=1e-18)))
    mp.mp.dps = 80
    return np.array(out)


def run(name, Lams):
    case = CASES[name]
    d = len(case)
    N = int(np.prod([abs(D) for D, _ in case]))
    cmax = 2 * np.pi * d * (max(Lams) ** 2 / N) ** (1 / d)
    t0 = time.time()
    ker, tail = kernel(case, cmax * 1.02)
    amp = np.abs(tail)
    print("case", name, case, "d", d, "N", N, "| kernel to z = %.1f (%.0f s), modulus on the last 8 units: %.4f to %.4f (2 cos: up to %.4f)" % (cmax, time.time() - t0, amp.min(), amp.max(), np.sqrt(2 / np.pi)), flush=True)
    pad = 2.5
    M = int(max(Lams) ** 2 * np.exp(pad)) + 10
    a = coeffs(case, M)
    Tmax = 2 * np.pi * (max(Lams) ** 2 / N) ** (1 / d) + 4
    zs = {D: zeros_char(D, Tmax + 3) for D, _ in case}
    zall = np.sort(np.concatenate([np.concatenate([zs[D] - r, -zs[D] - r]) for D, r in case]))
    print("   coefficients to", M, "| zeros", len(zall), "first", np.round(zall[np.argsort(np.abs(zall))][:6], 3), "(%.0f s)" % (time.time() - t0), flush=True)
    for Lam in Lams:
        t0 = time.time()
        c = 2 * np.pi * d * (Lam ** 2 / N) ** (1 / d)
        L = np.log(Lam)
        Nn = int(c / np.pi * 1.4) + 160
        xg, wg = np.polynomial.legendre.leggauss(Nn)
        xg, wg = (xg + 1) / 2, wg / 2
        xg2, wg2 = xg ** 2, 2 * xg * wg                       # quadratic clustering at 0 (the kernel is z^((d-1)/2 + i..) there)
        F = np.sqrt(c) * np.sqrt(wg2)[:, None] * ker(c * np.outer(xg2, xg2)) * np.sqrt(wg2)[None, :]
        U, sg, Vh = np.linalg.svd(F)
        lam = sg ** 2
        sel = lam > 0.5
        sg, U, Vh, lams = sg[sel], U[:, sel], Vh[sel], lam[sel]
        mm = len(sg)
        W = (Vh.conj().T) / np.sqrt(wg2)[:, None]              # right singular functions at the nodes (columns), orthonormal on (0,1)
        Gl = U / np.sqrt(wg2)[:, None]                         # left singular functions in eta = y/c
        # leakage quotient for kappa = 2: sum |c|^2 (1 - lam)/lam over int |w|^2 x^kappa
        D = np.clip(1 - lams, 1e-15, None) / lams
        quo = []
        for kap in (2.0, 4.0):
            Fm = (np.sqrt(wg2) * xg2 ** (kap / 2))[:, None] * W
            R = np.linalg.qr(Fm, mode="r")
            X = solve_triangular(R.conj().T, np.diag(np.sqrt(D)).astype(complex), lower=True)
            quo.append(np.linalg.norm(X, 2) ** 2)
        nf = 24000
        xf = (np.arange(nf + 1) / nf)
        Wf = np.zeros((nf + 1, mm), dtype=complex)
        for i in range(1, nf + 1, 2000):
            idx = np.arange(i, min(i + 2000, nf + 1))
            Kx = np.sqrt(c) * ker(c * np.outer(xf[idx] ** 1.0, xg2)).conj()
            Wf[idx] = (Kx * wg2[None, :]) @ Gl / sg[None, :]
        pf = np.zeros_like(Wf)
        pf[1:] = Wf[1:] / np.sqrt(d * Lam * xf[1:, None] ** (d - 1))
        pf[0] = pf[1]
        if FREE is False:                                      # the two constraints: int psi du = 0 and int_0^R K W psi dv = 0
            I1 = (W * np.sqrt(d * Lam * xg2 ** (d - 1))[:, None] * wg2[:, None]).sum(axis=0) / np.sqrt(Lam)
            J1 = (Gl * np.sqrt(d * (c * xg2) ** (d - 1) / Lam / (2 * np.pi * d) ** d)[:, None] * wg2[:, None]).sum(axis=0) * np.sqrt(c) / sg / np.sqrt(Lam / N)
            _, sv, vt = np.linalg.svd(np.vstack([I1, J1]))
            print('   constraints, singular values', np.round(sv, 3))
            pf = pf @ vt[2:].conj().T
            mm = mm - 2
        h = 1 / 700.0
        t = np.arange(-L - pad, L, h) + h / 2
        uu = np.exp(t)
        E = np.zeros((len(t), pf.shape[1]), dtype=complex)
        nm = np.minimum((Lam / uu).astype(int), M)
        cut = int(((Lam / uu) > M).sum())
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
        G = E.conj().T @ E * h
        out = float((np.abs(E[t < -L]) ** 2).sum() * h / ((np.abs(E) ** 2).sum() * h))
        Ts = 2 * np.pi * (Lam ** 2 / N) ** (1 / d)
        gam = zall[np.abs(zall) <= Ts]
        B = min(Ts * 0.75, 40)
        tw = np.arange(-B, B, 0.1)
        S = np.abs(t) <= L
        FT = np.exp(1j * np.outer(tw, t[S])) @ E[S] * h
        dens = np.einsum("ij,ji->i", FT, np.linalg.solve(G, FT.conj().T)).real

        def packet(g):
            Dd = g[:, None] - g[None, :]
            Gz = np.where(np.abs(Dd) < 1e-12, 2 * L, 2 * np.sin(L * Dd) / np.where(np.abs(Dd) < 1e-12, 1, Dd))
            dd = tw[:, None] - g[None, :]
            Uz = np.where(np.abs(dd) < 1e-9, 2 * L, 2 * np.sin(L * dd) / np.where(np.abs(dd) < 1e-9, 1, dd))
            return np.einsum("ij,ji->i", Uz, np.linalg.solve(Gz, Uz.T))
        dz, dr = packet(gam), packet(np.sort(-gam))
        ev = np.linalg.eigvalsh(G)
        print("%s Lam %g c %.1f functions %d of %.1f (largest eigenvalue - 1: %.0e, last %.3f) | leak/weight kappa 2: %.2f, 4: %.2f | T* %.1f zeros inside %d | dimension count %d against %.1f | mass of the theta images left of -L: %.1e | eig G %.3g..%.3g | cut sums %d | 2L %.3f smallest defect density %.4f (%.0f s)" % (
            name, Lam, c, mm, c / np.pi, lams[0] - 1, lams[-1], quo[0], quo[1], Ts, len(gam), mm + len(gam), 2 * L * 2 * Ts / (2 * np.pi), out, ev[0], ev[-1], cut, 2 * L, (2 * L - dens).min(), time.time() - t0), flush=True)
        zz = zall[np.argsort(np.abs(zall))]
        for g0 in (zz[0], zz[1], (zz[0] + zz[1]) / 2, zz[2], 0.0):
            if abs(g0) > B - 5:
                continue
            r = []
            for w in (0.3, 1.0, 2.0):
                gs = np.exp(-(tw - g0) ** 2 / (2 * w ** 2))
                I = lambda x: (gs * x).sum() * 0.1 / (2 * np.pi)
                r.append("w %.1f Def %.4f packet %.4f (%+.4f) dual's zeros %.4f" % (w, I(2 * L - dens), I(dz), I(2 * L - dens) - I(dz), I(dr)))
            print("    at %+.3f: %s" % (g0, " | ".join(r)), flush=True)


if __name__ == "__main__":
    FREE = "free" in sys.argv
    run(sys.argv[1], [float(x) for x in sys.argv[2:] if x != "free"])
