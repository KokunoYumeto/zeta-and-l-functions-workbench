"""Degree two again, the cases MATHEMATICS.md (entry 9) names as not tested: Hecke characters of imaginary quadratic fields with a nontrivial infinity type and class number above one, complex
coefficients (f not equal to its dual), and weight one (Hankel order 0).
  q5    K = Q(sqrt -5), class number 2, conductor p_3 = (3, 1 + sqrt -5) (norm 3, p_3 not its conjugate), psi((z)) = chi(z) (z/|z|)^k, chi the character of order two of (O/p_3)^*, k = 1, psi(q_2) = i for q_2 = (2, 1 + sqrt -5):
        coefficients complex, level 60, alpha = k = 1.
  q5k3  the same with k = 3 (alpha = 3).
  q23   K = Q(sqrt -23), class number 3, conductor 1, k = 2, psi(p_2)^3 = ((2 - w)/sqrt 8)^2 for w = (1 + sqrt -23)/2: real coefficients, level 23, alpha = 2.
  e23   eta(z) eta(23 z): weight one, alpha = 0, the class group character of order three of Q(sqrt -23), real coefficients, level 23.
Everything as in delta_test.py (direct sums for the theta images, no functional equation), with complex Gram matrices and the zeros of both signs; the zeros come from the rotated Mellin integral and are counted against the
argument of the gamma factor.  Fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026.    usage: hecke_test.py FORM LAMBDA ..."""
import sys
import time

import numpy as np
from scipy.special import jv, loggamma

sys.stdout.reconfigure(encoding="utf-8")


