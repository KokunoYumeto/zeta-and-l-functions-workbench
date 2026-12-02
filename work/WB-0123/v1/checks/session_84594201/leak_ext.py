# Leakage quotient, own program from the definitions, in extended precision (main 84594201, Claude Opus 5.5 at effort max, 1 Dec 2026).
# Time window [-1,1], band [-c,c] (angular); psi_n the prolate functions on [-1,1], normalized there; selection n <= floor(2c/pi), one parity.
# For w = sum a_n psi_n (extended as band functions): int_{|x|>1}|w|^2 = sum |a_n|^2 (1-lam_n)/lam_n, int_{|x|<1}|w|^2|x|^kappa = a* B a.
# The quotient's supremum is the largest eigenvalue of B^{-1/2} A B^{-1/2}.
import sys, time
from mpmath import mp, mpf, matrix, sqrt, pi, eigsy, cholesky, inverse, floor
mp.dps = int(sys.argv[3]) if len(sys.argv) > 3 else 50

def prolate(c, par, M):
    """normalized Legendre coefficients (index k = par, par+2, ...) of the eigenfunctions of parity par; ascending chi"""
    ks = [par + 2*i for i in range(M)]
    A = matrix(M, M)
    for i, k in enumerate(ks):
        k = mpf(k)
        A[i, i] = k*(k+1) + c*c*(2*k*(k+1)-1)/((2*k+3)*(2*k-1))
        if i + 1 < M:
            v = c*c*(k+2)*(k+1)/((2*k+3)*sqrt((2*k+1)*(2*k+5)))
            A[i, i+1] = v; A[i+1, i] = v
    E, Q = eigsy(A)
    idx = sorted(range(M), key=lambda j: E[j])
    return ks, [E[j] for j in idx], [[Q[i, j] for i in range(M)] for j in idx]

def legendre_at(x, kmax):
    P = [mpf(1), mpf(x)]
    for k in range(1, kmax):
        P.append(((2*k+1)*x*P[k] - k*P[k-1])/(k+1))
    return P

def lam(c, par, ks, v):
    """lambda_n = (c/(2 pi)) mu^2 with mu psi(x) = int e^{icxt} psi(t) dt; taken at x=0 (even) or from the derivative at 0 (odd)"""
    K = ks[-1] + 2
    P = legendre_at(mpf(0), K)
    if par == 0:
        psi0 = sum(v[i]*sqrt(mpf(2*k+1)/2)*P[k] for i, k in enumerate(ks))
        integral = v[0]*sqrt(mpf(2))          # int psi = beta_0 * sqrt(2)
        mu = integral/psi0
    else:
        # derivative at 0: P_k'(0) = k P_{k-1}(0)  (k odd)
        d0 = sum(v[i]*sqrt(mpf(2*k+1)/2)*k*P[k-1] for i, k in enumerate(ks))
        mom = v[0]*sqrt(mpf(2)/3)             # int t psi(t) dt: t = P_1, normalized sqrt(3/2) P_1, so int t psi = beta_1 sqrt(2/3)
        mu = c*mom/d0
    return c*mu*mu/(2*pi)

def Bmat(kappa, ks, vecs):
    """int |x|^kappa psi_m psi_n for even integer kappa: through the matrix of x^2 in the normalized Legendre basis of one parity"""
    M = len(ks)
    J2 = matrix(M, M)
    def a(k):   # x p_k = a_{k+1} p_{k+1} + a_k p_{k-1}, a_k = k/sqrt(4k^2-1)
        k = mpf(k); return k/sqrt(4*k*k-1) if k > 0 else mpf(0)
    for i, k in enumerate(ks):
        J2[i, i] = a(k+1)**2 + a(k)**2
        if i + 1 < M:
            J2[i, i+1] = a(k+1)*a(k+2); J2[i+1, i] = J2[i, i+1]
    n = len(vecs)
    cols = []
    for v in vecs:
        w = list(v)
        for _ in range(kappa//2):
            w2 = [mpf(0)]*M
            for i in range(M):
                s = J2[i, i]*w[i]
                if i: s += J2[i, i-1]*w[i-1]
                if i + 1 < M: s += J2[i, i+1]*w[i+1]
                w2[i] = s
            w = w2
        cols.append(w)
    B = matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            s = mp.fdot(vecs[i], cols[j])
            B[i, j] = s; B[j, i] = s
    return B

def quotient(c, par, kappas):
    c = mpf(c)
    M = int(c)//2 + 40
    ks, chi, vecs = prolate(c, par, M)
    N = int(floor(2*c/pi))
    sel = [j for j in range(M) if par + 2*j <= N]
    V = [vecs[j] for j in sel]
    L = [lam(c, par, ks, v) for v in V]
    nxt = lam(c, par, ks, vecs[len(sel)])
    D = [sqrt((1-l)/l) if l < 1 else mpf(0) for l in L]
    out = []
    for kap in kappas:
        B = Bmat(kap, ks, V)
        # largest eigenvalue of D B^{-1} D
        Bi = inverse(B)
        n = len(V)
        C = matrix(n, n)
        for i in range(n):
            for j in range(n):
                C[i, j] = D[i]*Bi[i, j]*D[j]
        # power iteration
        x = matrix([mpf(1)]*n)
        lamb = mpf(0)
        for it in range(400):
            y = C*x
            nr = sqrt(mp.fdot(y, y))
            x = y/nr
            if abs(nr-lamb) < mpf(10)**(-12)*nr: break
            lamb = nr
        out.append(nr)
    return len(V), L[-1], nxt, out

if __name__ == "__main__":
    cs = [float(x) for x in sys.argv[1].split(",")]
    kap = [int(x) for x in sys.argv[2].split(",")]
    for par in (0, 1):
        for c in cs:
            t = time.time()
            n, l, nx, o = quotient(c, par, kap)
            print("parity %d c=%g dim %d last selected %.4f first omitted %.4f :" % (par, c, n, l, nx), "  ".join("kappa=%d %.4f" % (k, v) for k, v in zip(kap, o)), " [%.0fs]" % (time.time()-t), flush=True)
