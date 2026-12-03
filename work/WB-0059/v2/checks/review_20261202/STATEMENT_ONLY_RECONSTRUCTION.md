# Statement-only reconstruction, 2 December 2026

Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode. Recorded before opening the proof sections of the restored next-version text. The worker read the theorem statements and proof-overview prose. This is a reconstruction from the statements with an overview visible, not a fully blinded experiment. The results below distinguish arguments completed here from remaining checks.

## A. Derivative-state law

Write f_j=Phi_j(1), g_j=Phi'_j(1), omega_j=g_j/f_j. Differentiating the Szego recursion and using (Phi_j*)'(1)=j conjugate(f_j)-conjugate(g_j) gives, with beta_j=conjugate(alpha_j)conjugate(f_j)/f_j,

f_{j+1}=f_j(1-beta_j),
g_{j+1}=f_j[1+omega_j-beta_j(j-conjugate(omega_j))].

Rotational invariance of each fresh alpha_j makes beta_j independent of the past with the stated radial law. Thus omega has exactly the displayed recurrence. Put E_j=1-j+2Re omega_j. The first scratch reconstruction incorrectly omitted an additive 1 in the domain recurrence. Comparison with the paper and the test j=0, omega=beta=0 correct it to E_{j+1}=1+(1-|beta_j|^2)E_j/|1-beta_j|^2. The paper already has this correct identity. The corrected expansion proves preservation of positivity; the omission is a reconstruction error, not a manuscript error. Write D_j=N-j+omega_j and C_j=N-1-conjugate(omega_j). Then |D_j|^2-|C_j|^2=(2N-j-1)E_j>0. Hence D_j is nonzero and |eta_j|<1. Finally

D_{j+1} f_{j+1}=D_j f_j(1-beta_j eta_j)

through the terminal step, where D_N f_N=g_N. Since D_0 f_0=N, telescoping gives A. Future independent variables give the kernel by conditioning. For a uniform circle variable, |1-q exp(i theta)|^2=1+q^2-2q cos theta has the arcsine pushforward density and constant value 1 for q=0. Expanding (1-q exp(i theta))^k and its conjugate and integrating termwise gives the stated hypergeometric moment for q<1. This proves all parts once the cited Haar Verblunsky law is opened.

## B. Rank-three formula

Substitution gives omega_1=1/(1-b), eta_0=2/3 and eta_1=lambda. The last modulus must be checked algebraically against B/A before endorsing the full theorem. The support upper bound follows from |Phi'_N(1)| <= N 2^(N-1), with equality at U=-I. For N>=2 the derivative vanishes at U=I; the continuous image of the connected compact group U(N), together with full support of Haar measure, gives the entire interval [0,N^2 4^(N-1)]. Thus the stated rank-three support is correct once the recurrence substitution is checked.

## C. Explicit quotient

Let b=x+iy, r=x^2+y^2, D=9-12x+4r. Then u=(1-4x+4r)/D, v=r/D and w=(4-4x+r)/D. Direct substitution yields h=6/D, g=6(1-r)/D, 1-9u+32v=24x/D and mathfrak D=576 y^2/D^2. The inverse-fibre formula follows. Conversely h=g+6v>0 on Omega and the identity (1-9u+32v)^2+mathfrak D=96vh gives |b|^2=6v/h<1 for either inverse. The value 1-u=8(1-x)/D is positive. The stated w identity follows by combining numerators. The trace and J identities still require explicit rational expansion; they reduce to J=-6iy(1-x)/D^2, which reconstructs the imaginary coordinate through 8J/((u-1)h)=iy. This gives a concrete test of the lifted bijection rather than an appeal to abstract invariant theory.

## D. Integer descent

For an integer s the circle integral is sum_m binom(s,m)^2 A^(s-m)B^m. The disk integral of |(1-lambda z)^(s-m)(conjugate(c)+z conjugate(d))^m|^2 is the sum of squared coefficient moduli divided by n+1, because integral_D z^n conjugate(z)^k d^2z/pi=delta_nk/(n+1). Expanding equal coefficient indices gives the displayed diagonal A_{s,m}. Pairing indices separated by ell gives (-1)^ell(Z^ell+conjugate(Z)^ell)B_{s,m,ell}. The quadratic equation t^2-Rt+P=0 gives the T recurrence. With deg R<=2 and deg P<=3, deg T_ell<=2ell and deg B<=s-2ell, proving degree at most s. To obtain the coefficient of v^s, specialize u=0. Then w=v+1/2, R=1/16-v and P=0, so T_ell has v-degree ell. Every contribution with m<s has v-degree at most m. The m=s diagonal contributes sum_q binom(s,q)^2/(q+1)=binom(2s+1,s)/(s+1), by Vandermonde's identity after binom(s,q)/(q+1)=binom(s+1,q+1)/(s+1). This coefficient is positive, establishing exact degree. Gauging the three coefficients to nonnegative moduli leaves the phase of Z and gives precisely the displayed Hermitian coefficient sum, including zero-coordinate cases.

## E. Unequal determinant

The dual Cauchy identity and Haar Schur orthogonality give the sum over partitions with length at most L and largest part at most N of s_lambda(z)s_lambda(w). Put the d=K-L monomial columns first and apply Cauchy-Binet to the remaining L columns z_i^d sum_{r=0}^{N+L-1}(z_i w_j)^r. The occupied powers 0,...,d-1 together with d+r_1,...,d+r_L give exactly the Schur numerator for z; the second determinant gives the Schur numerator for w. Returning these d columns to the last positions contributes (-1)^(Ld), proving the finite sign. At N=1,K=2,L=1, F=1+w(z_1+z_2), whereas the unsigned displayed determinant quotient is its negative. This is a direct adverse control. The microscopic limit and its cumulative column-scaling parity remain to be checked against a complete derivation, including confluence; this record does not yet certify that limit.

## Subsequent resolution, after opening the producing proofs

The full proof reading resolved the rank-three terminal algebra, the trace/J expansions and the microscopic scaling/confluence argument. Those later checks are written separately in `PROOF_REVIEW.md` and are recorded as targeted proof checks. They do not retroactively enlarge the pre-reading reconstruction above. The additive-one error in this reviewer's scratch derivation is preserved explicitly in Section A; the manuscript already had the correct identity.
