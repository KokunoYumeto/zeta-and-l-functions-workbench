"""Degree two, one complex gamma factor: Ramanujan's Delta (weight 12, level 1, Hankel order alpha = 11; f(s) = sum tau(n) n^(-11/2-s)) and the newform of weight 2 and level 11 (alpha = 1).
Raw space L^2((0,Lam),du), transform K psi(v) = 2 pi int psi(u) J_alpha(4 pi sqrt(uv)) du, band v <= R = Lam/N; with u = Lam x^2, w(x) = sqrt(2 x Lam) psi(Lam x^2) it is the finite Hankel transform of order alpha with c = 4 pi Lam/sqrt N.
Theta images E psi(t) = e^(t/2) sum a(n) psi(n e^t) summed directly on a t-grid; Gram matrix; Def = int gaussian d mu (compressed defect measure).  Packet: window exponentials of the zeros on the line with |gamma| <= 2 pi Lam/sqrt N.
Fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026."""
import sys
import time

import mpmath as mp
import numpy as np
from scipy.special import jv

sys.stdout.reconfigure(encoding="utf-8")


def coeffs(form, M):
    if form == "delta":
        # q prod (1-q^n)^24 by the pentagonal numbers: eta^3 series to the 8th power
        M1 = M + 1
        e3 = np.zeros(M1, dtype=object)
        k = 0
        while k * (k + 1) // 2 < M1:
            e3[k * (k + 1) // 2] = (-1) ** k * (2 * k + 1)
            k += 1
        # exact integers by repeated squaring with Python ints through Kronecker-free numpy object convolution (small M) or float FFT with splitting is avoided: use recurrence for powers of a sparse series
        sup = [i for i in range(M1) if e3[i] != 0]
        p = 8
        b = [0] * M1
        b[0] = 1
        for n in range(1, M1):
            s = 0
            for i in sup:
                if i == 0:
                    continue
                if i > n:
                    break
                s += (p * i - (n - i)) * int(e3[i]) * b[n - i]
            b[n] = s // n
        tau = np.zeros(M + 1)
        for n in range(1, M + 1):
            tau[n] = float(b[n - 1]) / float(n) ** 5.5
        return tau, 11, 1
    if form == "11a":
        # eta(z)^2 eta(11z)^2
        M1 = M + 1

        def euler(step):
            e = np.zeros(M1)
            k = 0
            while True:
                done = True
                for kk in ((k, -k) if k else (0,)):
                    g = kk * (3 * kk - 1) // 2 * step
                    if g < M1:
                        e[g] += (-1) ** (kk % 2)
                        done = False
                if done:
                    break
                k += 1
            return e
        a, b = euler(1), euler(11)

        def mul(x, y):
            n = 1 << int(np.ceil(np.log2(2 * M1)))
            z = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(y, n), n)[:M1]
            return np.rint(z)
        c = mul(mul(a, a), mul(b, b))
        out = np.zeros(M + 1)
        for n in range(1, M + 1):
            out[n] = c[n - 1] / np.sqrt(n)
        return out, 1, 11


def zeros_line(a, alpha, N, T):
    """zeros on the line by sign changes of the completed function computed on a rotated ray: Lambda(s) = int_0^inf G(y) y^s dy/y, G(y) = sum a(n) (2 pi n y/sqrtN)^(alpha/2) e^(-2 pi n y/sqrtN), G(1/y) = +-G(y)"""
    q = 2 * np.pi / np.sqrt(N)
    taus = np.arange(0.02, T, 0.04)
    # y = r e^{i phi}; Lambda(1/2 + i tau) = e^{i phi (1/2 + i tau)} int_0^inf G(r e^{i phi}) r^{s-1} dr ; choose cos phi ~ 14/(tau+14)
    vals = np.zeros(len(taus))
    for lo in np.arange(0, T, 5.0):
        sel = (taus >= lo) & (taus < lo + 5)
        if not sel.any():
            continue
        cphi = min(1.0, 14.0 / (lo + 14))
        phi = np.arccos(cphi)
        x = np.arange(-6.0, 6.0, 0.002)               # r = e^x
        r = np.exp(x)
        nmax = min(len(a) - 1, int(40 / (q * r.min() * cphi)) if False else len(a) - 1)
        y = r * np.exp(1j * phi)
        G = np.zeros(len(x), dtype=complex)
        for n in range(1, nmax + 1):
            z = q * n * y
            m = z.real < 45
            if not m.any():
                break
            G[m] += a[n] * z[m] ** (alpha / 2) * np.exp(-z[m])
        for k in np.where(sel)[0]:
            t = taus[k]
            vals[k] = 0
            I = (G * np.exp((0.5 + 1j * t) * x)).sum() * 0.002 * np.exp(1j * phi * 0.5 - phi * t)
            # normalized by e^{pi t/2}
            vals[k] = (I * np.exp(min(np.pi * t / 2, 600.0))).real if SIGN > 0 else (I * np.exp(min(np.pi * t / 2, 600.0))).imag
    z = []
    for i in range(len(taus) - 1):
        if vals[i] * vals[i + 1] < 0:
            z.append(taus[i] + 0.04 * vals[i] / (vals[i] - vals[i + 1]))
    return np.array(z), vals


