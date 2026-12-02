# Independent statement-only reproof: second attack

**Isolation.** This note was developed from the statement and permitted inputs in the assignment. I did not read a candidate manuscript, prior proof, research report, or CHECK_EVENTS/STATEMENTS. The first actual clock reading was **2026-11-25 02:09:42 UTC**. A development checkpoint was read at **02:24:26 UTC**.

**Status.** This is a partial reproof, not a proof of the principal convergence assertion. It establishes the following components independently:

1. A polynomial, and then arbitrarily logarithmically improved polynomial, lower bound for the finite theta Gram form.
2. A quantitative exterior-tail estimate strong enough to prove the requested transfer from the truncated defect trace to the full finite projection trace.
3. The complete lower bound by the stated zero measure, including both open half-planes, critical zeros, and multiplicities, without zero separation.
4. The asymptotic addition of the two principal polar traces by the full graph completion.
5. Quantitative approximation of every fixed smooth one-sided generating profile by the selected prolate spaces.
6. Conditional reduction of a Bruhat test to a finite character sum.

The outstanding gate is the **matching upper bound on the defect**. In particular, I do not prove that no additional positive defect survives, nor a uniform polynomial bound on the frequency mass of the finite defects. The one-sided closure theorem by itself does not supply the uniform approximation of growing families that would close this gate.

## 1. Conventions and the finite spectral gap

Work on the parity subspace with norm

\[
\|\psi\|_+^2=\int_0^\infty |\psi(u)|^2\,du.
\]

Let

\[
P=P_\Lambda,\qquad B=B_{\Lambda/q},\qquad K=PBP,
\qquad D_\Lambda=\operatorname{ran}\Pi_\Lambda.
\]

The restriction to the selected parity is understood throughout. Write \(D^0_\Lambda=D_\Lambda\) for a nonprincipal character. For the principal character, put

\[
D^0_\Lambda=\{\psi\in D_\Lambda:\ \psi(0)=I\psi=0\}.
\]

The stated Landau–Widom transition and monotonicity imply, for all sufficiently large \(\Lambda\),

\[
\lambda_n\ge c\quad(n\text{ selected}),\qquad
\lambda_n\le 1-c\quad(n\text{ omitted in the same parity}),                 \tag{1.1}
\]

where one can take \(c=1/4\). To see the second assertion without assuming a transition theorem at an index depending on an \(o(\log T)\) parameter, sandwich the first omitted index between the indices \(2T\pm b\log T\), for each fixed \(b>0\), and then let \(b\downarrow0\). The same sandwich gives the lower assertion. Integer rounding and the step of two between indices of a fixed parity do not affect this argument.

Thus \(K^{-1}\) on \(D_\Lambda\) has norm at most \(c^{-1}\). For \(\psi\in D_\Lambda\), put \(v=(K|_{D_\Lambda})^{-1}\psi\). Then

\[
\psi=PBv,\qquad \|v\|_+\le c^{-1}\|\psi\|_+.
\]

Bandlimited Bernstein estimates give

\[
\|\psi^{(k)}\|_{L^2(0,\Lambda)}
 \le c^{-1}(2\pi\Lambda/q)^k\|\psi\|_+,\qquad k\ge0,                 \tag{1.2}
\]

and

\[
\sup_{0\le u\le\Lambda}|\psi(u)|
 \le C_q\Lambda^{1/2}\|\psi\|_+.                                  \tag{1.3}
\]

Endpoint values mean the continuous interior representative. The zero extension may jump at \(\pm\Lambda\); no global Sobolev regularity of that extension is asserted.

## 2. Elementary theta bounds and the Mellin identity

Define

\[
\Theta_\chi\psi(x)
 =\sum_{n\ge1}\chi(n)\psi(nx)-\delta_\chi\frac{I\psi}{x},
\qquad
E_\chi\psi(t)=e^{t/2}\Theta_\chi\psi(e^t),
\]

where \(\delta_\chi=1\) only for the principal character (whose primitive conductor is 1). Consequently,

\[
\|E_\chi\psi\|_2^2=\int_0^\infty|\Theta_\chi\psi(x)|^2\,dx.         \tag{2.1}
\]

For a nonprincipal fixed character, boundedness of the partial sums of \(\chi\), followed by summation by parts, bounds the theta sum by a constant times the variation of the zero extension of \(\psi\). For the principal character the elementary Euler summation discrepancy gives the same bound after subtracting \(I\psi/x\). On \(0<x\le\Lambda\), this yields

