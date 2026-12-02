"""Finite-window comparison for the cutoff theorem: the trace of V(h) on the projection onto the span of the zero exponentials exp(-i gamma t) on the window [-L, L], |gamma| <= T.
The theorem's lower bound says the theta image is asymptotically orthogonal to every fixed such packet; at a finite window this projection is the natural non-asymptotic value of
the defect 2 L h(0) - Tr(Q V(h)), which cutoff_numeric.py computes from the theta images without any zero. Claude Opus 5.5 at effort max, 1 December 2026."""
import sys

import mpmath as mp
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")


def zeros(name, T):
    if name == "1":
        out = []
        k = 1
        while True:
            g = float(mp.zetazero(k).imag)
            if g > T:
                return np.array(out)
            out.append(g)
            k += 1
    chi = {"-4": [0, 1, 0, -1], "-3": [0, 1, -1], "5": [0, 1, -1, -1, 1], "8": [0, 1, 0, -1, 0, -1, 0, 1]}[name]
    q = len(chi)
    a = 0 if chi[-1] == 1 else 1
    mp.mp.dps = 20

    def Z(t):
        s = mp.mpc(0.5, t)
        lam = (mp.mpf(q) / mp.pi) ** ((s + a) / 2) * mp.gamma((s + a) / 2) * mp.dirichlet(s, chi)
        return float(mp.re(lam) / abs((mp.mpf(q) / mp.pi) ** ((s + a) / 2) * mp.gamma((s + a) / 2)))

    ts = np.arange(0.5, T, 0.1)
    v = [Z(t) for t in ts]
    out = []
    for i in range(len(ts) - 1):
        if v[i] * v[i + 1] < 0:
            lo, hi, fl = ts[i], ts[i + 1], v[i]
            for _ in range(40):
                m = (lo + hi) / 2
                fm = Z(m)
                if fm * fl > 0:
                    lo, fl = m, fm
                else:
                    hi = m
            out.append((lo + hi) / 2)
    return np.array(out)


def model(g, L, sg, tol=1e-10):
    f = np.concatenate([-g[::-1], g])
    d = f[:, None] - f[None, :]
    G = 2 * L * np.sinc(d * L / np.pi)
    # K_ij = int int_{[-L,L]^2} h(t-s) e^{i f_i t} e^{-i f_j s} dt ds, by Gauss-Legendre
    n = int(200 + 2 * L * f.max())
    y, w = np.polynomial.legendre.leggauss(n)
    t, w = y * L, w * L
    E = np.exp(1j * f[:, None] * t[None, :]) * np.sqrt(w)[None, :]
    H = np.exp(-(t[:, None] - t[None, :]) ** 2 / (2 * sg * sg)) * np.sqrt(w)[:, None] * np.sqrt(w)[None, :]
    U, S, V = np.linalg.svd(E.conj().T, full_matrices=False)
    keep = S > tol * S[0]
    B = U[:, keep]
    return float(np.real(np.sum(B.conj() * (H @ B)))), int(keep.sum())


if __name__ == "__main__":
    name = sys.argv[1]
    q = {"1": 1, "-4": 4, "-3": 3, "5": 5, "8": 8}[name]
    Lams = list(map(float, sys.argv[2:]))
    g = zeros(name, 2 * np.pi * max(Lams) ** 2 / q * 1.05)
    print("chi", name, "zeros found", len(g), "up to", g[-1])
    for Lam in Lams:
        L = np.log(Lam)
        T = 2 * np.pi * Lam ** 2 / q
        gg = g[g <= T]
        for frac in (0.6, 0.8, 1.0):
            h = gg[gg <= frac * T]
            r = [model(h, L, s)[0] for s in (0.25, 0.2, 0.15, 0.1)]
            print(f"Lam={Lam}  zeros up to {frac * T:.1f} ({len(h)}): {[round(v, 6) for v in r]}", flush=True)
