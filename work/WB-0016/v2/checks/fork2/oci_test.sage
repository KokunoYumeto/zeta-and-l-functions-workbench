# Test of the equivalences of the orbit-closure section (fork 2 dd887cb0, Claude Opus 5.5 at effort max, 1 Dec 2026).
# 1. SL_2 on binary quartics: the limit criterion for intersection of orbit closures against the invariants I, J.
# 2. The criterion for non-closed orbits against the known list. 3. Three qubits: the criterion for p not in Delta(v) against the known polytopes.
import itertools, random
random.seed(20261201)
set_random_seed(20261201)

def act(c, M):            # coefficients c_0..c_4 of x^4, x^3 y, ..., y^4 ; substitution x -> m11 x + m12 y, y -> m21 x + m22 y
    R = M[0].parent()
    P = PolynomialRing(R, 'X')
    X = P.gen()
    f = sum(P(c[j]) * (M[0] * X + M[1])^(4 - j) * (M[2] * X + M[3])^j for j in range(5))
    return [R(f[4 - j]) for j in range(5)]

def inv(c):
    a, b, e, d, g = c
    return (12*a*g - 3*b*d + e^2, 72*a*e*g + 9*b*e*d - 27*a*d^2 - 27*g*b^2 - 2*e^3)

def limit_conditions(u, b):      # returns (equations, z) for lim of diag(t^b, t^-b) u
    if b == 0:
        return [], list(u)
    return [u[3], u[4]], [0*u[0], 0*u[0], u[2], 0*u[0], 0*u[0]]

def meet(v, w):
    for b in (0, 1):
        for bb in (0, 1):
            R = PolynomialRing(QQ, ['m%d' % i for i in range(4)] + ['n%d' % i for i in range(4)] + ['k%d' % i for i in range(4)], order='degrevlex')
            g = R.gens()
            M, N, K = g[0:4], g[4:8], g[8:12]
            eqs = [M[0]*M[3] - M[1]*M[2] - 1, N[0]*N[3] - N[1]*N[2] - 1, K[0]*K[3] - K[1]*K[2] - 1]
            if b == 0:
                eqs += [M[0] - 1, M[1], M[2], M[3] - 1]
            if bb == 0:
                eqs += [N[0] - 1, N[1], N[2], N[3] - 1]
            e1, z = limit_conditions(act(v, M), b)
            e2, zz = limit_conditions(act(w, N), bb)
            eqs += e1 + e2
            zk = act([R(x) for x in z], K)
            eqs += [zk[j] - zz[j] for j in range(5)]
            if R.ideal(eqs).groebner_basis() != [1]:
                return True
    return False

def randM():
    while True:
        a, b, c = [random.randint(-2, 2) for _ in range(3)]
        if a != 0 and (1 + b * c) % a == 0:
            return [QQ(a), QQ(b), QQ(c), QQ((1 + b*c) / a)]

tests = [([1,0,0,0,0],[0,0,0,0,0]), ([0,1,0,0,0],[0,0,0,0,0]), ([0,1,0,0,0],[1,0,0,0,0]), ([0,0,1,0,0],[1,0,1,0,0]), ([0,0,1,0,0],[0,0,2,0,0]), ([0,0,1,0,0],[0,0,-1,0,0]),
         ([1,0,0,0,1],[1,0,0,0,1]), ([1,0,0,0,1],[0,0,0,0,0]), ([1,0,1,0,0],[1,1,1,0,0]), ([1,0,0,0,1],[1,0,0,0,-1]), ([1,0,0,0,0],[0,0,1,0,0]), ([1,0,2,0,1],[0,0,1,0,0])]
for _ in range(6):
    v = [random.randint(-2, 2) for _ in range(5)]
    tests.append((v, [QQ(x) for x in act([QQ(x) for x in v], randM())]))
    tests.append((v, [random.randint(-2, 2) for _ in range(5)]))
ok = 0
for v, w in tests:
    m = meet([QQ(x) for x in v], [QQ(x) for x in w])
    i = inv(v) == inv(w)
    if m != i:
        print("DISAGREE", v, w, m, i, inv(v), inv(w))
    else:
        ok += 1
print("quartics, intersection of closures: agree in", ok, "of", len(tests), "; meeting:", sum(1 for v, w in tests if inv(v) == inv(w)))

def rank_mat(z):           # Lie algebra sl_2 acting on quartics: e = x d/dy, f = y d/dx, h
    a, b, c, d, e = z
    return matrix([[b, 2*c, 3*d, 4*e, 0*a], [0*a, 4*a, 3*b, 2*c, d], [4*a, 2*b, 0*a, -2*d, -4*e]])

