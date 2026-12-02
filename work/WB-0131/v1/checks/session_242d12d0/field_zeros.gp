/* Zeros for field_test.py (fork 3, transcript 242d12d0, Claude Opus 5.5 at effort max, 1 December 2026). PARI/GP.
   (1) lambda((alpha)) = |alpha/alpha'|^(i nu), nu = Pi/log(1 + sqrt 2), on the ideals of Z[sqrt 2] (class number one, fundamental unit of norm -1):
       L(s, lambda), N = 8, gamma factor Gamma_R(s + i nu) Gamma_R(s - i nu), sign 1.
   (2) the Dedekind zeta function of Q(2^(1/3)), N = 108, gamma factor Gamma_R(s)^2 Gamma_R(s + 1). */
default(realprecision, 57);   /* the zeros of (1) are right up to 60 (count against the main term); beyond, precision is lost */
nu = Pi/log(1 + sqrt(2));
alp(p) = { my(v); for (y = 1, 10^6, if (issquare(2*y^2 + p, &v) || issquare(2*y^2 - p, &v), return([v, y]))); };
th(p) = { my(v = alp(p), a = v[1] + v[2]*sqrt(2), b = v[1] - v[2]*sqrt(2)); nu*log(abs(a/b)) };
fac(p) = { if (p == 2, return(1/(1 - 'X))); if (kronecker(8, p) == -1, return(1/(1 - 'X^2))); 1/(1 - 2*cos(th(p))*'X + 'X^2) };
M = 20000;
A = direuler(p = 2, M, fac(p));
L1 = lfuncreate([n -> A[1..n], 0, [I*nu, -I*nu], 1, 8, 1]);
{ print("nu ", precision(nu, 19)); print("check1 ", lfuncheckfeq(L1)); }
Z1 = lfunzeros(L1, 61, 16);
{ write("zeros_sqrt2.txt", precision(nu, 30)); for (i = 1, #Z1, write("zeros_sqrt2.txt", precision(Z1[i], 19))); }
print("zeros1 ", #Z1, " first ", precision(Z1[1], 19));
L2 = lfuncreate(x^3 - 2);
print("check2 ", lfuncheckfeq(L2));
Z2 = lfunzeros(L2, 60, 32);
{ for (i = 1, #Z2, write("zeros_cubic.txt", precision(Z2[i], 19))); }
print("zeros2 ", #Z2, " first ", precision(Z2[1], 19));
quit;
