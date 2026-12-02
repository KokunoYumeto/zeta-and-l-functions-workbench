r"""Theorem 1.6 of 'Connes's cutoff trace formula over number fields' for the zeta function (degree one, sharp prolate cutoff, two constraints): Delta^+(s) = det(1 - s(1-s) D^(1/2) C_g D^(1/2)), g = 1_(tau>0)/(tau^2 + 1/4),
against s(s-1) pi^(-s/2) Gamma(s/2) zeta(s), and against the same determinant for the projection onto the packet of the zeros |gamma| <= 2 pi Lambda^2.
Theta images from absorption_zeta.py of session 84594201. tau up to T1 by quadrature; beyond T1 the operator is taken to be S_L (trace L/(pi T1)).
fork 3, transcript 242d12d0, Claude Opus 5.5 at effort max, 1 December 2026.   usage: determinant_zeta.py LAMBDA ..."""
import importlib.util
import sys

import mpmath as mp
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
S = importlib.util.spec_from_file_location("az", "absorption_zeta.py")
az = importlib.util.module_from_spec(S)
S.loader.exec_module(az)


def xi0(s):
    s = mp.mpf(s)
    return float(s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s))


for Lam in [float(x) for x in sys.argv[1:]]:
    L, T, WT, Qz, cnt, lo = az.images(Lam)
    ins = T >= -L
    t, wt, Z = T[ins], WT[ins], Qz[ins]
    Ts = 2 * np.pi * Lam ** 2
    zs = []
    k = 1
    while True:
        g = float(mp.im(mp.zetazero(k)))
        if g > Ts:
            break
        zs.append(g)
        k += 1
    gam = np.concatenate([np.array(zs), -np.array(zs)])
    V, _ = np.linalg.qr(np.exp(-1j * np.outer(t, gam)) * np.sqrt(wt)[:, None])
    T1 = 1.5 * Ts
    xs, ws = [], []
    for a, b in zip([0, 2, 10, 40, 100], [2, 10, 40, 100, T1] if T1 > 100 else [2, 10, 40, T1, T1]):
        if b <= a:
            continue
        x, w = np.polynomial.legendre.leggauss(int(30 + (b - a) * L * 1.0))
        xs.append((x + 1) * (b - a) / 2 + a)
        ws.append(w * (b - a) / 2)
    tq, wq = np.concatenate(xs), np.concatenate(ws)
    g = 1 / (tq ** 2 + 0.25)
    B = np.exp(-1j * np.outer(t, tq)) * np.sqrt(wt)[:, None] * np.sqrt(g * wq / (2 * np.pi))[None, :]
    SS = B.conj().T @ B
    K1 = SS - (B.conj().T @ Z) @ (Z.conj().T @ B)
    K2 = (B.conj().T @ V) @ (V.conj().T @ B)
    e1, e2 = np.linalg.eigvalsh((K1 + K1.conj().T) / 2), np.linalg.eigvalsh((K2 + K2.conj().T) / 2)
    tail = L / (np.pi * T1)
    for s in (0.5, 2.0, 4.0):
        w = s * (1 - s)
        print("Lam %g 2L %.3f nodes %d %d s %.1f: Delta+ %.5f | packet %.5f | limit %.5f | trace %.5f packet %.5f sum over zeros %.5f" % (
            Lam, 2 * L, len(t), len(tq), s, np.prod(1 - w * e1) * np.exp(-w * tail), np.prod(1 - w * e2), xi0(s) if s != 0.5 else xi0(0.5), e1.sum() + tail, e2.sum(), float(mp.euler / 2 + 1 - mp.log(4 * mp.pi) / 2)), flush=True)
