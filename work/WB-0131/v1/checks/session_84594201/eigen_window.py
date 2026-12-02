r"""Independent test of Theorem 1.9 of "Connes's cutoff trace formula over number fields" (fork 3's text 9cd9b7dde6ef): for zeta, a SMOOTH cutoff in time
(the theorem covers smooth and sharp cutoffs; with a smooth one the theta images have no sawtooth tail below -L, so the full-line Gram is easy),
D = w_L C_phi (1 - Q) C_phi w_L, its largest eigenvalues, and the eigenvalues of the compression of i d/dt to the span of the first eigenfunctions.
Main (84594201, Claude Opus 5.5 at effort max), 1 December 2026. Written from the paper's definitions (Section 1.2), not from fork 3's programs.

Definitions used: even functions, band [-Lambda, Lambda] for the transform with e^{-2 pi i u xi} (zeta: d = 1, N = 1, R = Lambda, c = 2 pi Lambda^2);
B_R p B_R on PW_R in the basis of the band-limited prolate functions Psi_m (Psi_m restricted to [-Lambda, Lambda] is chi_m phi_m); N_Lambda = its eigenvectors
with eigenvalue > nu; constraints I(p w) = 0 and w(0) = 0 (= I(K w) = 0 up to a factor); E psi(t) = e^{t/2} sum_n psi(n e^t); Q = projection onto E(p N^0) in
L^2(R, dt), Gram on [-L - T, L] (E(pw) = 0 for t > L; below -L - T it is negligible, printed); C_phi the multiplier phi(tau) = exp(-(tau - tau0)^2/(2 sig^2)),
kernel (sig/sqrt(2 pi)) exp(-sig^2 t^2/2) exp(-i tau0 t); i d/dt of the eigenfunctions from v = w_L g / lambda exactly (g a sum of kernels).
usage: eigen_window.py Lambda [delta] [window: cos2|bump] [nkeep]"""
import sys

import numpy as np

sys.path.insert(0, "connes_check_main")
import ccd_eigen as C  # noqa: E402  (prolate functions and Legendre values, checked against Connes and Consani's table)

sys.stdout.reconfigure(encoding="utf-8")
ZEROS = [14.134725141734693, 21.022039638771555, 25.010857580145688, 30.424876125859513]


def step(y):
    f = lambda z: np.where(z > 0, np.exp(-1 / np.maximum(z, 1e-300)), 0.0)
    return f(y) / (f(y) + f(1 - y))


