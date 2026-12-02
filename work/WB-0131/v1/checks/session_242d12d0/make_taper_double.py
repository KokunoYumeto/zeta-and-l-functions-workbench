"""Makes taper_double.py from taper_direct.py (fork 3, transcript 242d12d0, Claude Opus 5.5 at effort max, 1 December 2026, 20:5x UTC): a test of the
first-order splitting at a double zero in Theorem 1.9 of the number-field paper (text 534158ffaa2f): f = L(s, chi_-4)^2, every zero double; the window
exp(1 - 1/(1 - x^2)) (in C_c^infinity) and cos^2 for comparison; the eigenvalues of the compression of i d/dt to the span of the first two eigenfunctions
against gamma -+ mu/Lw, mu = (M_0/2)(M_0 M_2 - M_1^2)^(-1/2), M_k = int w^2 x^k over [-1, 1], Lw the half-length of the window."""
import pathlib

H = pathlib.Path(__file__).resolve().parent
s = (H / "taper_direct.py").read_text(encoding="utf-8")
doc_end = s.index('"""', 3) + 3
s = ('r"""SPLITTING AT A DOUBLE ZERO (made by make_taper_double.py from taper_direct.py, fork 3, 1 December 2026). f = L(s, chi_-4)^2; windows bump and cos^2; '
     'the compression to the first two eigenfunctions against gamma -+ mu/Lw (Theorem 1.9, text 534158ffaa2f)."""' + s[doc_end:])
a = 'CASES["d2pole"] = [(1, 0.0), (5, 0.7)]\n'
assert s.count(a) == 1
s = s.replace(a, a + 'CASES["d2double"] = [(-4, 0.0), (-4, 0.0)]        # L(s, chi_-4)^2: every zero double (the kernel needs simple poles: not usable)\n'
              + 'CASES["d2near"] = [(-4, 1e-4), (-4, -1e-4)]     # L(s + i eps, chi_-4) L(s - i eps, chi_-4), eps = 1e-4: zeros in pairs 2e-4 apart\n')
assert s.count("                for M_ in (1, 2, 3):") == 1
s = s.replace("                for M_ in (1, 2, 3):", "                for M_ in (1, 2, 3, 4):")
s = s.replace('window cos^2 on |t| < L - %.1f: eigenvalues of D %s" % (cen, sig, rho,', 'window %s on |t| < L - %.1f (mu/Lw = %.4f): eigenvalues of D %s" % (cen, sig, wname, rho, mu_ / Lw,')
old_w = ("                w = np.where(ins, np.cos(np.pi * u / 2) ** 2, 0)\n"
         "                dw = np.where(ins, -np.pi / Lw * np.cos(np.pi * u / 2) * np.sin(np.pi * u / 2), 0)\n")
assert s.count(old_w) == 1
lines = s.split("\n")
i_w = next(i for i, x in enumerate(lines) if x == old_w.split("\n")[0])
i_end = next(i for i in range(i_w, len(lines)) if lines[i].startswith("def JOBS"))
body = lines[i_w + 2:i_end]
new = ["                for wname in ('bump', 'cos^2'):",
       "                    if wname == 'bump':",
       "                        uu_ = np.where(ins, u, 0.0)",
       "                        w = np.where(ins, np.exp(1 - 1 / np.clip(1 - uu_ ** 2, 1e-300, None)), 0)",
       "                        dw = np.where(ins, w * (-2 * uu_ / np.clip(1 - uu_ ** 2, 1e-300, None) ** 2) / Lw, 0)",
       "                        wx = lambda x_: np.exp(1 - 1 / (1 - x_ ** 2))",
       "                    else:",
       "                        w = np.where(ins, np.cos(np.pi * u / 2) ** 2, 0)",
       "                        dw = np.where(ins, -np.pi / Lw * np.cos(np.pi * u / 2) * np.sin(np.pi * u / 2), 0)",
       "                        wx = lambda x_: np.cos(np.pi * x_ / 2) ** 2",
       "                    xq_, wq_ = np.polynomial.legendre.leggauss(400)",
       "                    Mk = [float(np.sum(wq_ * wx(xq_) ** 2 * xq_ ** k)) for k in range(3)]",
       "                    mu_ = Mk[0] / 2 / np.sqrt(Mk[0] * Mk[2] - Mk[1] ** 2)"]
body = [("    " + x) if x.strip() else x for x in body]
lines = lines[:i_w] + new + body + lines[i_end:]
s = "\n".join(lines)
old_j = ("    g0 = order[0]\n"
         "    gap = np.sort(np.abs(order - g0))[1]\n"
         "    return [(g0, gap / 3.5), (g0, gap / 2.0)]\n")
assert s.count(old_j) == 1
s = s.replace(old_j, ("    u_ = np.unique(np.round(order, 2))\n"
                      "    g0 = u_[np.argmin(np.abs(u_))]\n"
                      "    gap = np.sort(np.abs(u_ - g0))[1]\n"
                      "    return [(g0, gap / 3.5)]\n"))
compile(s, "taper_double.py", "exec")
(H / "taper_double.py").write_text(s, encoding="utf-8")
print("written taper_double.py")