\[
|\Theta_\chi\psi(x)|
 \le C_\chi\bigl(|\psi(0)|+|\psi(\Lambda^-)|
                         +\|\psi'\|_{L^1(0,\Lambda)}\bigr).
\]

The elementary interval trace inequality and Cauchy–Schwarz bound the right side by

\[
C_\chi\bigl(\Lambda^{-1/2}\|\psi\|_+
                      +\Lambda^{1/2}\|\psi'\|_+\bigr).
\]

For \(x>\Lambda\), the nonprincipal sum is zero and the corrected principal sum equals \(-I\psi/x\). Therefore

\[
\boxed{\ \|E_\chi\psi\|_2
       \le C_\chi(\|\psi\|_++\Lambda\|\psi'\|_+)\ }.               \tag{2.2}
\]

In particular, on \(D_\Lambda\),

\[
\|E_\chi\psi\|_2\le C_\chi\Lambda^2\|\psi\|_+.                    \tag{2.3}
\]

The same summation argument gives continuity from Schwartz raw functions to \(L^2(dt)\). One explicit sufficient bound is in terms of

\[
\|\psi'\|_1+\|\psi\|_1+\sup_{u>0}u^2|\psi(u)|+|\psi(0)|.
\]

For \(x\le1\), use the variation discrepancy. For \(x\ge1\), use
\(\sum_n|\psi(nx)|\le\zeta(2)x^{-2}\sup u^2|\psi(u)|\), and include the principal \(|I\psi|/x\) term. This continuity is useful for rapidly decreasing truncation errors below.

Write

\[
M\psi(s)=\int_0^\infty\psi(u)u^{s-1}\,du.
\]

For compactly supported piecewise \(H^1\) raw functions, \(M\psi\) is holomorphic on \(\Re s>0\), and

\[
\int_{\mathbb R}E_\chi\psi(t)e^{(s-1/2)t}\,dt
       =L(s,\chi)M\psi(s).                                         \tag{2.4}
\]

For a nonprincipal character this follows first on \(\Re s>1\), then by analytic continuation and the bounded small-\(x\) theta estimate. In the principal case, regularize at \(x=1\); the identity

\[
\int_0^1\!\Bigl(\sum_n\psi(nx)-I\psi/x\Bigr)x^{s-1}dx
+\int_1^\infty\!\sum_n\psi(nx)x^{s-1}dx+\frac{I\psi}{s-1}
=\zeta(s)M\psi(s)
\]

continues the initial identity. On \(0<\Re s<1\), it is exactly (2.4) with the globally corrected theta sum. On the constrained domain \(I\psi=0\), the upper support is \(t\le L\), where \(L=\log\Lambda\).

Every nontrivial zero \(\rho=1/2+\alpha+i\gamma\), of multiplicity \(m\), thus gives the exact moment identities

\[
\int_{\mathbb R}t^kE_\chi\psi(t)e^{(\alpha+i\gamma)t}\,dt=0,
\qquad 0\le k<m,\quad\psi\in D^0_\Lambda.                         \tag{2.5}
\]

All these integrals converge: at the left end the theta bound gives \(E\psi(t)=O_\psi(e^{t/2})\), and every nontrivial zero has \(\Re\rho>0\).

## 3. Polynomial Gram control

### 3.1 A direct lower bound

By (1.3), choose a fixed \(a=a_q>0\), small enough, such that

\[
\int_0^{a/\Lambda}|\psi(u)|^2du\le\frac14\|\psi\|_+^2
\qquad(\psi\in D_\Lambda).                                       \tag{3.1}
\]

Put \(N=\lceil\Lambda^2/a\rceil\). On the constrained domain, the uncorrected theta sum has upper support \(x\le\Lambda\), and finite Möbius inversion is exact:

\[
\psi(x)=\sum_{n\le\Lambda/x}\mu(n)\chi(n)\Theta_\chi\psi(nx).
\]

Indeed, expanding the right side leaves the divisor sum \(\sum_{d\mid k}\mu(d)\), so only \(k=1\) survives. Define \(U\psi(t)=e^{t/2}\psi(e^t)\) and \(F=E_\chi\psi\). Then, for \(\log(a/\Lambda)\le t\le L\),

\[
U\psi(t)=\mathcal M_NF(t),\qquad
\mathcal M_NF(t)=\sum_{n\le N}\mu(n)\chi(n)n^{-1/2}F(t+\log n).      \tag{3.2}
\]

Extra terms vanish by the upper support. The translation operators are unitary and

\[
\|\mathcal M_N\|\le\sum_{n\le N}n^{-1/2}\le2\sqrt N.
\]

Combining this with (3.1) proves

\[
\boxed{\ \|E_\chi\psi\|_2\ge c_\chi\Lambda^{-1}\|\psi\|_+\ },
\qquad \psi\in D^0_\Lambda.                                     \tag{3.3}
\]

This proves injectivity and positivity of the finite Gram form without a zero-spacing hypothesis.

### 3.2 The logarithmic improvement supplied by the permitted Möbius estimate

For each fixed \(A,B>0\), partial summation of the permitted twisted Möbius estimate gives

\[
\sup_{|\tau|\le N^A}
\left|\sum_{n\le N}\mu(n)\chi(n)n^{-1/2-i\tau}\right|
\le C_{\chi,A,B}\frac{\sqrt N}{(\log N)^B}.                         \tag{3.4}
\]

For precision about uniformity, first discard \(n\le\sqrt N\) at cost \(O(N^{1/4})\). For \(\sqrt N\le x\le N\), the twist range \(|\tau|\le N^A\) is contained in \(|\tau|\le x^{2A}\). Apply the assumed estimate with exponent \(2A\), then partial summation. The discarded term is absorbed by \(\sqrt N/(\log N)^B\).

A high-frequency estimate allows this bounded-frequency multiplier estimate to control the whole raw norm. The Euler product, functional equation, and the permitted polynomial strip growth imply the deliberately weak convexity estimate

\[
|L(1/2+i\tau,\chi)|\le C_\chi(1+|\tau|)^{3/8}.                   \tag{3.5}
\]

Here is the input map: on \(\Re s=5/4\), the Euler product gives boundedness; on \(\Re s=-1/4\), the functional equation and the gamma ratio give growth \((1+|\tau|)^{3/4}\). The three-lines/Phragmén–Lindelöf argument justified by the permitted polynomial strip bounds gives the midpoint exponent \(3/8\). In the principal case first remove the pole using a rational factor bounded above and below at large height. No subconvexity or zero-free line is needed for (3.5).

One integration by parts, followed by (1.2)–(1.3), gives

\[
M\psi(s)=\frac{\Lambda^s\psi(\Lambda^-)}s
             -\frac1s\int_0^\Lambda u^s\psi'(u)du,
\qquad
|M\psi(1/2+i\tau)|
\le C_\chi\frac{\Lambda^2\|\psi\|_+}{1+|\tau|}.                  \tag{3.6}
\]

The lower endpoint term vanishes because \(\Re s>0\). Plancherel, (2.4), and (3.5) imply, for the Mellin-frequency cutoff \(\mathcal P_{>R}\),

\[
\|\mathcal P_{>R}E_\chi\psi\|_2
 \le C_\chi\Lambda^2R^{-1/8}\|\psi\|_+.                           \tag{3.7}
\]

Use (3.4) with \(A=16\) and split (3.2) at \(R=N^{16}\). The low-frequency term is at most
\(C_B\sqrt N(\log N)^{-B}\|E\psi\|_2\); the high-frequency term is at most
\(2\sqrt N C\Lambda^2N^{-2}\|\psi\|_+=O(\Lambda^{-1})\|\psi\|_+\).
Absorb the latter using (3.1). Therefore, for every fixed \(B>0\),

\[
\boxed{\ \|\psi\|_+
 \le C_{\chi,B}\frac{\Lambda}{(\log\Lambda)^B}\|E_\chi\psi\|_2\ },
\qquad \psi\in D^0_\Lambda.                                     \tag{3.8}
\]

If the finite inclusion \(j\) is an isometry for the raw half norm, its Gram operator consequently satisfies

\[
c_{\chi,B}\Lambda^{-2}(\log\Lambda)^{2B}I
 \le G\le C_\chi\Lambda^4I.                                      \tag{3.9}
\]

The constants and the threshold depend on \(B\). There is no claim uniform in \(B\).

## 4. The exterior Mellin kernel

This section proves the estimate needed for trace transfer; it does not assume that a small raw Fourier leakage automatically implies a small normalized theta leakage.

For \(0<\Re s<1\), define the linear functional

\[
A_s(f)=\int_0^1\Theta_\chi f(y)y^{s-1}dy.
\]

For compactly supported piecewise smooth \(f\), subtract the \(y>1\) part of (2.4). This gives

\[
A_s(f)=\int_0^\infty f(u)k_{\chi,s}(u)du,                          \tag{4.1}
\]

where, up to irrelevant values at integers,

\[
k_{\chi,s}(u)=u^{s-1}
 \left(L(s,\chi)-\sum_{n\le u}\chi(n)n^{-s}\right)
 +\delta_\chi\frac1{1-s}.                                        \tag{4.2}
\]

For a nonprincipal character, summation by parts against bounded character sums gives, for \(u\ge1\),

\[
|k_{\chi,s}(u)|\le C_{\chi,\sigma}\frac{1+|s|}{u},\qquad\sigma=\Re s.
                                                                         \tag{4.3}
\]

For the principal character, Euler summation gives

\[
\zeta(s)-\sum_{n\le u}n^{-s}
   =\frac{u^{1-s}}{s-1}+O_\sigma((1+|s|)u^{-\sigma}),
\]

and the added \(1/(1-s)\) cancels the leading term after multiplication by \(u^{s-1}\). Thus (4.3) holds in that case too. Differentiating the summation-by-parts integrals gives, on each fixed interior vertical line and for fixed \(r\),

\[
|\partial_s^r k_{\chi,s}(u)|
 \le C_{\chi,\sigma,r}(1+|s|)\frac{(1+\log u)^r}{u}.               \tag{4.4}
\]

Near zero, \(k_{\chi,s}\) is locally integrable, although generally not square integrable when \(\sigma=1/2\). Only its large-\(u\) tail will be put in \(L^2\).

### 4.1 Its band projection is zero, with one principal evaluation term

Set

\[
\mathcal F_qf(v)=q^{-1/2}\widehat f(v/q).
\]

The primitive theta–Poisson formula in these conventions is

\[
E_\chi f(t)=\frac{\tau(\chi)}{\sqrt q}
                  E_{\bar\chi}(\mathcal F_q f)(-t).              \tag{4.5}
\]

For the principal even character this is the usual corrected identity with \(q=1\). It follows directly from
\(\sum_{a\bmod q}\chi(a)e^{2\pi i ma/q}=\bar\chi(m)\tau(\chi)\).

If \(f\) is Schwartz with Fourier support in \([-1/q,1/q]\), then \(\mathcal F_qf\) is supported in \([-1,1]\). Thus, for a nonprincipal character, \(E_\chi f(t)=0\) for \(t<0\), and

\[
A_s(f)=0.                                                        \tag{4.6}
\]

For the principal character, the corrected formula instead gives
\(\Theta_1f(y)=-f(0)/2\) on \(0<y<1\), so

\[
A_s(f)=-\frac{f(0)}{2s}.                                         \tag{4.7}
\]

The functional in (4.1) is continuous on the fixed bandlimited \(L^2\) space: use local integrability of the kernel and the bandlimited supremum bound near zero, and its \(L^2\) tail away from zero. Smooth compactly supported Fourier transforms are dense in that band space. Hence (4.6)–(4.7) extend to every fixed-band \(L^2\) function. This extension, rather than an unjustified \(L^2\) assertion about the full singular kernel, is what is needed below.

### 4.2 Applying the identity to the finite cutoff

Let \(R=\Lambda^2\), and dilate the raw function by

\[
f(v)=\Lambda^{-1/2}\psi(v/\Lambda).
\]

This is an isometry for the half norm. Its time interval is \([-R,R]\), its concentration band is \([-1/q,1/q]\), and it belongs to the spectral subspace of
\(K_R=P_RB_{1/q}P_R\) with eigenvalues at least \(c\).
Put \(g=B_{1/q}(K_R|_{D_R})^{-1}f\). Then

\[
f=P_Rg,\qquad \|g\|_+\le c^{-1}\|f\|_+.
\]

In the principal constrained case, \(g(0)=f(0)=0\). Applying (4.6) or (4.7) to \(g\) and then (4.1) to \(f\) gives the exact identity

\[
A_s(f)=-\int_R^\infty g(u)k_{\chi,s}(u)du.                         \tag{4.8}
\]

Consequently,

\[
|A_s(f)|\le C_{\chi,\sigma}(1+|s|)R^{-1/2}\|f\|_+.               \tag{4.9}
\]

The rescaling identity is

\[
\int_{t<-L}E_\chi\psi(t)e^{(s-1/2)t}dt
              =\Lambda^{1/2-s}A_s(f).                            \tag{4.10}
\]

At \(s=1/2+i\tau\), (4.9) therefore proves

\[
\boxed{\
\left|\widehat{\mathbf1_{(-\infty,-L)}E_\chi\psi}(\tau)\right|
 \le C_\chi(1+|\tau|)\Lambda^{-1}\|\psi\|_+.
\ }                                                             \tag{4.11}
\]

Combine (4.11) with the improved Gram bound (3.8): for every fixed \(B>0\),

\[
\left|\widehat{\mathbf1_{(-\infty,-L)}E_\chi\psi}(\tau)\right|
 \le C_{\chi,B}(1+|\tau|)L^{-B}\|E_\chi\psi\|_2.                  \tag{4.12}
\]

More generally, differentiate (4.8)–(4.10), using (4.4). For fixed \(s=1/2+\alpha+i\gamma\), \(0<\Re s<1\), and integer \(r\ge0\),

\[
\left|\int_{t<-L}t^rE_\chi\psi(t)e^{(\alpha+i\gamma)t}dt\right|
 \le C_{s,r,B}\Lambda^{-\alpha}L^{r-B}\|E_\chi\psi\|_2.            \tag{4.13}
\]

This is the estimate used for critical zeros and left-half-plane zeros. It applies equally to repeated zeros.

## 5. Full trace transfer is proved

Let \(z_1,\ldots,z_d\) be any orthonormal basis of \(E_\chi D^0_\Lambda\), and let \(Q\) be its projection. On the constrained domain the upper support is \(t\le L\). Put

\[
a_j(\tau)=\widehat{S_Lz_j}(\tau),\qquad
b_j(\tau)=\widehat{\mathbf1_{(-\infty,-L)}z_j}(\tau).
\]

Bessel's inequality gives

\[
\sum_j|a_j(\tau)|^2\le2L.                                        \tag{5.1}
\]

The norm of the scalar functional in (4.12) on the finite image space is the square root of \(\sum_j|b_j(\tau)|^2\). Therefore

\[
\sum_j|b_j(\tau)|^2
 \le C_{\chi,B}^2(1+|\tau|)^2L^{-2B}.                              \tag{5.2}
\]

No factor equal to the dimension is lost here. Hence

\[
\left|\sum_j|\widehat z_j(\tau)|^2-\sum_j|a_j(\tau)|^2\right|
\le C_{\chi,B}\sqrt L(1+|\tau|)L^{-B}
     +C_{\chi,B}^2(1+|\tau|)^2L^{-2B}.                            \tag{5.3}
\]

Let \(V(e^u)f(t)=f(t-u)\), and \(V_h=\int h(u)V(e^u)du\). Its multiplier for the stated Fourier convention is \(H(i\tau)\). For \(h\in C_c^\infty\), this multiplier is Schwartz. Integrating (5.3) gives

\[
\operatorname{Tr}(QV_h)-\operatorname{Tr}(QS_LV_hS_L)\longrightarrow0.
                                                                         \tag{5.4}
\]

In fact the difference is \(O_{\chi,h,B}(L^{1/2-B})\) for every fixed \(B\). Since

\[
\int H(i\tau)d\mu_\Lambda(\tau)
 =2Lh(0)-\operatorname{Tr}(QS_LV_hS_L),
\]

we have proved unconditionally from the permitted inputs that

\[
\boxed{\
2Lh(0)-\operatorname{Tr}(QV_h)
   =\int H(i\tau)d\mu_\Lambda(\tau)+o(1).
\ }                                                             \tag{5.5}
\]

Thus the requested full trace limit follows from the main defect-measure convergence if that remaining assertion is established. Equation (5.5) is not conditional on that convergence.

## 6. The stated zero measure is well-defined and tempered

Let \(\mu_{\rm zero}=\sum_\rho m_\rho\nu_{\alpha,\gamma}\). The local zero count implies
\(N_\chi(T)=O_\chi((T+1)\log(T+2))\).
Since \(|\alpha|<1/2\), for a fixed Schwartz test \(F\) and \(|\gamma|\ge2\), splitting at \(|\tau-\gamma|=|\gamma|/2\) gives

\[
\int |F(\tau)|\,d\nu_{\alpha,\gamma}(\tau)
 \le C_F(1+|\gamma|)^{-2}.                                        \tag{6.1}
\]

For \(\alpha=0\), the same estimate follows from Schwartz decay. The series converges absolutely, including multiplicities. Similarly,

\[
\mu_{\rm zero}([-T,T])\le C_\chi(T+1)\log(T+2).                    \tag{6.2}
\]

For this last bound, zeros with \(|\gamma|\le2T+2\) contribute their count, and the remaining Poisson tails are bounded by
\(C(T+1)\sum_{|\gamma|>2T+2}m_\rho/\gamma^2\).
No zero separation is used.

## 7. Complete lower bound by every zero, with multiplicity

For every nonnegative Schwartz test \(F\), the following lower bound is proved:

\[
\boxed{\quad
\liminf_{\Lambda\to\infty}\int F\,d\mu_\Lambda
       \ \ge\ \int F\,d\mu_{\rm zero}.
\quad}                                                          \tag{7.1}
\]

### 7.1 Right-half-plane zeros

Fix a finite multiset of zeros with \(\alpha>0\). On \(t\le0\), the associated finite exponential-polynomial model space has an orthonormal Takenaka–Malmquist basis. If its zeros in an ordering, with repetitions, are \(z_j=\alpha_j+i\gamma_j\), its boundary transforms can be written

\[
\widehat r_j(\tau)=
 \frac{\sqrt{2\alpha_j}}{\alpha_j+i(\tau-\gamma_j)}
 \prod_{k<j}\frac{-\alpha_k+i(\tau-\gamma_k)}
                    {\alpha_k+i(\tau-\gamma_k)}.
\]

For completeness, this finite-dimensional model fact has an elementary proof. On the negative-time space, multiplication by
\(b_z(s)=(s-z)/(s+\bar z)\) is convolution with
\(\delta_0-2\alpha e^{\bar zt}\mathbf1_{t\le0}\). It preserves that space and is isometric because its boundary modulus is 1. Its adjoint has one-dimensional kernel: the equation for a vector \(g\) in that kernel is
\(g(t)=2\alpha e^{-zt}\int_{-\infty}^t e^{zu}g(u)du\), whose derivative gives \(g'=\bar zg\). Hence the cokernel is exactly the span of \(e^{\bar zt}\). Iterating this orthogonal decomposition produces the displayed basis. Partial fractions show that its inverse transforms are the exponential-polynomial moment vectors, including repeated zeros. In particular,

\[
\frac{|\widehat r_j(\tau)|^2}{2\pi}
 =\frac{\alpha_j}{\pi((\tau-\gamma_j)^2+\alpha_j^2)}.               \tag{7.2}
\]

Repeated factors produce the required polynomial-exponential vectors. By (2.5), every translate \(r_j(t-L)\) is exactly orthogonal to the finite theta image. Truncating it to \([-L,L]\) changes its norm by \(o(1)\), because in the anchored coordinates only \(t<-2L\) is removed. The Fourier-energy measures of these truncated vectors converge on bounded tests to (7.2).

### 7.2 Left-half-plane zeros

For a finite multiset with \(\alpha<0\), take the analogous orthonormal model basis \(\ell_j\) supported on \(t\ge0\). Each basis vector is a finite linear combination of
\(t^k e^{(\alpha-i\gamma)t}\), with derivative orders less than the corresponding multiplicities, and

\[
\frac{|\widehat\ell_j(\tau)|^2}{2\pi}
 =\frac{|\alpha_j|}{\pi((\tau-\gamma_j)^2+\alpha_j^2)}.             \tag{7.3}
\]

Put \(v_{j,L}(t)=S_L(t)\ell_j(t+L)\). For each term in such a basis vector, use (2.5) to replace its moment over \([-L,L]\) by minus its left exterior moment. The factor from translating by \(L\) is \(\Lambda^\alpha\); it cancels the \(\Lambda^{-\alpha}\) in (4.13). Polynomial factors cost only fixed powers of \(L\). Choosing \(B\) larger than these powers shows

\[
\|Qv_{j,L}\|_2=o(1).                                             \tag{7.4}
\]

The truncated vectors become orthonormal and their Fourier-energy measures tend to (7.3).

### 7.3 Critical zeros

Fix a critical zero \(1/2+i\gamma\) of multiplicity \(m\). Let \(p_0,\ldots,p_{m-1}\) be orthonormal polynomials on \([-1,1]\), with \(\deg p_k=k\), and put

\[
v_{\gamma,k,L}(t)
 =L^{-1/2}p_k(t/L)e^{-i\gamma t}\mathbf1_{[-L,L]}(t).
\]

For the same \(\gamma\), these vectors are exactly orthonormal. For distinct fixed \(\gamma\)'s, their cross inner products tend to zero by an oscillatory integral on \([-1,1]\). Expanding the polynomial and using (2.5), then (4.13) with \(\alpha=0\), gives

\[
\|Qv_{\gamma,k,L}\|_2\le C_{\gamma,k,B}L^{-B-1/2}=o(1).            \tag{7.5}
\]

Their Fourier transforms satisfy

\[
\widehat v_{\gamma,k,L}(\tau)
 =\sqrt L\int_{-1}^1p_k(x)e^{iL(\tau-\gamma)x}dx.
\]

After the substitution \(\omega=L(\tau-\gamma)\), Plancherel and dominated convergence show

\[
\int F(\tau)\frac{|\widehat v_{\gamma,k,L}(\tau)|^2}{2\pi}d\tau
 \longrightarrow F(\gamma).                                     \tag{7.6}
\]

Thus the multiplicity is exactly \(m\), with no need to separate nearby zeros uniformly as their heights grow: only a fixed finite multiset is used at this stage.

### 7.4 Combining the three kinds of zeros

For a fixed finite multiset of all kinds of zeros, the above vectors have Gram matrix tending to the identity. Right and left boundary vectors have asymptotically disjoint exponentially localized ends. Their inner products with each critical bulk vector are \(O(L^{-1/2})\), since the boundary vectors have uniformly bounded \(L^1\) norms and the critical vectors have supremum \(O(L^{-1/2})\).

Project these vectors by \(I-Q\), and orthonormalize. Equations (7.4)–(7.5) and the right-boundary exact orthogonality show that the resulting orthonormal vectors \(w_{j,L}\in\operatorname{ran}(I-Q)\) differ in \(L^2\) norm by \(o(1)\) from the original vectors, all of which are supported in \([-L,L]\).

For \(F\ge0\), let \(T_F\) be the Fourier multiplier by \(F\). Then

\[
\int F\,d\mu_\Lambda
 =\operatorname{Tr}((I-Q)S_LT_FS_L)
 \ge\sum_j\langle S_LT_FS_Lw_{j,L},w_{j,L}\rangle.
\]

The norm errors change the right side by \(o(1)\), because \(T_F\) is bounded. Equations (7.2), (7.3), and (7.6) give the contribution of the fixed finite zero multiset. Exhaust the zeros and use positivity and (6.1). This proves (7.1).

## 8. Quantitative forward approximation by the finite prolate spaces

This section records exactly what can be transferred from the permitted one-sided closure theorem by elementary prolate estimates.

For a smooth \(f\) supported strictly inside \([-\Lambda,\Lambda]\), let

\[
\epsilon_k(f)=\left\|\mathbf1_{|\xi|>\Lambda/q}
                       (2\pi i\xi)^k\widehat f(\xi)\right\|_2.
\]

By the spectral gap (1.1),

\[
\|(I-\Pi_\Lambda)f\|_+\le C\epsilon_0(f).                         \tag{8.1}
\]

For an interior derivative estimate, put
\(v=(K|_{D_\Lambda})^{-1}\Pi_\Lambda f\). Spectral calculus gives
\(\|v-f\|_+\le C\epsilon_0(f)\). Since \(\Pi_\Lambda f=PBv\),

\[
\|\partial^k(\Pi_\Lambda f-f)\|_{L^2(0,\Lambda)}
 \le C(\Lambda/q)^k\epsilon_0(f)+\epsilon_k(f).                    \tag{8.2}
\]

Combining (8.2) for \(k=0,1\) with (2.2),

\[
\|E_\chi(\Pi_\Lambda f-f)\|_2
 \le C_\chi\bigl((1+\Lambda^2)\epsilon_0(f)
                                      +\Lambda\epsilon_1(f)\bigr).\tag{8.3}
\]

For fixed smooth \(\phi\) supported strictly inside \((-1,1)\), define
\(D_a\phi(u)=a^{-1/2}\phi(u/a)\). Its Fourier tails at \(a=\Lambda\) start at rescaled frequency \(\Lambda^2/q\). Schwartz decay in frequency therefore gives, for every fixed \(M\),

\[
\|E_\chi(\Pi_\Lambda D_\Lambda\phi-D_\Lambda\phi)\|_2
 =O_{\phi,M}(\Lambda^{-M}).                                      \tag{8.4}
\]

The intertwining identity is

\[
E_\chi D_a\phi(t)=E_\chi\phi(t-\log a).
\]

The same conclusion holds at the left boundary for a fixed Schwartz \(\phi\) whose Fourier support lies strictly inside \([-1/q,1/q]\), with \(a=\Lambda^{-1}\). First cut off \(D_{\Lambda^{-1}}\phi\) smoothly at a fixed fraction of \(\Lambda\). Its discarded raw tail is sampled at argument of size \(\Lambda^2\), and is superpolynomially small in every needed Schwartz seminorm. The remaining Fourier leakage is superpolynomially small because the uncut function lies strictly within the allowed band. Apply (8.3).

The estimates also imply superpolynomial accuracy of \(\psi(0)\) and \(I\psi\), by the interval trace inequality and Cauchy–Schwarz. Consequently fixed principal constraints can be restored, when necessary, by the two independent correction seeds constructed in the next section.

It follows from the permitted one-sided closure theorem that **each fixed** profile in the one-sided closed theta image, translated to the corresponding moving boundary, has distance tending to zero from the finite image space. Indeed, first approximate the fixed profile to accuracy \(\varepsilon\) by a fixed smooth raw generator, apply (8.4), and then let \(\varepsilon\downarrow0\).

This conclusion contains no uniform rate over the unit ball of the closed image, and no rate for a family of profiles whose length or frequency content grows with \(L\). It cannot silently be substituted for such a rate in a trace argument.

## 9. The two principal polar traces are proved

This proof avoids any assumption about a well-conditioned Gram matrix of a particular choice of quotient vectors.

For the principal character, use the full graph map

\[
J\psi=(E\psi,\psi(0),I\psi)\in\mathcal H\oplus\mathbb C^2,
\qquad\mathcal H=L^2(\mathbb R,dt).
\]

Let \(M_\Lambda=J(D_\Lambda)\), and
\(N_\Lambda=J(D^0_\Lambda)=E(D^0_\Lambda)\oplus0\).

### 9.1 An asymptotically pure mean coordinate

Choose an even \(\phi\in C_c^\infty((-1,1))\) with
\(\phi(0)=0\) and \(I\phi=1\). Put

\[
f^{I}_\Lambda(u)=\Lambda^{-1}\phi(u/\Lambda)
                     =\Lambda^{-1/2}D_\Lambda\phi(u).
\]

Then \(If^I_\Lambda=1\), \(f^I_\Lambda(0)=0\), and
\(\|Ef^I_\Lambda\|_2=\Lambda^{-1/2}\|E\phi\|_2\).
Equations (8.3)–(8.4) show that projecting this seed to \(D_\Lambda\) changes its theta image and both coordinates by a superpolynomially small amount.

### 9.2 An asymptotically pure value coordinate

Choose an even Schwartz function \(\phi\) with smooth Fourier transform supported strictly inside \((-1,1)\), such that
\(\phi(0)=1\) and \(I\phi=\widehat\phi(0)/2=0\). Such a function is obtained by taking an even smooth Fourier bump supported away from zero and normalizing its integral.
Put

\[
f^0_\Lambda(u)=\phi(\Lambda u).
\]

Then \(f^0_\Lambda(0)=1\), \(If^0_\Lambda=0\), and
\(\|Ef^0_\Lambda\|_2=\Lambda^{-1/2}\|E\phi\|_2\).
Smoothly truncate at a fixed fraction of \(\Lambda\), and project to \(D_\Lambda\). The left-boundary approximation after (8.4) gives superpolynomial errors in the theta image and both coordinates.

The two resulting coordinate vectors form a matrix tending to the identity. Invert that matrix to obtain exact raw vectors \(r^0_\Lambda,r^I_\Lambda\in D_\Lambda\) satisfying

\[
(r^0_\Lambda(0),Ir^0_\Lambda)=(1,0),\qquad
(r^I_\Lambda(0),Ir^I_\Lambda)=(0,1),
\]

and

\[
\|Er^0_\Lambda\|_2+\|Er^I_\Lambda\|_2=O(\Lambda^{-1/2}).           \tag{9.1}
\]

Thus the coordinate map has rank 2 for all sufficiently large \(\Lambda\).

### 9.3 Projection and trace comparison

Let \(W_\Lambda=E(D^0_\Lambda)\). The orthogonal complement
\(U_\Lambda=M_\Lambda\ominus N_\Lambda\) has dimension 2. Subtracting the \(N_\Lambda\) projection from \(Jr^0_\Lambda,Jr^I_\Lambda\) shows that \(U_\Lambda\) is the graph of an operator

\[
A_\Lambda:\mathbb C^2\longrightarrow\mathcal H,
\qquad \|A_\Lambda\|=O(\Lambda^{-1/2}).
\]

Therefore its orthogonal projection converges in trace norm to the projection onto \(0\oplus\mathbb C^2\). Explicitly, the graph projection is

\[
\begin{pmatrix}
A(I+A^*A)^{-1}A^*&A(I+A^*A)^{-1}\\
(I+A^*A)^{-1}A^*&(I+A^*A)^{-1}
\end{pmatrix},
\]

and the difference has uniformly bounded rank and operator norm \(O(\|A\|)\).

Under \(D_a\), the coordinates transform by
\(\psi(0)\mapsto a^{-1/2}\psi(0)\) and \(I\psi\mapsto a^{1/2}I\psi\). Hence the integrated action is

\[
T_h=V_h\oplus H(-1/2)\oplus H(1/2).
\]

Writing \(Q^J_\Lambda\) for projection onto \(M_\Lambda\), and \(Q^0_\Lambda\) for projection onto \(W_\Lambda\), we have the exact orthogonal decomposition
\(Q^J_\Lambda=(Q^0_\Lambda\oplus0)+P_{U_\Lambda}\). It follows that

\[
\boxed{\
\operatorname{Tr}(Q^J_\Lambda T_h)
 -\operatorname{Tr}(Q^0_\Lambda V_h)
 \longrightarrow H(-1/2)+H(1/2).
\ }                                                             \tag{9.2}
\]

The error from this argument is \(O_h(\Lambda^{-1/2})\). This proves the requested polar addition independently of the unresolved main defect limit.

## 10. Finite compact-character sums

The extension from fixed characters is algebraic once the fixed-character limit is available. A Bruhat test on the rational idele class group is smooth and compactly supported in the logarithmic norm variable and locally constant in its compact totally disconnected variable. A common open subgroup fixes its compact-variable dependence. The resulting compact quotient is finite, so finite Fourier inversion gives

\[
\Phi(e^t,u)=\sum_{\chi\in\mathcal C}\!h_\chi(t)\chi(u),
\qquad h_\chi\in C_c^\infty(\mathbb R),\quad |\mathcal C|<\infty.
\]

Consequently no uniformity in an infinite family of conductors is needed to sum already-proved fixed-character limits. The principal polar addition occurs only in the trivial-character summand. This does not repair the unresolved fixed-character upper bound.

## 11. Exact remaining gate and failed inference

The missing assertion is

\[
\limsup_{\Lambda\to\infty}\int F\,d\mu_\Lambda
 \le\int F\,d\mu_{\rm zero}
\qquad(F\in\mathcal S(\mathbb R),\ F\ge0).                         \tag{11.1}
\]

One must also control the Schwartz tails uniformly, for example through a bound

\[
\mu_\Lambda([-T,T])\le C_\chi(1+T)^A
\]

with constants independent of sufficiently large \(\Lambda\), or another bound that genuinely suffices for the requested topology. The trivial Bessel bound only gives density at most \(2L/(2\pi)\), which is not uniform and cannot supply this step.

The proved Gram control and exterior-tail control remove two possible technical obstructions, but they do not show that the annihilators generated by the zeros exhaust the limiting defect. The qualitative one-sided closure theorem gives approximation of each fixed profile. A trace over a growing logarithmic interval requires uniform approximation of a growing family; exchanging these quantifiers is invalid. In particular, fixed-profile density does not rule out a positive residual defect, or a slowly diverging defect, spread over increasingly many directions.

A successful continuation would need to derive an exhaustion/saturation estimate, with the required uniformity, from the stated closure theorem and the actual prolate cutoff. I have not derived such an estimate. No RH assumption, zero separation, or unproved task-specific approximation lemma has been substituted for it in this note.

## 12. Input ledger

- **Landau–Widom transition:** used only to obtain the two fixed spectral gaps in (1.1).
- **Primitive theta–Poisson:** used to obtain the annihilation identity (4.6) and its principal evaluation correction (4.7).
- **Euler product, functional equation, polynomial strip growth:** used to obtain the weak convexity estimate (3.5).
- **Uniform twisted Möbius estimate:** used only for (3.4), then the logarithmic gain in (3.8).
- **Local zero count:** used for absolute convergence and tempered growth of the proposed limiting zero measure.
- **One-sided closure theorem:** used only for the fixed-profile consequence stated after (8.4), not as a quantitative trace theorem.
- **Elementary analysis and finite-dimensional linear algebra:** used for the remaining displayed estimates, moment constraints, finite Blaschke model bases, orthonormalization, and the graph-projection comparison.

**Final status of the target:** trace transfer and polar completion are proved; the full zero-measure lower bound is proved; the matching upper bound and uniform finite-defect frequency mass remain open in this independent attempt. Therefore this note does not certify the requested main convergence theorem.

**Self-audit checkpoint:** 2026-11-25 02:30:52 UTC. The band-annihilation argument was checked using continuity of the singular-kernel functional on the fixed band space, not by treating its full kernel as an L² function. The principal evaluation correction was retained and canceled only by the imposed value constraint.