def run(Lam, delta=0.3, window="cos2", nkeep=3, nu=0.5, T=2.0, rho=0.3, tau0=14.1, sig=4.0, dt=None):
    lam = Lam
    L = np.log(lam)
    mu = lam * lam
    dt = dt or min(0.004, 0.45 * np.pi / (2 * np.pi * mu * 1.15))
    deg = int(40 + 4 * mu + 20)
    c, n, v = C.prolate(lam, deg)
    y, w = C.gl(int(200 + 12 * mu))
    Bm = C.legendre_even(n, y) @ v
    K = np.sinc(2 * mu * (y[:, None] - y[None, :])) * 2 * mu
    mm = min(int(2 * mu + 60), v.shape[1])
    chi2 = np.einsum("im,i,ij,j,jm->m", Bm[:, :mm], w, K, w, Bm[:, :mm])
    keep = chi2 > 1e-14
    mm = int(np.sum(keep))
    chi = np.sqrt(np.clip(chi2[:mm], 0, None))
    p = lambda x: np.where(np.abs(x) <= 1 - delta, 1.0, step((1 - np.abs(x)) / delta)) * (np.abs(x) < 1)
    # matrix of B p B in the Psi basis
    M = (chi[:, None] * chi[None, :]) * ((Bm[:, :mm] * (w * p(y))[:, None]).T @ Bm[:, :mm])
    kap, a = np.linalg.eigh(M)
    sel = kap > nu
    A = a[:, sel] * chi[:, None]                                   # coefficients of p w on the phi_m (times p)
    # constraints: integral of p w over [-1, 1] and w(0)
    f0 = (C.legendre_even(n, np.array([0.0])) @ v[:, :mm])[0]
    Ip = (w * p(y)) @ Bm[:, :mm]
    cons = np.array([Ip @ A, f0 @ A])
    cons /= np.linalg.norm(cons, axis=1)[:, None]
    Nsp = np.linalg.svd(cons)[2][2:].T
    A = A @ Nsp                                                    # columns: constrained p w (coefficients on phi_m; multiply by p)
    k = A.shape[1]
    # theta images on t in [-L - T, L]
    t = np.arange(-L - T, L + 1e-12, dt)
    F = np.zeros((len(t), k))
    nmax = int(lam * np.exp(L + T)) + 1
    # p w on a fine grid of [0, 1], then a cubic spline (checked against direct values below)
    from scipy.interpolate import CubicSpline
    xg = np.linspace(0, 1, int(4000 * np.sqrt(mu)) + 1)
    Gx = np.vstack([(C.legendre_even(n, xg[i:i + 4000]) @ v[:, :mm]) @ A for i in range(0, len(xg), 4000)]) * p(xg)[:, None]
    spl = CubicSpline(xg, Gx, axis=0)
    xt = np.random.default_rng(1).uniform(0, 1, 200)
    sp_err = np.abs(spl(xt) - ((C.legendre_even(n, xt) @ v[:, :mm]) @ A) * p(xt)[:, None]).max() / np.abs(Gx).max()
    for m in range(1, nmax + 1):
        x = m * np.exp(t) / lam
        idx = x < 1
        if not idx.any():
            continue
        F[idx] += spl(x[idx])
    F *= np.exp(t / 2)[:, None]
    tail = np.sqrt(np.sum(np.abs(F[t < -L - T + 0.5]) ** 2, axis=0) / np.sum(np.abs(F) ** 2, axis=0))
    # output grid: extend to the right of L (E = 0 there)
    tr = np.arange(t[-1] + dt, L - rho + 2.0, dt)
    tt = np.concatenate([t, tr])
    Ff = np.vstack([F, np.zeros((len(tr), k))])
    U, sv, _ = np.linalg.svd(Ff, full_matrices=False)
    U = U[:, sv > sv[0] * 1e-13]
    # window grid
    s = np.arange(-(L - rho), L - rho + 1e-12, dt)
    a_ = L - rho
    if window == "cos2":
        wl = np.cos(np.pi * s / (2 * a_)) ** 2
        dwl = -np.pi / a_ * np.cos(np.pi * s / (2 * a_)) * np.sin(np.pi * s / (2 * a_))
    else:   # C-infinity bump exp(1 - 1/(1 - x^2))
        x = s / a_
        q = np.clip(1 - x * x, 1e-300, None)
        wl = np.where(np.abs(x) < 1, np.exp(1 - 1 / q), 0.0)
        dwl = np.where(np.abs(x) < 1, wl * (-2 * x / q ** 2) / a_, 0.0)
    kern = lambda d: sig / np.sqrt(2 * np.pi) * np.exp(-sig * sig * d * d / 2) * np.exp(-1j * tau0 * d)
    Dk = tt[:, None] - s[None, :]
    Kts = kern(Dk)
    Amat = Kts * wl[None, :] * dt
    Y = Amat - U @ (U.conj().T @ Amat)                             # (1 - Q) A
    Dop = Amat.conj().T @ Y
    Dop = (Dop + Dop.conj().T) / 2
    ev, V = np.linalg.eigh(Dop)
    order = np.argsort(ev)[::-1]
    ev, V = ev[order], V[:, order]
    V = V / np.sqrt(dt)
    out = "Lambda = %g (L = %.4f), delta = %.2f, window %s, nu = %.2f: %d constrained functions, dt = %.4f; tail share below -L-T+0.5: max %.1e; spline error %.1e\n" % (
        Lam, L, delta, window, nu, k, dt, tail.max(), sp_err)
    out += "  eigenvalues of D: " + " ".join("%.3e" % e for e in ev[:6]) + "\n"
    out += "  predicted phi(gamma)^2 (1/2L) int w_L^2: " + " ".join("%.3e" % (np.exp(-(g - tau0) ** 2 / sig ** 2) * np.sum(wl ** 2) * dt / (2 * L)) for g in ZEROS[:4]) + "\n"
    dk = lambda d: (-sig * sig * d - 1j * tau0) * kern(d)
    for r in range(1, nkeep + 1):
        Vr = V[:, :r]
        Yr = Y @ Vr                                                # (1 - Q) A v
        g = (Kts.conj().T @ Yr) * dt
        gp = (-dk(Dk).conj().T @ Yr) * dt
        vr = wl[:, None] * g / ev[:r][None, :]
        dvr = (dwl[:, None] * g + wl[:, None] * gp) / ev[:r][None, :]
        H = (vr.conj().T @ (1j * dvr)) * dt
        G = (vr.conj().T @ vr) * dt
        lam_c = np.sort(np.linalg.eigvals(np.linalg.solve(G, H)).real)
        out += "  compression to the first %d: %s   (gram err %.1e)\n" % (r, " ".join("%.7f" % q for q in lam_c), np.abs(G - np.eye(r)).max())
    out += "  zeros: " + " ".join("%.7f" % g for g in ZEROS[:nkeep])
    print(out, flush=True)


if __name__ == "__main__":
    Lam = float(sys.argv[1])
    delta = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
    window = sys.argv[3] if len(sys.argv) > 3 else "cos2"
    nkeep = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    run(Lam, delta, window, nkeep)
