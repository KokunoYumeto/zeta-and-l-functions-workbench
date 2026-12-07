# Reproduced on 7 December 2026 UTC by GPT-6 Astra (ChatGPT Pro mode; reasoning effort not exposed).
# Original attached program SHA256: 44ed63aea851014cf93c750d4111aca13af61b9efaa9cfff7cfbcfbde4deb908
# Historical header below is attribution, not a claim of observing the historical run.
"""Main's check of the example after Theorem A (m = n = 0) and of Theorem B's matrices on the Theorem A family with m = n = 0, from the
definitions (main 84594201, Claude Opus 5.5 at effort max, 5 Dec 2026). Exact integer and rational arithmetic only.
- the example: a = 11, b = 191, p3 = c a + b with c = D d^3 = 27000, k = a b p3; primality; lambda = p3/b with lambda(lambda-1) = k (d/b)^3;
  P = (4kd/b, 4k(2 p3/b - 1)) on A_k: y^2 = x^3 + 16 k^2, P not in the torsion {O, (0, +-4k)} (16k^2 is not a cube, so the torsion is
  exactly Z/3, from Nagell-Lutz and the classical torsion of y^2 = x^3 + B);
- Theorem B with every prime dividing k inert (= 2 mod 3): S_phi has the candidate chi_3 of conductor nine only, killed by the rows
  sum c_q chi_q(p) = 0 at p | k (chi_3(p) != 0 for p = 2 mod 9); S_psi is the kernel of the single local condition h_3(t) in L_3(k).
  Theorem A says s_phi = 2n = 0 and s_psi = 2m + 2 = 2. Checked on every admissible (a, b) with a, b <= B0, a = b = 11 mod 90 and
  a, b, 27000a + b prime. Control: the same count with b = 2 mod 9 replaced by a class where chi_3(k) != 0 must change s_psi."""
import itertools
import sys
from fractions import Fraction

sys.stdout.reconfigure(encoding="utf-8")


def is_prime(n):
    if n < 2:
        return False
    for f in (2, 3, 5, 7, 11, 13):
        if n % f == 0:
            return n == f
    f = 17
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


CHI3 = {1: 0, 8: 0, 2: 1, 7: 1, 4: 2, 5: 2}     # chi_3(+-1) = 0, chi_3(+-2) = 1, chi_3(+-4) = 2 modulo 9


def chi3(x):
    x = x % 9
    return CHI3[x]


def h3(x):
    v = 0
    while x % 3 == 0:
        x //= 3
        v += 1
    return (v % 3, chi3(x))


def L3(D):
    a, bb = h3(D)
    if (a, bb) == (0, 0):
        return {(0, 0)}
    if a == 0:
        return {(0, 0), (0, 1), (0, 2)}
    if a == 1:
        return {(i, j) for i in range(3) for j in range(3)}
    return {(0, 0), (2, bb % 3), (1, (2 * bb) % 3)}


def s_psi(primes, k):
    """dimension of the kernel of the local condition at three on t = prod p^v_p (all p = 2 mod 3: no split rows)"""
    L = L3(k)
    count = 0
    for v in itertools.product(range(3), repeat=len(primes)):
        hv = (0, sum(vi * chi3(p) for vi, p in zip(v, primes)) % 3)   # v_3(t) = 0
        if hv in L:
            count += 1
    dim = 0
    while 3 ** dim < count:
        dim += 1
    assert 3 ** dim == count
    return dim


def s_phi(primes):
    """candidates: chi_3 only (no split primes divide k); rows c_3 chi_3(p) = 0 for p | k inert"""
    return 0 if any(chi3(p) != 0 for p in primes) else 1


# the example
a, b, d = 11, 191, 30
c = d ** 3
p3 = c * a + b
k = a * b * p3
assert (p3, k) == (297191, 624398291), (p3, k)
assert all(is_prime(x) for x in (a, b, p3))
lam = Fraction(p3, b)
assert lam * (lam - 1) == k * Fraction(d, b) ** 3
x, y = Fraction(4 * k * d, b), 4 * k * (2 * Fraction(p3, b) - 1)
assert (x, y) == (392292120, 7769881569164), (x, y)
assert y * y == x ** 3 + 16 * k * k
assert x != 0
print("example: primes, lambda identity, P on A_k, P not torsion: OK; s_phi =", s_phi([a, b, p3]), "s_psi =", s_psi([a, b, p3], k))
# the family with m = n = 0, a = b = 11 mod 90
B0 = 3000
n_ok = n_bad = 0
for a in range(11, B0, 90):
    if not is_prime(a):
        continue
    for b in range(11, B0, 90):
        if b == a or not is_prime(b):
            continue
        p3 = c * a + b
        if not is_prime(p3):
            continue
        k = a * b * p3
        sf, sp = s_phi([a, b, p3]), s_psi([a, b, p3], k)
        lam = Fraction(p3, b)
        okp = lam * (lam - 1) == k * Fraction(d, b) ** 3
        xx, yy = Fraction(4 * k * d, b), 4 * k * (2 * Fraction(p3, b) - 1)
        okp = okp and yy * yy == xx ** 3 + 16 * k * k
        if (sf, sp) == (0, 2) and okp:
            n_ok += 1
        else:
            n_bad += 1
            print("MISMATCH", a, b, p3, sf, sp, okp)
# control: an inert b = 5 mod 9 (outside the theorem's congruence b = 11 mod 90) makes chi_3(k) != 0, so the local condition at three
# is vacuous on t prime to 3 and s_psi must be 3, not 2
ctrl = None
for bc in range(23, 5000, 18):          # bc = 5 mod 9 and odd, so bc = 2 mod 3
    p3c = c * 11 + bc
    if is_prime(bc) and is_prime(p3c):
        ctrl = (bc, s_psi([11, bc, p3c], 11 * bc * p3c))
        break
print("family m = n = 0, a, b <=", B0, ": admissible tuples", n_ok + n_bad, "| (s_phi, s_psi) = (0, 2) with the point identity:", n_ok,
      "| mismatches:", n_bad, "| control (b, s_psi) with b = 5 mod 9:", ctrl)
sys.exit(1 if n_bad or ctrl is None or ctrl[1] == 2 else 0)
