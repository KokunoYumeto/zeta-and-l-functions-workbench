"""The completed L-function of y^2 = x^3 - Dx (squarefree D0 <= |D| <= D1, root number +1) on the critical line near the centre, Lambda(1 + it) = 2 sum a_n Re[x_n^(-1-it) Gamma(1+it, x_n)], and from it L''(E,1)/2; run by rank2_check_mine.py.
Statement: WB-0018.005.
Run: python -I -B critical_line_sign.py 700 1400
Expected output: printed values
Written by Claude Fable 5.2 (Anthropic) at effort max, 28-29 November 2026."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bsd_family as B  # noqa: E402

D0, D1 = int(sys.argv[1]), int(sys.argv[2])
VARPI = 2.62205755429211981
NMAX = int(2.6 * 8 * D1) + 1
B.init(D0, D1, 1)
fam, ls, fidx = B.G["fam"], B.G["ls"], B.G["fidx"]
nD = len(fam)
Dv = np.array([D for D, _, _, _ in fam], dtype=np.int64)
cv = np.array([c for _, _, c, _ in fam], dtype=np.float64)
wv = np.array([w for _, _, _, w in fam])
allp = B.primes_upto(NMAX)
P1 = allp[allp % 4 == 1]
AP = np.zeros((nD, len(P1)), dtype=np.int64)
for i, ap, bad in B.traces(P1, 1, ls, fam, fidx):
    AP[i] = ap
PP = {}
one = np.ones(nD, dtype=np.int64)
zero = np.zeros(nD, dtype=np.int64)
col = {int(p): j for j, p in enumerate(P1)}
for p in allp.tolist():
    badv = (Dv % p == 0)
    vals, pk = [], p
    if p == 2:
        while pk <= NMAX:
            vals.append(zero)
            pk *= p
    elif p % 4 == 3:
        k = 1
        while pk <= NMAX:
            vals.append(zero if k % 2 else np.where(badv, 0, (-p) ** (k // 2)).astype(np.int64))
            k += 1
            pk *= p
    else:
        a = AP[:, col[p]]
        prev, curv = one, np.where(badv, 0, a)
        while pk <= NMAX:
            vals.append(curv)
            prev, curv = curv, np.where(badv, 0, a * curv - p * prev)
            pk *= p
    pk = p
    for v in vals:
        PP[pk] = v
        pk *= p
spf = np.zeros(NMAX + 1, dtype=np.int64)
for p in allp.tolist():
    sl = spf[p::p]
    sl[sl == 0] = p
A = np.zeros((nD, NMAX + 1), dtype=np.float64)
A[:, 1] = 1.0
for n in range(2, NMAX + 1):
    p = int(spf[n])
    pk = p
    while n % (pk * p) == 0:
        pk *= p
    A[:, n] = PP[pk] * A[:, n // pk]


def cgamma(z):
    try:
        from scipy.special import gamma
        return complex(gamma(z))
    except ImportError:
        import mpmath
        return complex(mpmath.gamma(z))


def Cfun(t, x):
    """Re[x^(-1-it) Gamma(1+it, x)] for an array x > 0."""
    a = 1 + 1j * t
    term = np.ones_like(x, dtype=np.complex128) / a
    s = term.copy()
    for k in range(1, 400):
        term = term * x / (a + k)
        s += term
        if np.abs(term).max() < 1e-18 * np.abs(s).max():
            break
    lower = np.exp((a) * np.log(x) - x) * s            # gamma(a, x)
    upper = cgamma(a) - lower
    return (np.exp(-a * np.log(x)) * upper).real


n = np.arange(1, NMAX + 1, dtype=np.float64)
sqN = np.sqrt(cv) * np.abs(Dv)
Om = np.where(Dv > 0, 2 * VARPI, math.sqrt(2) * VARPI) / np.abs(Dv) ** 0.25
ts = [0.0, 0.01, 0.02, 0.04]
ev = np.nonzero(wv > 0)[0]
Z = np.zeros((len(ev), len(ts)))
for j, i in enumerate(ev):
    x = 2 * math.pi * n / sqN[i]
    for k, t in enumerate(ts):
        Z[j, k] = 2 * float((A[i, 1:] * Cfun(t, x)).sum())
# check at t = 0 against the closed form 2 sum a_n e^(-x)/x
i0 = ev[0]
x = 2 * math.pi * n / sqN[i0]
chk = 2 * float((A[i0, 1:] * np.exp(-x) / x).sum())
print("check of C(0, x) on the first curve: %.3e (difference from the closed form)" % abs(chk - Z[0, 0]))
L1 = Z[:, 0] * 2 * math.pi / sqN[ev]
zero_ = np.abs(L1 / Om[ev]) < 1e-5
print("curves with root number +1: %d; L(E,1) = 0: %d; not 0: %d" % (len(ev), int(zero_.sum()), int((~zero_).sum())))
print("\nL(E,1) not 0 (rank 0): sign of Lambda(1 + it) at t = 0.02:  + on %d, - on %d" % (
    int((Z[~zero_, 2] > 0).sum()), int((Z[~zero_, 2] <= 0).sum())))
zz = Z[zero_]
print("L(E,1) = 0 (rank >= 2):  sign of Lambda(1 + it) at t = 0.01, 0.02, 0.04:  - on %d, %d, %d of %d" % (
    int((zz[:, 1] < 0).sum()), int((zz[:, 2] < 0).sum()), int((zz[:, 3] < 0).sum()), len(zz)))
# second derivative: Lambda(1+it) = -Lambda''(1) t^2/2 + O(t^4);  L''(1)/2 = -(2 pi/sqrt N) Lambda(1+it)/t^2
iz = ev[zero_]
est = np.array([-zz[:, k] / ts[k] ** 2 * 2 * math.pi / sqN[iz] for k in (1, 2, 3)])   # estimates of L''(1)/2
rich = (4 * est[0] - est[1]) / 3                                                    # removes the t^2 correction
odd = np.array([sum(1 for l in set(f) if l != 2) for _, f, _, _ in fam])
lead = rich / Om[iz] * 4 / 2.0 ** odd[iz]
print("\nrank >= 2 curves: L''(E,1)/2 from t = 0.01, 0.02, 0.04 and extrapolated (first five):")
for q in range(min(5, len(iz))):
    print("   D = %6d   %.5f  %.5f  %.5f  ->  %.5f      (L''/2)/Omega * 4/2^(odd primes) = %.4f" % (
        Dv[iz[q]], est[0, q], est[1, q], est[2, q], rich[q], lead[q]))
print("   all %d: L''(E,1)/2 > 0 on %d; smallest %.4f, median %.4f, largest %.4f" % (
    len(iz), int((rich > 0).sum()), rich.min(), np.median(rich), rich.max()))
print("   (L''/2)/Omega * 4/2^(odd primes) = Regulator * |Sha| * c_2 under BSD: smallest %.3f, median %.3f, largest %.3f" % (
    lead.min(), np.median(lead), lead.max()))
small = np.nonzero(lead < 0.5)[0]
print("   curves where it is below 0.5 (candidates for rank >= 4 or a very small regulator):",
      [(int(Dv[iz[q]]), round(float(lead[q]), 4)) for q in small][:10])
