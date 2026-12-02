"""Off-line zeros, tested where they exist: the Davenport-Heilbronn function (period 5, coefficients 1, k, -k, -1, 0, k = (sqrt(10 - 2 sqrt 5) - 2)/(sqrt 5 - 1); functional equation of an odd
real primitive character modulo 5; zeros off the line, the first at 0.8085 + 85.699 i).  Its theta map has both exact supports of E_CONNES_1_Q (Poisson on both sides, R = Lam/5); only the Gram bound
(Moebius) is not proved for it.  Question: does the defect density of the same projections show, at 85.7, the packet of the off-line pair (exponentials exp(conj(z) t), z = +-.3085 + 85.699 i),
and not a double zero on the line, nor nothing?  Fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026."""
import sys
import time

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
import importlib.util
sp = importlib.util.spec_from_file_location("fc", "freq_check.py")
src = open(sp.origin, encoding="utf-8").read()
src = src[:src.index("\nfor name, Lams in")] if "\nfor name, Lams in" in src else src.split("\nrun(")[0].split("\nif __name__")[0]
F = {}
exec(compile(src, "freq_check_functions", "exec"), F)
K5 = (np.sqrt(10 - 2 * np.sqrt(5)) - 2) / (np.sqrt(5) - 1)
CH = {1: 1 + 0j, 2: K5 + 0j, 3: -K5 + 0j, 4: -1 + 0j}


def f_s(s):
    s = np.atleast_1d(np.asarray(s, dtype=complex))
    N = int(np.abs(s.imag).max() / 3) + 40
    v = np.zeros(s.shape, dtype=complex)
    for a, c in CH.items():
        v += c * F["hurwitz"](s, a / 5, N)
    return np.exp(-s * np.log(5.0)) * v


def zeros_all(T):
    g = F["zeros"](5, CH, 1, T)
    # candidates for zeros off the line: local minima of |Z| without a sign change
    step = 0.02
    tau = np.arange(0.0, T + 2, step) + 0.0041
    A = np.abs(F["Lhalf"](tau, 5, CH))
    off = []
    i = np.where((A[1:-1] < A[:-2]) & (A[1:-1] < A[2:]))[0] + 1
    gp = g[g > 0]
    for j in i:
        if len(gp) and np.abs(gp - tau[j]).min() < 0.03:
            continue
        for dl in (0.05, 0.15, 0.3):
            s = complex(0.5 + dl, tau[j])
            ok = False
            for _ in range(40):
                h = 1e-5
                v = f_s([s, s + h, s - h])
                d = (v[1] - v[2]) / (2 * h)
                st = v[0] / d
                if abs(st) > 0.5:
                    st *= 0.5 / abs(st)
                s = s - st
                if abs(st) < 1e-11:
                    ok = True
                    break
            if ok and s.real > 0.5 + 1e-5 and 0 < s.imag < T + 2 and not any(abs(s - o) < 1e-6 for o in off):
                off.append(s)
    off = [o for o in off if o.imag <= T]
    th = np.angle(1)
    return g, sorted(off, key=lambda z: z.imag)


def count_smooth(T):
    """main term of the number of zeros with 0 < gamma <= T (odd character, conductor 5): theta(T)/pi, theta = Im log Gamma((3/2 + iT)/2) + (T/2) log(5/pi)"""
    from scipy.special import loggamma
    return (loggamma(complex(0.75, T / 2)).imag + T / 2 * np.log(5 / np.pi)) / np.pi


def density_zero(zs, L, tau):
    z = np.array(zs)
    sc = np.exp(-np.abs(z.real) * L)
    D = z[:, None] + z.conj()[None, :]
    G = np.where(np.abs(D) < 1e-13, 2 * L, 2 * np.sinh(D * L) / np.where(np.abs(D) < 1e-13, 1, D)) * sc[:, None] * sc[None, :]
    E = z.conj()[None, :] + 1j * tau[:, None]
    V = np.where(np.abs(E) < 1e-13, 2 * L, 2 * np.sinh(E * L) / np.where(np.abs(E) < 1e-13, 1, E)) * sc[None, :]
    # projection kernel: sum V_w (G^-1)_{wz} conj(V_z), G_{zw} = <v_z, v_w>
    return np.einsum("ij,ji->i", V, np.linalg.solve(G, V.conj().T)).real