def coeffs(form, M):
    a = np.zeros(M + 1, dtype=complex)
    if form in ("q5", "q5k3"):
        k = 1 if form == "q5" else 3
        chi = np.array([0.0, 1.0, -1.0])
        Y = int(np.sqrt(2 * M / 5)) + 1
        for y in range(-Y, Y + 1):
            X = int(np.sqrt(max(2 * M - 5 * y * y, 0)))
            x = np.arange(-X, X + 1)
            n = x * x + 5 * y * y
            z = x + 1j * y * np.sqrt(5.0)
            ch = chi[(x - y) % 3]
            ok = (n > 0) & (n <= M)
            np.add.at(a, n[ok], 0.5 * ch[ok] * (z[ok] / np.sqrt(n[ok])) ** k)
            ok = (n > 0) & (n <= 2 * M) & (n % 2 == 0) & ((x - y) % 2 == 0)
            np.add.at(a, n[ok] // 2, 0.5 * ch[ok] * (z[ok] / np.sqrt(n[ok])) ** k / 1j)
        return a, k, 60
    if form == "q23":
        w = (1 + 1j * np.sqrt(23.0)) / 2
        psi2 = (((2 - w) / np.sqrt(8.0)) ** 2) ** (1 / 3)
        Y = int(np.sqrt(2 * M * 4 / 23)) + 1
        for y in range(-Y, Y + 1):
            X = int(np.sqrt(2 * M)) + Y + 2
            x = np.arange(-X, X + 1)
            n = x * x + x * y + 6 * y * y
            z = x + y * w
            ok = (n > 0) & (n <= M)
            np.add.at(a, n[ok], 0.5 * (z[ok] / np.sqrt(n[ok])) ** 2)
            ok = (n > 0) & (n <= 2 * M) & (x % 2 == 0)                 # z in p_2 = (2, w): x even; N(z) = 2 N(a)
            assert (n[ok] % 2 == 0).all()
            np.add.at(a, n[ok] // 2, ((z[ok] / np.sqrt(n[ok])) ** 2 / psi2).real)
        return a, 2, 23
    if form == "e23":
        for y in range(-int(np.sqrt(4 * M / 23)) - 2, int(np.sqrt(4 * M / 23)) + 3):
            X = int(np.sqrt(M)) + abs(y) + 2
            x = np.arange(-X, X + 1)
            n = x * x + x * y + 6 * y * y
            ok = (n > 0) & (n <= M)
            np.add.at(a, n[ok], 0.5)
            n = 2 * x * x + x * y + 3 * y * y
            ok = (n > 0) & (n <= M)
            np.add.at(a, n[ok], -0.5)
        Y = int(np.sqrt(8 * M / 23)) + 2
        for y in list(range(-Y, -int(np.sqrt(4 * M / 23)) - 2)) + list(range(int(np.sqrt(4 * M / 23)) + 3, Y + 1)):
            X = int(np.sqrt(M)) + abs(y) + 2
            x = np.arange(-X, X + 1)
            n = 2 * x * x + x * y + 3 * y * y
            ok = (n > 0) & (n <= M)
            np.add.at(a, n[ok], -0.5)
        return a, 0, 23
    raise SystemExit("form?")


def check_mult(a):
    """Euler product: multiplicative, and a(p^2) = a(p)^2 - eps(p) with |eps(p)| = 1 or 0"""
    M = len(a) - 1
    bad = 0.0
    for m in range(2, 60):
        for n in range(m + 1, 200):
            if np.gcd(m, n) == 1 and m * n <= M:
                bad = max(bad, abs(a[m * n] - a[m] * a[n]))
    eps = [a[p] ** 2 - a[p * p] for p in (2, 3, 5, 7, 11, 13, 23, 29, 41, 43, 47) if p * p <= M]
    return bad, np.round(eps, 6)


def G_ray(a, alpha, q, x, phi):
    r = np.exp(x)
    y = r * np.exp(1j * phi)
    G = np.zeros(len(x), dtype=complex)
    for n in range(1, len(a)):
        z = q * n * y
        m = z.real < 45
        if not m.any():
            break
        if a[n] != 0:
            G[m] += a[n] * z[m] ** (alpha / 2) * np.exp(-z[m])
    return G


def zeros_line(a, alpha, N, T):
    q = 2 * np.pi / np.sqrt(N)
    g1 = G_ray(a, alpha, q, np.array([0.0]), 0.0)[0]
    g2 = G_ray(a, alpha, q, np.array([0.3]), 0.0)[0]
    g3 = G_ray(a, alpha, q, np.array([-0.3]), 0.0)[0]
    eps = g3 / (np.exp(0.3) * np.conj(g2))                             # G(1/y) = eps y conj(G(y)), y = e^0.3
    half = np.exp(-0.5j * np.angle(eps))
    taus = np.arange(0.0, T, 0.02) + 0.01
    vals = np.zeros(len(taus))
    imax = 0.0
    for lo in np.arange(0, T, 5.0):
        sel = np.where((taus >= lo) & (taus < lo + 5))[0]
        if not len(sel):
            continue
        cphi = min(1.0, 14.0 / (lo + 14))
        phi = np.arccos(cphi)
        x = np.arange(-7.0, 6.0, 0.002)
        G = G_ray(a, alpha, q, x, phi)
        for k in sel:
            t = taus[k]
            I = (G * np.exp((0.5 + 1j * t) * x)).sum() * 0.002 * np.exp(1j * phi * 0.5 - phi * t)
            v = half * I * np.exp(min(np.pi * t / 2, 600.0))
            vals[k] = v.real
            imax = max(imax, abs(v.imag))
    z = []
    for i in range(len(taus) - 1):
        if vals[i] * vals[i + 1] < 0:
            z.append(taus[i] + 0.02 * vals[i] / (vals[i] - vals[i + 1]))
    th = lambda t: (t * np.log(1 / q) + loggamma(0.5 + alpha / 2 + 1j * t).imag) / np.pi
    return np.array(z), eps, (abs(g1), imax / np.abs(vals).max()), len(z) - th(T)


def run(form, Lams):
    a, alpha, N = coeffs(form, 120000)
    print("form", form, "| alpha", alpha, "level", N, "| a(1..13)", np.round(a[1:14], 4), "| multiplicativity error %.1e, a(p)^2 - a(p^2):" % check_mult(a)[0], check_mult(a)[1], flush=True)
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
        W = U / sw[:, None]
        nf = 60000
        xf = np.linspace(0, 1, nf + 1)
        Wf = np.zeros((len(xf), len(mu)))
        for i in range(0, len(xf), 4000):
            Kx = np.sqrt(c * np.outer(xf[i:i + 4000], xg)) * jv(alpha, c * np.outer(xf[i:i + 4000], xg))
            Wf[i:i + 4000] = (Kx * wg[None, :]) @ W / mu[None, :]
        pf = np.zeros_like(Wf)
        pf[1:] = Wf[1:] / np.sqrt(2 * xf[1:, None] * Lam)
        pf[0] = pf[1]
        pad = 3.0
        h = 1 / 1500.0
        t = np.arange(-L - pad, L, h) + h / 2
        E = np.zeros((len(t), len(mu)), dtype=complex)
        uu = np.exp(t)
        nmaxs = (Lam / uu).astype(int)
        cut = int((nmaxs > len(a) - 1).sum())
        nmaxs = np.minimum(nmaxs, len(a) - 1)
        for i in range(len(t)):
            n = np.arange(1, nmaxs[i] + 1)
            if len(n) == 0:
                continue
            x = np.sqrt(n * uu[i] / Lam) * nf
            k = np.minimum(x.astype(int), nf - 1)
            fr = x - k
            an = a[1:nmaxs[i] + 1]
            E[i] = np.exp(t[i] / 2) * ((an * (1 - fr)) @ pf[k] + (an * fr) @ pf[k + 1])
        G = E.conj().T @ E * h
        Ts = 2 * np.pi * Lam / np.sqrt(N)
        zp, eps, q1, d1 = zeros_line(a, alpha, N, Ts)
        zm, eps2, q2, d2 = zeros_line(a.conj(), alpha, N, Ts)
        gam = np.concatenate([-zm[::-1], zp])
        B = min(Ts * 0.7, 60)
        tw = np.arange(-B, B, 0.1)
        S = np.abs(t) <= L
        FT = np.exp(1j * np.outer(tw, t[S])) @ E[S] * h
        dens = np.einsum("ij,ji->i", FT, np.linalg.solve(G, FT.conj().T)).real
        D = gam[:, None] - gam[None, :]
        Gz = np.where(np.abs(D) < 1e-12, 2 * L, 2 * np.sin(L * D) / np.where(np.abs(D) < 1e-12, 1, D))
        dd = tw[:, None] - gam[None, :]
        Uz = np.where(np.abs(dd) < 1e-9, 2 * L, 2 * np.sin(L * dd) / np.where(np.abs(dd) < 1e-9, 1, dd))
        dz = np.einsum("ij,ji->i", Uz, np.linalg.solve(Gz, Uz.T))
        gr = -gam[::-1]                                                  # control: the zeros of the dual function in the place of the zeros
        ddr = tw[:, None] - gr[None, :]
        Ur = np.where(np.abs(ddr) < 1e-9, 2 * L, 2 * np.sin(L * ddr) / np.where(np.abs(ddr) < 1e-9, 1, ddr))
        Dr = gr[:, None] - gr[None, :]
        Gr = np.where(np.abs(Dr) < 1e-12, 2 * L, 2 * np.sin(L * Dr) / np.where(np.abs(Dr) < 1e-12, 1, Dr))
        dr = np.einsum("ij,ji->i", Ur, np.linalg.solve(Gr, Ur.T))
        ev = np.linalg.eigvalsh(G)
        print("%s Lam %g c %.1f functions %d (last eigenvalue %.3f) T* %.1f zeros +: %d, -: %d, root number %s | count minus the gamma factor's %.2f, %.2f | not real part %.0e | first + %s first - %s | eig G %.3g..%.3g | grid points with cut sums %d | 2L %.3f, smallest defect density %.4f (%.0f s)" % (
            form, Lam, c, len(mu), lams[-1], Ts, len(zp), len(zm), np.round(eps, 4), d1, d2, max(q1[1], q2[1]), np.round(zp[:4], 3), np.round(zm[:4], 3), ev[0], ev[-1], cut, 2 * L, (2 * L - dens).min(), time.time() - t0), flush=True)
        pts = [zp[0], -zm[0], (zp[0] + zp[1]) / 2, zp[2], -zm[2], 0.0]
        for g0 in pts:
            if abs(g0) > B - 6:
                continue
            r = []
            for w in (0.3, 1.0, 2.0):
                gs = np.exp(-(tw - g0) ** 2 / (2 * w ** 2))
                I = lambda x: (gs * x).sum() * 0.1 / (2 * np.pi)
                r.append("w %.1f Def %.4f packet %.4f (%+.4f) dual's zeros %.4f" % (w, I(2 * L - dens), I(dz), I(2 * L - dens) - I(dz), I(dr)))
            print("    at %+.3f: %s" % (g0, " | ".join(r)), flush=True)


if __name__ == "__main__":
    run(sys.argv[1], [float(x) for x in sys.argv[2:]])