def notclosed(v):
    q = rank_mat([QQ(x) for x in v]).rank()
    if q == 0:
        return False
    R = PolynomialRing(QQ, ['m%d' % i for i in range(4)], order='degrevlex')
    M = R.gens()
    e1, z = limit_conditions(act([QQ(x) for x in v], M), 1)
    I = R.ideal([M[0]*M[3] - M[1]*M[2] - 1] + e1 + rank_mat([R(x) for x in z]).minors(q))
    return I.groebner_basis() != [1]

def known_closed(v):
    if all(x == 0 for x in v):
        return True
    P.<X> = PolynomialRing(QQ)
    f = sum(QQ(v[j]) * X^(4 - j) for j in range(5))
    mult = [m for _, m in f.change_ring(QQbar).roots()] + ([4 - f.degree()] if f.degree() < 4 else [])
    return max(mult) == 1 or sorted(mult) == [2, 2]

cl = [[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[1,0,1,0,0],[1,0,0,0,1],[1,0,2,0,1],[1,2,1,0,0],[0,1,1,0,0],[1,0,0,1,0],[0,0,0,0,0],[1,4,6,4,1],[1,1,-3,-5,-2],[4,0,0,0,1],[1,0,-2,0,1],[1,-1,-1,1,0]]
cl += [[random.randint(-2, 2) for _ in range(5)] for _ in range(15)]
bad = [v for v in cl if notclosed(v) == known_closed(v)]
print("closed orbits: agree in", len(cl) - len(bad), "of", len(cl), "; closed:", sum(1 for v in cl if known_closed(v)), bad)

# three qubits
R = PolynomialRing(QQ, 'x1,x2,x3', order='degrevlex')
xs = R.gens()
idx = list(itertools.product((0, 1), repeat=3))

def gl(T, mats):
    out = {}
    for I in idx:
        out[I] = sum(prod(mats[s][I[s]][J[s]] for s in range(3)) * T[J] for J in idx)
    return out

def supports(T):
    T = gl(T, [[[random.randint(-9, 9) for _ in range(2)] for _ in range(2)] for _ in range(3)])      # generic h
    T = {I: R(c) for I, c in T.items()}
    U = gl(T, [[[1, xs[s]], [0, 1]] for s in range(3)])
    fams = []
    for r in range(9):
        for Z in itertools.combinations(idx, r):
            if any(set(Z) <= set(F) for F in fams):
                continue
            if R.ideal([U[I] for I in Z] + [R(0)]).groebner_basis() != [1]:
                fams = [F for F in fams if not set(F) <= set(Z)] + [Z]
    return [[I for I in idx if I not in Z] for Z in fams]

def inhull(pt, S):
    if not S:
        return False
    p = MixedIntegerLinearProgram(solver='PPL')
    x = p.new_variable(nonnegative=True, real=True)
    p.add_constraint(sum(x[i] for i in range(len(S))) == 1)
    for s in range(3):
        p.add_constraint(sum((1 if S[i][s] == 0 else 0) * x[i] for i in range(len(S))) == pt[s]) if any(S[i][s] == 0 for i in range(len(S))) else (p.add_constraint(x[0] >= 2 if pt[s] != 0 else x[0] >= 0))
    try:
        p.solve()
        return True
    except Exception:
        return False

def delta(T):
    return supports(T)

def member(sup, mu):     # mu_s = smaller eigenvalue; p reversed has the smaller eigenvalue first: weight of index 0 is mu_s
    return all(inhull(mu, S) for S in sup)

E = lambda *L: {I: (1 if I in L else 0) for I in idx}
GHZ, W, SEP, BIS = E((0,0,0),(1,1,1)), E((0,0,1),(0,1,0),(1,0,0)), E((0,0,0)), E((0,0,0),(0,1,1))
grid = [QQ(i) / 6 for i in range(4)]
know = {'GHZ': lambda m: all(m[i] <= m[(i+1) % 3] + m[(i+2) % 3] for i in range(3)),
        'W': lambda m: all(m[i] <= m[(i+1) % 3] + m[(i+2) % 3] for i in range(3)) and sum(m) <= 1,
        'SEP': lambda m: m == (0, 0, 0), 'BIS': lambda m: m[0] == 0 and m[1] == m[2]}
for name, T in (('GHZ', GHZ), ('W', W), ('SEP', SEP), ('BIS', BIS)):
    sup = delta(T)
    pts = list(itertools.product(grid, repeat=3))
    dis = [m for m in pts if member(sup, m) != know[name](m)]
    print(name, "minimal supports:", len(sup), "points", len(pts), "inside", sum(1 for m in pts if know[name](m)), "disagreements", len(dis), dis[:3])
