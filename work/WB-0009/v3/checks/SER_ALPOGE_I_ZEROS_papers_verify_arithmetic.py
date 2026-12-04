"""Arithmetic Weil compression verifier, revision of 1 December 2026.
AI-produced. Reuses the authors' independently written hat-kernel evaluator,
with fresh execution, structural controls, and explicit false-claim control.
Input: integer Nmax in 1,...,6. No zero ordinate is an input.
Dependencies: python-flint. Run python3 this_file.py 6.
Each computation uses 430-bit outward balls. Printed bounds are strict.
"""
import sys
import time
import subprocess
import gc
import ctypes
from pathlib import Path
from fractions import Fraction as Fr

from flint import acb, acb_series, arb, arb_mat, ctx, fmpq

sys.stdout.reconfigure(encoding="utf-8")
ctx.prec = 430
LEVEL = int(sys.argv[2]) if len(sys.argv) == 3 and sys.argv[1] == "--level" else None
NMAX = LEVEL if LEVEL is not None else (int(sys.argv[1]) if len(sys.argv) > 1 else 6)
assert 1 <= NMAX <= 6
ROWS = {1: (2, 5, 9, "3.946530144e-21", "14.134"), 2: (14, 24, 3, "2.539105111e-8", "20.704"), 3: (46, 98, 3, "5.419648073e-9", "26.782"),
        4: (126, 465, 2, "7.880330238e-7", "39.913"), 5: (318, 2532, 2, "1.318023575e-7", "62.413"), 6: (766, 15040, 3, "2.309270917e-12", "97.632")}


def q(s):
    return Fr(s)


def A(x):
    x = Fr(x)
    return arb(fmpq(x.numerator, x.denominator))


# moments S_k from the Taylor series of xi(1/2 + i z)
ctx.cap = 24
s = acb_series([acb(0.5), acb(0, 1)], 24)
half = acb(1) / 2
xi = s * (s - 1) * half * (s * (-half) * acb.pi().log()).exp() * (s * half).gamma() * s.zeta()
c = list(xi.coeffs())
lg = acb_series([x / c[0] for x in c], 24).log()
L = list(lg.coeffs())
S = {k: (L[2 * k] * (-2 * k)).real for k in range(1, 11)}
assert S[1] < arb(1) / 16
if LEVEL is None:
    print("S_1 =", S[1].str(20), " < 1/16; S_3 =", S[3].str(20), flush=True)

pi, gE = arb.pi(), arb.const_euler()


def primepowers(bound):   # (n, Lambda(n)) for n < e^{bound}
    eb = arb(bound).exp()
    m = int(float(eb.mid())) + 1
    assert arb(m) > eb     # certify that the floating proposal covers the cutoff
    sv = bytearray([1]) * (m + 1)
    out = []
    for p in range(2, m + 1):
        if sv[p]:
            for t in range(p * p, m + 1, p):
                sv[t] = 0
            n = p
            while n <= m and arb(n) < eb:
                out.append((n, p))
                n *= p
            assert arb(n) > eb  # no undecided ball comparison may omit a power
    return sorted(out)


def poly_b(hf):   # b on [0, inf): pieces (lo, hi, coefficients in x)
    h = hf
    p1 = [Fr(2) * h / 3, Fr(0), -1 / h, 1 / (2 * h * h)]
    # (2h - x)^3/(6 h^2)
    p2 = [8 * h**3 / (6 * h * h), -12 * h * h / (6 * h * h), 6 * h / (6 * h * h), -1 / (6 * h * h)]
    return p1, p2


def shift(p, d):   # p(x - d)
    out = [Fr(0)] * len(p)
    from math import comb
    for n, cf in enumerate(p):
        for i in range(n + 1):
            out[i] += cf * comb(n, i) * (-d) ** (n - i)
    return out


def addp(p, r):
    n = max(len(p), len(r))
    return [(p[i] if i < len(p) else Fr(0)) + (r[i] if i < len(r) else Fr(0)) for i in range(n)]


