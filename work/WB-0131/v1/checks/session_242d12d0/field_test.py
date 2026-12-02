r"""Connes's cutoff for two L-functions of number fields which are not products of Dirichlet L-functions (fork 3, transcript 242d12d0, Claude Opus 5.5 at effort max, 1 December 2026):
  sqrt2: f(s) = L(s + 0.4 i, lambda), lambda((alpha)) = |alpha/alpha'|^(i nu) on the ideals of Z[sqrt 2], nu = pi/log(1 + sqrt 2) (a Hecke character of infinite order of a field with units; mu = i(0.4 + nu), i(0.4 - nu), N = 8);
  cubic: f = the Dedekind zeta function of Q(2^(1/3)) (degree three, not abelian, one complex place, poles at 0 and 1, mu = 0, 0, 1, N = 108; two constraints).
Zeros from PARI (field_zeros.gp). Kernel from its residues (double poles split by 1e-25, 130 digits). Raw functions p w, w in the spectral subspace (> 1/2) of B p B; edge: sharp (p = 1_[0,1]) or smooth with delta = c^(-1/2).
Printed: eigenvalues in [0,1]; leakage quotients; mass of the theta images left of -L; Def = int exp(-(tau - tau0)^2/2w^2) d mu_Lambda against the packet of the zeros; control: the packet with all zeros moved by 0.7 (and, for sqrt2, of the dual's zeros);
||Q e_tau||^2 at zeros and half way between neighbours, with the packet's prediction.   usage: field_test.py CASE EDGE LAMBDA ..."""
import sys
import time

import mpmath as mp
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_triangular

sys.stdout.reconfigure(encoding="utf-8")
mp.mp.dps = 130
H = ""
RR = 0.4


def data(name):
    if name == "sqrt2":
        z = [x for x in open(H + "zeros_sqrt2.txt").read().split()]
        nu = mp.pi / mp.log(1 + mp.sqrt(2))
        assert abs(nu - mp.mpf(z[0])) < 1e-25
        g = np.array([float(x) for x in z[1:]])
        mu = [mp.mpc(0, mp.mpf("0.4") + nu), mp.mpc(0, mp.mpf("0.4") - nu)]
        return mu, 8, np.sort(np.concatenate([g, -g])) - RR, False, float(nu)
    g = np.array([float(x) for x in open(H + "zeros_cubic.txt").read().split()])
    e = mp.mpf(10) ** (-25)
    return [mp.mpc(0, 0), mp.mpc(0, e), mp.mpc(1, 0)], 108, np.sort(np.concatenate([g, -g])), True, 0.0


