"""taper_direct.py from absorption_direct.py (same theta images, smooth edge) with the tapered operator w C_phi (1 - Q) C_phi w in the place of the sharp window (fork 3, Claude Opus 5.5 at effort max, 1 December 2026)"""
import ast
import pathlib

H = pathlib.Path(__file__).resolve().parent
s = (H / "absorption_direct.py").read_bytes().decode("utf-8").replace("\r\n", "\n")
i = s.index("        Ts = 2 * np.pi * (Lam ** 2 / N) ** (1 / d)\n        gam = ")
head = s[:i]
BLOCK = '''        Zf = E @ np.linalg.inv(np.linalg.cholesky(G)).conj().T * np.sqrt(h)      # orthonormal columns on the whole grid
        print("%s Lam %g L %.3f c %.1f delta %.3f functions %d of %.1f | left of -L %.1e" % (name, Lam, L, c, delta, mm, c / np.pi, out), flush=True)
        order = zall[np.argsort(np.abs(zall))]
        for cen, sig in JOBS(order):
            for rho in (0.3, 0.6):
                Lw = L - rho
                u = np.clip(t / Lw, -1, 1)
                ins = np.abs(t) < Lw
                w = np.where(ins, np.cos(np.pi * u / 2) ** 2, 0)
                dw = np.where(ins, -np.pi / Lw * np.cos(np.pi * u / 2) * np.sin(np.pi * u / 2), 0)
                x, v = np.polynomial.legendre.leggauss(300)
                tq, wq = cen + 7 * sig * x, 7 * sig * v
                phi = np.exp(-(tq - cen) ** 2 / (2 * sig ** 2))
                F_ = np.exp(-1j * np.outer(t, tq)) * np.sqrt(h * wq / (2 * np.pi))[None, :]
                FZ = F_.conj().T @ Zf
                core = np.eye(len(tq)) - FZ @ FZ.conj().T
                Y = phi[:, None] * (F_.conj().T * w[None, :])
                e, Uu = np.linalg.eigh((core + core.conj().T) / 2)
                rt = (Uu * np.sqrt(np.clip(e, 0, None))) @ Uu.conj().T
                la, R_ = np.linalg.eigh(rt @ (Y @ Y.conj().T) @ rt)
                la, R_ = la[::-1], R_[:, ::-1]
                print("    phi centred at %.3f, sigma %.2f, window cos^2 on |t| < L - %.1f: eigenvalues of D %s" % (cen, sig, rho, " ".join("%.1e" % q for q in la[:8])))
                near = order[np.argsort(np.abs(order - cen))]
                for M_ in (1, 2, 3):
                    pp = rt @ R_[:, :M_] / np.sqrt(la[:M_])
                    V_ = F_ @ (phi[:, None] * pp)
                    dV = F_ @ ((-1j * tq * phi)[:, None] * pp)
                    vv, dv = w[:, None] * V_, dw[:, None] * V_ + w[:, None] * dV
                    Gg = vv.conj().T @ vv
                    Aa = vv.conj().T @ (1j * dv)
                    g_, X_ = np.linalg.eigh((Gg + Gg.conj().T) / 2)
                    X_ = X_ / np.sqrt(g_)
                    ev = np.linalg.eigvalsh(X_.conj().T @ ((Aa + Aa.conj().T) / 2) @ X_)
                    tg = np.sort(near[:M_])
                    print("      M %d: %s | zeros %s | differences %s" % (M_, " ".join("%.5f" % q for q in ev), " ".join("%.5f" % q for q in tg), " ".join("%+.1e" % q for q in ev - tg)), flush=True)


def JOBS(order):
    g0 = order[0]
    gap = np.sort(np.abs(order - g0))[1]
    return [(g0, gap / 3.5), (g0, gap / 2.0)]


if __name__ == "__main__":
    run(sys.argv[1], float(sys.argv[2]), [float(x) for x in sys.argv[3:]])
'''
t = head + BLOCK
t = t.replace("\"\"\"Copy of smooth_edge_test.py", "\"\"\"TAPERED WINDOW (made by make_taper_direct.py from absorption_direct.py, fork 3, 1 December 2026, 18:38 UTC). Copy of smooth_edge_test.py", 1) if "\"\"\"Copy of smooth_edge_test.py" in t else t
ast.parse(t)
(H / "taper_direct.py").write_bytes(t.encode("utf-8"))
print("ok", len(t))