def release_memory():
    gc.collect()
    try:
        ctypes.CDLL(None).malloc_trim(0)
    except (AttributeError, OSError):
        pass


def run(N):
    t0 = time.time()
    dim, npp, k, U, T = ROWS[N]
    h = Fr(1, 2**N)
    M = N * 2**N   # nodes -M..M
    p1, p2 = poly_b(h)
    neg = lambda p: [cf * (-1) ** i for i, cf in enumerate(p)]

    def b_piece(l):   # polynomial of b on [l h, (l+1) h]
        return {0: p1, 1: p2, -1: neg(p1), -2: neg(p2)}.get(l, [Fr(0)])

    # B(x) = int_{-inf}^x b: quartic pieces on [l h, (l+1) h], l = -2..1; 0 to the left, h^2 to the right
    Bp, acc = {}, Fr(0)
    for l in (-2, -1, 0, 1):
        pc = b_piece(l)
        ip = [Fr(0)] + [cf / (i + 1) for i, cf in enumerate(pc)]
        ev = lambda x: sum(cf * x**i for i, cf in enumerate(ip))
        ip[0] = acc - ev(l * h)
        Bp[l] = ip
        acc = sum(cf * ((l + 1) * h) ** i for i, cf in enumerate(ip))
    assert acc == h * h

    def B_piece(l):
        return Bp[l] if -2 <= l <= 1 else ([Fr(0)] if l < -2 else [h * h])

    nd = 2 * M   # d = m h, 0 <= m <= 2M-2
    # integrals J[l][r] over [l h, (l+1) h] of x^r e^{-x/2}/(1-e^{-2x}); l = 0: r >= 1, and the constant-term integral
    def integ(f, a, b):
        return acb.integral(lambda z, d: f(z), acb(A(a)), acb(A(b)), rel_tol=arb(2) ** -(ctx.prec - 10), abs_tol=arb(2) ** -(ctx.prec - 10)).real

    J = []
    lmax = 2 * M + 2
    for l in range(lmax):
        row = []
        for r in range(5):
            if l == 0 and r == 0:
                row.append(None)
                continue
            if l == 0:
                # x^{r-1} e^{-x/2} * x/(1-e^{-2x}); x/(1-e^{-2x}) is analytic: = 1/(2 exprel(-2x)), exprel = 1F1(1;2;.)
                f = lambda z, r=r: (z ** (r - 1)) * (-z / 2).exp() / (2 * acb(-2 * z).hypgeom_1f1(1, 2))
                row.append(integ(f, 0, h))
            else:
                f = lambda z, r=r: (z**r) * (-z / 2).exp() / (1 - (-2 * z).exp())
                row.append(integ(f, l * h, (l + 1) * h))
        J.append(row)
    f0 = lambda z: 2 * ((-2 * z).exp() - (-z / 2).exp()) / (1 - (-2 * z).exp())
    f0r = lambda z: -(acb(3) / 2) * (-z / 2).exp() * acb(-3 * z / 2).hypgeom_1f1(1, 2) / acb(-2 * z).hypgeom_1f1(1, 2)
    J0c = integ(f0r, 0, h)   # integral over [0,h] of (2e^{-2x} - 2e^{-x/2})/(1-e^{-2x}) * (1) = f0; check at one point
    z = acb(A(h) / 2)
    assert abs(f0(z) - f0r(z)) < arb(10) ** -100
    tail0 = -(1 - (-2 * A(h)).exp()).log()   # int_h^inf 2 e^{-2x}/(1-e^{-2x}) dx
    pp = primepowers(2 * N)
    assert len(pp) == npp, (len(pp), npp)
    logs = [(arb(n).log(), arb(p).log() / arb(n).sqrt()) for n, p in pp]
    lidx = [int(float((lg_ / A(h)).mid())) for lg_, _ in logs]
    for (lg_, _), li in zip(logs, lidx):
        assert A(li * h) < lg_ < A((li + 1) * h)
    byl = {}
    for (lg_, w), li in zip(logs, lidx):
        byl.setdefault(li, []).append((lg_, w))
    # prime moments per interval: PM[l][r] = sum Lambda/sqrt n (log n)^r
    PM = {}
    for li, lst in byl.items():
        PM[li] = [sum((w * lg_**r for lg_, w in lst), arb(0)) for r in range(5)]
    # cumulative sums of J[l][0] and PM[l][0] for constant pieces
    K = A(h) ** 2 * ((A(h) / 4).sinh() / (A(h) / 4)) ** 4
    lp = pi.log() + gE

    def W(h0, pieces, const_from=None, polar=None):
        """h0 = h(0); pieces: {l: coefficients of p(x) = h(x)+h(-x) on [l h,(l+1) h]}, p = 0 elsewhere (x >= 0)"""
        tot = polar - lp * A(h0)
        # archimedean part
        if h0 != 0 or 0 in pieces:
            c0 = pieces.get(0, [Fr(0)])
            assert c0[0] == 2 * h0
            tot += A(h0) * J0c + A(h0) * tail0
            for r in range(1, len(c0)):
                if c0[r]:
                    tot -= A(c0[r]) * J[0][r]
        for l, pc in pieces.items():
            if l == 0:
                continue
            for r, cf in enumerate(pc):
                if cf:
                    tot -= A(cf) * J[l][r]
        for l, pc in pieces.items():
            if l in PM:
                for r, cf in enumerate(pc):
                    if cf:
                        tot -= A(cf) * PM[l][r]
        return tot

    cumJ, cumP = [arb(0)], [arb(0)]   # over l = 1.., of constant 1
    for l in range(1, lmax):
        cumJ.append(cumJ[-1] + J[l][0])
        cumP.append(cumP[-1] + (PM[l][0] if l in PM else 0))
    g, a = [], []
    for m in range(0, nd - 1):
        d = m * h
        # g(d): p(x) = b(x-d) + b(x+d)
        pc = {}
        for l in range(max(0, m - 2), m + 2):
            pc[l] = addp(pc.get(l, [Fr(0)]), shift(b_piece(l - m), d))
        for l in range(0, 2 - m if m < 2 else 0):
            pc[l] = addp(pc.get(l, [Fr(0)]), shift(b_piece(l + m), -d))
        h0 = {0: Fr(2) * h / 3, 1: h / 6}.get(m, Fr(0))
        if 0 not in pc:
            h0 = Fr(0)
        g.append(W(h0, pc, polar=2 * (A(d) / 2).cosh() * K))
        # a(d): p(x) = B(x+d) - B(x-d), h(0) = B(0) - B(-d) = p(0)/2
        pc = {}
        for l in range(0, m + 2):
            if m >= 2 and 1 <= l < m - 2:
                continue   # constant h^2, treated by the cumulative sums
            pc[l] = addp(shift(B_piece(l + m), -d), [-cf for cf in shift(B_piece(l - m), d)])
        p0 = pc[0][0]
        val = W(p0 / 2, pc, polar=4 * (A(d) / 2).sinh() * K)
        hi = m - 2   # l = 1 .. m-3
        if m >= 2 and hi - 1 >= 1:
            val -= A(h * h) * (cumJ[hi - 1] + cumP[hi - 1])
        a.append(val)
    # Orthonormal even/odd change of the Euclidean coefficient basis:
    # e_i=(b_i+b_-i)/sqrt(2), o_i=(b_i-b_-i)/sqrt(2).
    # G becomes diag(E,O), and B has blocks [[0,K],[-K^t,0]].
    r = M-1
    assert 2*r == dim
    E, O, Kmat = arb_mat(r,r), arb_mat(r,r), arb_mat(r,r)
    sgn = lambda n: a[n] if n >= 0 else -a[-n]
    for i0 in range(r):
        i=i0+1
        for j0 in range(r):
            j=j0+1
            E[i0,j0]=g[abs(j-i)]+g[i+j]-2*g[i]-2*g[j]+2*g[0]
            O[i0,j0]=g[abs(j-i)]-g[i+j]
            Kmat[i0,j0]=sgn(j-i)+a[i+j]-2*a[j]
            # Independently compare with the original entry formula.
            gij=g[abs(j-i)]-g[j]-g[i]+g[0]
            gi_mj=g[i+j]-g[j]-g[i]+g[0]
            bij=sgn(j-i)-a[j]+a[i]
            bi_mj=-a[i+j]+a[j]+a[i]
            assert (E[i0,j0]-(gij+gi_mj)).contains(0)
            assert (O[i0,j0]-(gij-gi_mj)).contains(0)
            assert (Kmat[i0,j0]-(bij-bi_mj)).contains(0)
    for i in range(r):
        for j in range(i):
            assert (E[i,j]-E[j,i]).contains(0)
            assert (O[i,j]-O[j,i]).contains(0)
    Ei = E.inv()
    release_memory()
    Oi = O.inv()
    release_memory()
    residual_bound=arb(0)
    for mat,inv in ((E,Ei),(O,Oi)):
        for first in range(0,r,16):
            width=min(16,r-first)
            cols=arb_mat(r,width)
            for i in range(r):
                for j in range(width): cols[i,j]=inv[i,first+j]
            block=mat*cols
            for i in range(r):
                for j in range(width):
                    residual_bound+=abs(block[i,j]-(1 if i==first+j else 0))
            del block,cols
        release_memory()
    assert residual_bound < arb("1e-70")
    print("parity inverse residual sum bound",residual_bound.str(8),"< 1e-70",flush=True)
    if N == 6:
        # Original inverse blocks are (Ei+Oi)/2 and (Ei-Oi)/2.
        tot=sum((abs(Ei[i,j]+Oi[i,j])+abs(Ei[i,j]-Oi[i,j])
                 for i in range(r) for j in range(r)),arb(0))
        trM=A(Fr(4*dim-2)*h/3)
        al=1/(tot*trM)
    del E,O
    release_memory()
    Umat=Ei*Kmat
    del Ei
    release_memory()
    Vmat=Oi*Kmat.transpose()
    del Oi,Kmat
    release_memory()
    X=Umat*Vmat
    del Umat,Vmat
    release_memory()
    P=X
    for _ in range(k-1):
        P=P*X
        release_memory()
    tr=sum((P[i,i] for i in range(r)),arb(0))
    D=S[k]-2*tr
    Uq, Tq = Fr(U), Fr(T)
    ok = D < A(Uq) and Uq < 2 / Tq ** (2 * k) and D > 0
    print("N=%d dim %d primes %d largest %d k=%d: D in [%s], U=%s, H=%s: %s (%.0f s)" % (
        N, dim, len(pp), pp[-1][0], k, D.str(14), U, ((2 / D).log() / (2 * k)).exp().str(10), "OK" if ok else "FAIL", time.time() - t0), flush=True)
    assert ok
    # A deliberately false zero-defect claim must be rejected.
    assert not (D < arb(0))
    if N == 6:
        print("sum |G^-1| =", tot.str(8), " tr M =", trM.str(8), " alpha_6 >=", al.str(8))
        assert al > A(Fr(7, 10**17))
        assert 64 * Uq < 27 * Fr("0.0133") ** 6
        assert Fr(6, 10**10) ** 2 < 3 * Fr(7, 10**17) / 6**3 * (1 - Uq * 90**6 / 2)
        assert Fr(6, 10**10) / 4050 > Fr("1.48e-13")



if LEVEL is not None:
    run(LEVEL)
else:
    # Separate levels release FLINT allocator pools before the largest matrix.
    for N in range(1, NMAX + 1):
        subprocess.run([sys.executable, str(Path(__file__).resolve()), "--level", str(N)], check=True)
    print("ALL CHECKS PASS; false claim D < 0 rejected at every level")
