"""The theorem for a periodic sequence with no symmetry at all: q = 7, odd, a = (1, .5+.3i, -.7, .7, -.5-.3i, -1) (n = 1..6).  No Euler product, no Hardy function: its zeros are not symmetric about the
critical line and (generically) none lies on it.  Compared: the defect density of the projections (theta images of the selected prolate functions, full Gram matrix) with the projection on the window exponentials
exp(conj(z) t), z = rho - 1/2, over ALL zeros with |Im rho| <= T* = 2 pi Lam^2/q, found by Newton's method and counted by the argument principle.  Fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026."""
import sys
import time

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
src = open("dh_test.py", encoding="utf-8").read().split("\nK5 = ")[0]
exec(compile(src, "head", "exec"))
src2 = open("dh_test.py", encoding="utf-8").read()
i, j = src2.index("def density_zero"), src2.index("def theta_density")
exec(compile(src2[i:j], "dens", "exec"))
Q = 7
A = {1: 1 + 0j, 2: 0.5 + 0.3j, 3: -0.7 + 0j, 4: 0.7 + 0j, 5: -0.5 - 0.3j, 6: -1 + 0j}


def f_s(s):
    s = np.atleast_1d(np.asarray(s, dtype=complex))
    N = int(np.abs(s.imag).max() / 3) + 40
    v = np.zeros(s.shape, dtype=complex)
    for a, c in A.items():
        v += c * F["hurwitz"](s, a / Q, N)
    return np.exp(-s * np.log(float(Q))) * v


def f_sd(s):
    h = 1e-5
    v = f_s(np.concatenate([s, s + h, s - h]))
    n = len(s)
    return v[:n], (v[n:2 * n] - v[2 * n:]) / (2 * h)


def all_zeros(T):
    found = []
    for t0 in np.arange(-T - 1, T + 1, 12.0):
        sg = np.linspace(-0.9, 1.9, 9)
        tg = np.arange(t0, t0 + 12.0, 0.22)
        s = (sg[:, None] + 1j * tg[None, :]).ravel()
        for _ in range(30):
            v, d = f_sd(s)
            st = v / d
            st = np.where(np.abs(st) > 0.4, 0.4 * st / np.abs(st), st)
            s = s - st
            s = np.where((np.abs(s.real) > 6) | (np.abs(s.imag - t0 - 6) > 30), 0.5 + 1j * (t0 + 6) + 0.01 * (s - s.real.mean()), s)
            if np.abs(st).max() < 1e-12:
                break
        v, d = f_sd(s)
        good = s[(np.abs(v / d) < 1e-9) & (np.abs(s.real - 0.5) < 4)]
        for z in good:
            if abs(z.imag) <= T and not (abs(z.imag) < 1e-6 and abs(z.real + round(-z.real)) < 1e-6 and z.real < -0.5):
                if not any(abs(z - w) < 1e-6 for w in found):
                    found.append(complex(z))
    return np.array(sorted(found, key=lambda z: z.imag))


def count(T, lo=-0.95, hi=4.0):
    """number of zeros in lo < Re s < hi, |Im s| < T by the argument principle (the trivial zero at -1 is outside)"""
    def seg(p, q_):
        n = int(abs(q_ - p) * 60) + 50
        s = p + (q_ - p) * np.linspace(0, 1, n)
        v = np.concatenate([f_s(s[k:k + 2000]) for k in range(0, n, 2000)])
        return np.angle(v[1:] / v[:-1]).sum()
    P = [complex(lo, -T), complex(hi, -T), complex(hi, T), complex(lo, T), complex(lo, -T)]
    return sum(seg(P[k], P[k + 1]) for k in range(4)) / (2 * np.pi)


def theta_density(Lam, lo, hi, h=0.15, tmax_factor=14):
    c = Lam ** 2 / Q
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
        w = F["mellin_legendre"](kk, tb) @ coef * (Lam ** (0.5 + 1j * tb) * F["Lhalf"](tb, Q, A))[:, None]
        G += w.conj().T @ w * h / (2 * np.pi)
        m = (tb >= lo) & (tb < hi)
        if m.any():
            keep.append(w[m])
            kt.append(tb[m])
    psiL = coef.sum(axis=0)
    ms = sum(abs(x) ** 2 for x in A.values()) / Q
    a0 = 2 * 0.5772156649 + np.log(Q / (2 * np.pi)) + np.log(7) / 3
    Te = np.abs(tau).max() + h / 2
    G += Lam * np.outer(psiL.conj(), psiL) * 2 * ms * ((np.log(Te) + 1) + a0) / Te / (2 * np.pi)
    W = np.vstack(keep)
    dens = np.einsum("ij,ji->i", W, np.linalg.solve(G, W.conj().T)).real
    return np.concatenate(kt), dens, d, np.linalg.eigvalsh(G)


for Lam in [float(x) for x in sys.argv[1:]] or [9.0, 13.0, 18.0]:
    t0 = time.time()
    L = np.log(Lam)
    c = Lam ** 2 / Q
    Ts = 2 * np.pi * c
    zz = all_zeros(Ts)
    al = zz.real - 0.5
    print("Lam %g  c %.1f  T* %.1f  zeros found %d, argument principle %.2f ; |alpha| from %.4f to %.4f, to the right of 1/2: %d, to the left: %d  (%.0f s)" % (Lam, c, Ts, len(zz), count(Ts), np.abs(al).min(), np.abs(al).max(), (al > 0).sum(), (al < 0).sum(), time.time() - t0), flush=True)
    tau, dens, d, ev = theta_density(Lam, -50, 50)
    print("   functions %d, eigenvalues of the Gram matrix %.3g .. %.3g, smallest defect density %.4f of 2L = %.4f" % (d, ev[0], ev[-1], (2 * L - dens).min(), 2 * L))
    z = [complex(a, t) for a, t in zip(al, zz.imag)]
    dz = density_zero(z, L, tau)
    don = density_zero([complex(1e-7 * (k % 3), t) for k, (a, t) in enumerate(zip(al, zz.imag))], L, tau)          # the same ordinates, moved to the line
    h = 0.15
    for g0 in (-30.0, -10.0, 5.0, 20.0, 35.0):
        row = []
        for w in (0.4, 1.5):
            gs = np.exp(-(tau - g0) ** 2 / (2 * w ** 2))
            I = lambda x: (gs * x).sum() * h / (2 * np.pi)
            xs = np.linspace(g0 - 12 * w, g0 + 12 * w, 6001)
            ga = np.exp(-(xs - g0) ** 2 / (2 * w ** 2))
            lim = sum(np.trapezoid(ga * abs(a) / np.pi / ((xs - t) ** 2 + a * a), xs) if abs(a) > 3e-3 else np.exp(-(t - g0) ** 2 / (2 * w ** 2)) for a, t in zip(al, zz.imag))
            row.append("width %.1f Def %.4f packet %.4f (%+.4f) on-line %.4f (%+.4f) limit %.4f" % (w, I(2 * L - dens), I(dz), I(2 * L - dens) - I(dz), I(don), I(2 * L - dens) - I(don), lim))
        print("   at %5.1f: %s" % (g0, " | ".join(row)), flush=True)