def theta_density(Lam, lo, hi, h=0.15, tmax_factor=14):
    c = Lam ** 2 / 5
    C = 2 * np.pi * c
    nmax = int(np.floor(4 * c + 1e-12))
    kk, V = F["prolate"](C, nmax, 1)
    coef = V * np.sqrt(kk + 0.5)[:, None] * np.sqrt(2.0 / Lam)
    d = coef.shape[1]
    Tmax = max(tmax_factor * 2 * np.pi * c, 1500.0)
    tau = np.arange(-int(Tmax / h), int(Tmax / h) + 1) * h + 0.037
    G = np.zeros((d, d), dtype=complex)
    keep, kt = [], []
    for i in range(0, len(tau), 3000):
        tb = tau[i:i + 3000]
        w = F["mellin_legendre"](kk, tb) @ coef * (Lam ** (0.5 + 1j * tb) * F["Lhalf"](tb, 5, CH))[:, None]
        G += w.conj().T @ w * h / (2 * np.pi)
        m = (tb >= lo) & (tb < hi)
        if m.any():
            keep.append(w[m])
            kt.append(tb[m])
    psiL = coef.sum(axis=0)
    A = (2 + 2 * K5 ** 2) / 5
    a0 = 2 * 0.5772156649 + np.log(5) / 2 + np.log(5 / (2 * np.pi))
    Te = np.abs(tau).max() + h / 2
    G += Lam * np.outer(psiL.conj(), psiL) * 2 * A * ((np.log(Te) + 1) + a0) / Te / (2 * np.pi)
    W = np.vstack(keep)
    dens = np.einsum("ij,ji->i", W, np.linalg.solve(G, W.conj().T)).real
    ev = np.linalg.eigvalsh(G)
    return np.concatenate(kt), dens, d, ev


def main(Lams, g0=85.699348):
    for Lam in Lams:
        t0 = time.time()
        L = np.log(Lam)
        c = Lam ** 2 / 5
        Ts = 2 * np.pi * c
        g, off = zeros_all(Ts)
        print("Lam %g  c %.1f  T* %.1f  zeros on the line %d, off the line (beta > 1/2, gamma > 0) %d: %s" % (Lam, c, Ts, len(g), len(off), [complex(round(o.real, 5), round(o.imag, 5)) for o in off]))
        n = (g > 0).sum() + 2 * len(off)
        print("   count with 0 < gamma <= T*: %d, main term %.2f" % (n, count_smooth(Ts)))
        tau, dens, d, ev = theta_density(Lam, g0 - 26, g0 + 26)
        print("   functions %d, eigenvalues of the Gram matrix %.3g .. %.3g   (%.0f s)" % (d, ev[0], ev[-1], time.time() - t0))
        on = [1j * x for x in g]
        pairs = []
        for o in off:
            a, y = o.real - 0.5, o.imag
            pairs += [complex(a, y), complex(-a, y), complex(a, -y), complex(-a, -y)]
        first = [p for p in pairs if abs(abs(p.imag) - g0) < 0.01]
        rest = [p for p in pairs if p not in first]
        dm = density_zero(on + pairs, L, tau)
        e = 0.004
        dbl = density_zero(on + rest + [1j * (g0 + e), 1j * (g0 - e), 1j * (-g0 + e), 1j * (-g0 - e)], L, tau)
        none = density_zero(on + rest, L, tau)
        one = density_zero(on + rest + [1j * g0, -1j * g0], L, tau)
        h = 0.15
        for w in (0.2, 0.4, 0.8, 1.6, 3.2):
            gs = np.exp(-(tau - g0) ** 2 / (2 * w ** 2))
            I = lambda x: (gs * x).sum() * h / (2 * np.pi)
            lim = 0.0
            zz = np.linspace(-1, 1, 1)
            # limit: Dirac masses on the line and Poisson kernels of the pairs near
            xs = np.linspace(g0 - 12 * w, g0 + 12 * w, 4001)
            ga = np.exp(-(xs - g0) ** 2 / (2 * w ** 2))
            lim = np.exp(-(g - g0) ** 2 / (2 * w ** 2)).sum()
            for p in pairs:
                a = abs(p.real)
                lim += np.trapezoid(ga * a / np.pi / ((xs - p.imag) ** 2 + a * a), xs)
            print("   width %.1f  Def %.4f | off-line packet %.4f (Def - it %+.4f) | double zero on the line %.4f (%+.4f) | one zero %.4f (%+.4f) | no zero there %.4f (%+.4f) | limit %.4f" % (
                w, I(2 * L - dens), I(dm), I(2 * L - dens) - I(dm), I(dbl), I(2 * L - dens) - I(dbl), I(one), I(2 * L - dens) - I(one), I(none), I(2 * L - dens) - I(none), lim), flush=True)
        print("   smallest value of the defect density in the window: %.4f (of 2L = %.4f)" % ((2 * L - dens).min(), 2 * L))


if __name__ == "__main__":
    main([float(x) for x in sys.argv[1:]] or [11.0, 14.0])