def run(form, Lams):
    global SIGN
    a, alpha, N = coeffs(form, 40000 if form != "delta" else 6000)
    SIGN = +1
    for Lam in Lams:
        t0 = time.time()
        c = 4 * np.pi * Lam / np.sqrt(N)
        L = np.log(Lam)
        Nn = int(c / np.pi * 1.3) + 200
        xg, wg = np.polynomial.legendre.leggauss(Nn)
        xg, wg = (xg + 1) / 2, wg / 2
        K = np.sqrt(c * np.outer(xg, xg)) * jv(alpha, c * np.outer(xg, xg))
        sw = np.sqrt(wg)
        mu, U = np.linalg.eigh(sw[:, None] * K * sw[None, :])
        lam = c * mu ** 2
        o = np.argsort(-lam)
        sel = o[lam[o] > 0.5]
        mu, U, lams = mu[sel], U[:, sel], lam[sel]
        W = U / sw[:, None]                                  # w_j at the nodes, orthonormal on (0,1) dx
        # fine grid in x by the finite Hankel transform, then linear interpolation
        xf = np.linspace(0, 1, 60001)
        Wf = np.zeros((len(xf), len(mu)))
        for i in range(0, len(xf), 4000):
            Kx = np.sqrt(c * np.outer(xf[i:i + 4000], xg)) * jv(alpha, c * np.outer(xf[i:i + 4000], xg))
            Wf[i:i + 4000] = (Kx * wg[None, :]) @ W / mu[None, :]
        # psi(u) = w(x)/sqrt(2 x Lam), u = Lam x^2
        pf = np.zeros_like(Wf)
        pf[1:] = Wf[1:] / np.sqrt(2 * xf[1:, None] * Lam)
        pf[0] = pf[1]
        pad = 3.0
        h = 1 / 1500.0
        t = np.arange(-L - pad, L, h) + h / 2
        E = np.zeros((len(t), len(mu)))
        uu = np.exp(t)
        nmaxs = np.minimum((Lam / uu).astype(int), len(a) - 1)
        for i in range(len(t)):
            n = np.arange(1, nmaxs[i] + 1)
            if len(n) == 0:
                continue
            x = np.sqrt(n * uu[i] / Lam) * 60000
            k = x.astype(int)
            k = np.minimum(k, 59999)
            fr = x - k
            E[i] = np.exp(t[i] / 2) * ((a[1:nmaxs[i] + 1] * (1 - fr)) @ pf[k] + (a[1:nmaxs[i] + 1] * fr) @ pf[k + 1])
        G = E.T @ E * h
        Ts = 2 * np.pi * Lam / np.sqrt(N)
        zs, vals = zeros_line(a, alpha, N, Ts)
        gam = np.concatenate([-zs[::-1], zs])
        tw = np.arange(0.0, min(Ts * 0.7, 60), 0.1)
        S = (np.abs(t) <= L)
        FT = np.exp(1j * np.outer(tw, t[S])) @ E[S] * h       # window transform of the theta images
        dens = np.einsum("ij,ji->i", FT, np.linalg.solve(G, FT.conj().T)).real
        D = gam[:, None] - gam[None, :]
        Gz = np.where(np.abs(D) < 1e-12, 2 * L, 2 * np.sin(L * D) / np.where(np.abs(D) < 1e-12, 1, D))
        dd = tw[:, None] - gam[None, :]
        Uz = np.where(np.abs(dd) < 1e-9, 2 * L, 2 * np.sin(L * dd) / np.where(np.abs(dd) < 1e-9, 1, dd))
        dz = np.einsum("ij,ji->i", Uz, np.linalg.solve(Gz, Uz.T))
        ev = np.linalg.eigvalsh(G)
        print("%s Lam %g c %.1f functions %d (last eigenvalue %.3f) T* %.1f zeros to T* %d first %s | eig G %.3g..%.3g | window density 2L %.3f, smallest defect density %.4f (%.0f s)" % (
            form, Lam, c, len(mu), lams[-1], Ts, len(zs), np.round(zs[:4], 3), ev[0], ev[-1], 2 * L, (2 * L - dens).min(), time.time() - t0), flush=True)
        for g0 in (zs[0], (zs[0] + zs[1]) / 2, zs[2], 0.0, 30.0):
            if g0 > tw[-1] - 6:
                continue
            r = []
            for w in (0.3, 1.0, 2.0):
                gs = np.exp(-(tw - g0) ** 2 / (2 * w ** 2))
                I = lambda x: (gs * x).sum() * 0.1 / (2 * np.pi)
                r.append("w %.1f Def %.4f packet %.4f (%+.4f)" % (w, I(2 * L - dens), I(dz), I(2 * L - dens) - I(dz)))
            print("    at %.3f: %s   limit(w=2, zeros only) %.4f" % (g0, " | ".join(r), np.exp(-(gam - g0) ** 2 / 8)[(gam > -1) | (g0 > 5)].sum()), flush=True)


if __name__ == "__main__":
    run(sys.argv[1], [float(x) for x in sys.argv[2:]])