def primes(M):
    s = np.ones(M + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(M ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


def coeffs(name, M, nu):
    a = np.zeros(M + 1)
    a[1] = 1.0
    for p in primes(M):
        p = int(p)
        k = int(np.floor(np.log(M) / np.log(p) + 1e-12))
        if name == "sqrt2":                                  # the Euler factor as a list of its first coefficients
            if p == 2:
                loc = [1.0] * (k + 1)
            elif p % 8 in (3, 5):
                loc = [1.0 if j % 2 == 0 else 0.0 for j in range(k + 1)]
            else:
                y = 1
                while True:
                    ok = False
                    for q in (2 * y * y + p, 2 * y * y - p):
                        x = int(round(q ** 0.5)) if q >= 0 else -1
                        if x >= 0 and x * x == q:
                            ok = True
                            break
                    if ok:
                        break
                    y += 1
                th = nu * np.log(abs((x + y * np.sqrt(2)) / (x - y * np.sqrt(2))))
                loc = [1.0, 2 * np.cos(th)]
                for j in range(2, k + 1):
                    loc.append(2 * np.cos(th) * loc[-1] - loc[-2])
        else:
            if p in (2, 3):
                typ = (1,)
            elif p % 3 == 2:
                typ = (1, 2)
            elif pow(2, (p - 1) // 3, p) == 1:
                typ = (1, 1, 1)
            else:
                typ = (3,)
            loc = [1.0] + [0.0] * k
            for f in typ:
                for j in range(f, k + 1):
                    loc[j] += loc[j - f]
        b = a.copy()
        for j in range(1, k + 1):
            pk = p ** j
            if loc[j] != 0:
                n = M // pk
                idx = np.nonzero(a[:n + 1])[0]
                b[idx * pk] += a[idx] * loc[j]
        a = b
    n = np.arange(M + 1)
    out = a.astype(complex)
    if name == "sqrt2":
        out[1:] *= np.exp(-1j * RR * np.log(n[1:]))
    return out


def kernel(mu, zmax):
    d = len(mu)
    mub = [mp.conj(x) for x in mu]
    GR = lambda s: mp.pi ** (-s / 2) * mp.gamma(s / 2)
    M = int(zmax * 0.75) + 60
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


def step(x):
    x = np.clip(x, 1e-9, 1 - 1e-9)
    a, b = np.exp(-1 / x), np.exp(-1 / (1 - x))
    return a / (a + b)


def run(name, edge, Lams):
    mu, N, zall, poles, nu = data(name)
    d = len(mu)
    cmax = 2 * np.pi * d * (max(Lams) ** 2 / N) ** (1 / d)
    t0 = time.time()
    ker, tail = kernel(mu, cmax * 1.02)
    pad = 0.8
    M = int(max(Lams) ** 2 * np.exp(pad)) + 10
    a = coeffs(name, M, nu)
    print("case", name, "edge", edge, "d", d, "N", N, "| kernel to z = %.1f, modulus on the last 8 units %.4f to %.4f | coefficients to %d | zeros %d, first %s (%.0f s)" % (
        cmax, np.abs(tail).min(), np.abs(tail).max(), M, len(zall), np.round(zall[np.argsort(np.abs(zall))][:6], 3), time.time() - t0), flush=True)
    for Lam in Lams:
        t0 = time.time()
        c = 2 * np.pi * d * (Lam ** 2 / N) ** (1 / d)
        delta = c ** -0.5
        L = np.log(Lam)
        p = (lambda x: step((1 - np.asarray(x) ** d) / delta)) if edge == "smooth" else (lambda x: (np.asarray(x) <= 1).astype(float))
        Nn = int(c / np.pi * 1.6) + 200
        xg, wg = np.polynomial.legendre.leggauss(Nn)
        xg, wg = (xg + 1) / 2, wg / 2
        x2, w2 = xg ** 2, 2 * xg * wg
        F0 = np.sqrt(c) * np.sqrt(w2)[:, None] * ker(c * np.outer(x2, x2)) * np.sqrt(w2)[None, :]
        U, sg, Vh = np.linalg.svd(F0 * np.sqrt(p(x2))[None, :])
        lam = sg ** 2
        sel = lam > 0.5
        sg, U, lams = sg[sel], U[:, sel], lam[sel]
        mm = len(sg)
        Gl = U / np.sqrt(w2)[:, None]

        def wfun(x):
            return (np.sqrt(c) * ker(c * np.outer(x, x2)).conj() * w2[None, :]) @ Gl / sg[None, :]
        Wn = wfun(x2)
        D = np.clip(1 - lams, 1e-15, None) / lams
        quo = []
        for kap in (0.0, 2.0, 4.0):
            R = np.linalg.qr((np.sqrt(w2) * p(x2) * x2 ** (kap / 2))[:, None] * Wn, mode="r")
            quo.append(np.linalg.norm(solve_triangular(R.conj().T, np.diag(np.sqrt(D)).astype(complex), lower=True), 2) ** 2)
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
        if poles:
            r1 = (w2 * p(x2) * x2 ** ((d - 1) / 2)) @ Wn
            r2 = ((w2 * x2 ** ((d - 1) / 2)) @ Gl) / sg
            u_, s_, vt_ = np.linalg.svd(np.array([r1 / np.linalg.norm(r1), r2 / np.linalg.norm(r2)]))
            E = E @ vt_[2:].conj().T
            mm = E.shape[1]
        G = E.conj().T @ E * h
        out = float((np.abs(E[t < -L]) ** 2).sum() / (np.abs(E) ** 2).sum())
        Ts = 2 * np.pi * (Lam ** 2 / N) ** (1 / d)
        assert np.abs(zall).max() >= Ts, "zeros missing: %.1f < %.1f" % (np.abs(zall).max(), Ts)
        gam = zall[np.abs(zall) <= Ts]
        B = min(Ts * 0.75, 40)
        tw = np.arange(-B, B, 0.05)
        SS = np.abs(t) <= L
        EE = E[SS] * h
        FT = np.exp(1j * np.outer(tw, t[SS])) @ EE
        dens = np.einsum("ij,ji->i", FT, np.linalg.solve(G, FT.conj().T)).real

        def packet(g):
            Dd = g[:, None] - g[None, :]
            Gz = np.where(np.abs(Dd) < 1e-12, 2 * L, 2 * np.sin(L * Dd) / np.where(np.abs(Dd) < 1e-12, 1, Dd))
            dd = tw[:, None] - g[None, :]
            Uz = np.where(np.abs(dd) < 1e-9, 2 * L, 2 * np.sin(L * dd) / np.where(np.abs(dd) < 1e-9, 1, dd))
            return np.einsum("ij,ji->i", Uz, np.linalg.lstsq(Gz, Uz.T, rcond=1e-10)[0])
        dz, dm, dr = packet(gam), packet(gam + 0.7), packet(np.sort(-gam))
        print("%s Lam %g c %.1f functions %d of %.1f (largest eigenvalue - 1: %.0e, last %.3f) | leak/weight kappa 0: %.2f, 2: %.2f, 4: %.2f | T* %.1f zeros inside %d | dimension count %d against %.1f | mass left of -L: %.1e | 2L %.3f smallest defect density %.4f (%.0f s)" % (
            name, Lam, c, mm, c / np.pi, lams[0] - 1, lams[-1], quo[0], quo[1], quo[2], Ts, len(gam), mm + len(gam), 2 * L * 2 * Ts / (2 * np.pi), out, 2 * L, (2 * L - dens).min(), time.time() - t0), flush=True)

        def qf(x):
            v = np.exp(1j * x * t[SS]) @ EE
            return float((v @ np.linalg.solve(G, v.conj())).real / (2 * L))
        Vq, _ = np.linalg.qr(np.exp(-1j * np.outer(t[SS], gam)) * np.sqrt(h))

        def pf_(x):
            e = np.exp(-1j * x * t[SS]) * np.sqrt(h / (2 * L))
            return float(1 - (np.abs(Vq.conj().T @ e) ** 2).sum())
        zs_ = zall[np.abs(zall) < min(B - 1, 16)]
        zs_ = np.sort(zs_[np.argsort(np.abs(zs_))][:10])
        print("    ||Q e_tau||^2 at zeros (packet): " + " ".join("%.3f:%.1e(%.0e)" % (z, qf(z), pf_(z)) for z in zs_), flush=True)
        print("    half way between neighbours: " + " ".join("%.2f:%.3f(%.3f)" % ((u + v) / 2, qf((u + v) / 2), pf_((u + v) / 2)) for u, v in zip(zs_, zs_[1:])), flush=True)
        zz = zall[np.argsort(np.abs(zall))]
        for g0 in (zz[0], zz[1], zz[2], 0.0):
            if abs(g0) > B - 4:
                continue
            r = []
            for w in (0.3, 1.0, 2.0):
                gs = np.exp(-(tw - g0) ** 2 / (2 * w ** 2))
                I = lambda x: (gs * x).sum() * 0.05 / (2 * np.pi)
                r.append("w %.1f Def %.4f packet %.4f (%+.4f) moved %.4f dual %.4f" % (w, I(2 * L - dens), I(dz), I(2 * L - dens) - I(dz), I(dm), I(dr)))
            print("    at %+.3f: %s" % (g0, " | ".join(r)), flush=True)


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]])
