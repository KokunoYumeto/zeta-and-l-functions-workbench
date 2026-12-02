# Independent derivation from the theorem statement

Date: 2026-11-24. Reviewer: independently delegated mathematical reviewer. Model: inherited from the parent; a numerical reasoning-effort setting is not exposed to this reviewer.

## Independence and verdict

I have not opened the proposed paper, the workbench proof, or any research files before writing this record. The only mathematical inputs treated as established are the statements supplied in the assignment: the prolate edge inequalities, the stated Möbius estimate, theta–Poisson summation, the stated bounds for the Dirichlet function and zero count, and the one-sided Hardy closure theorem. I do not use an unstated quantitative strengthening of any of them.

**Verdict at this stage: neither a complete proof nor a counterexample to the actual proposed construction.** Several exact components, including the normalization of the off-line Cauchy measure and a one-sided lower bound, can be independently proved. The decisive finite-section approximation, inverse-Gram control, uniform local mass bound, and trace transfer have not been established. The theorem must not be reported as independently re-proved on the basis of this record.

The precise outstanding issue is an order-one, frequency-local trace approximation for the orthogonal projection onto the actual theta image of the selected prolate space. Qualitative Hardy density and an approximation in the raw Hilbert norm do not supply that assertion. An explicit example below proves that qualitative density/strong convergence can coexist with arbitrarily large local defect mass.

## 1. Conventions and the claim being reviewed

Let \(L=\log\Lambda\), and let \(P=P_\Lambda\) and \(B=B_{\Lambda/q}\) be the raw time and band projections. Work in the parity sector prescribed by \(\chi(-1)\), with the positive-half-line raw norm. Let \(R_\Lambda\) be the projection onto the specified prolate eigenfunctions of \(PBP\). For the principal character, intersect this raw space with the two constraints \(I\psi=\psi(0)=0\).

Write \(T\psi=\Theta_\chi\psi\) for the theta transform, including the stated principal subtraction. Let \(Q_\Lambda\) be the orthogonal projection onto its finite-dimensional image. If \(z_1,\ldots,z_d\) is any orthonormal basis of that image, let \(S_L\) be multiplication by \(1_{[-L,L]}\).

The Fourier convention is

\[
\widehat f(\tau)=\int_{\mathbb R}f(t)e^{i\tau t}\,dt,
\qquad \|f\|_2^2=\int_{\mathbb R}|\widehat f(\tau)|^2\frac{d\tau}{2\pi}.
\]

For convolution \(V(h)f=h*f\), its multiplier is \(H(i\tau)\), where \(H(z)=\int h(t)e^{zt}\,dt\). The proposed positive compressed defect is

\[
d\mu_\Lambda(\tau)=\left(2L-\sum_{j=1}^d|\widehat{S_Lz_j}(\tau)|^2\right)\frac{d\tau}{2\pi}.
\]

For a zero \(\rho=\sigma+i\gamma\), put \(a_\rho=|\sigma-1/2|\). The proposed limiting zero measure is

\[
\mathcal Z_\chi=\sum_\rho m_\rho\mu_\rho,
\quad d\mu_\rho(\tau)=\frac{a_\rho}{\pi((\tau-\gamma)^2+a_\rho^2)}d\tau\quad(a_\rho>0),
\quad\mu_\rho=\delta_\gamma\quad(a_\rho=0).
\]

All assertions below distinguish the compressed defect from the original trace involving \(Q_\Lambda\).

## 2. Theta images are well defined and the finite Gram matrix is invertible

### 2.1 Square integrability

For nonprincipal primitive \(\chi\), its additive partial sums are bounded. If \(\psi\) is smooth on \([0,\Lambda]\) and zero beyond \(\Lambda\), summation by parts gives, uniformly for \(u>0\),

\[
\left|\sum_{n\ge1}\chi(n)\psi(nu)\right|
\le C_\chi\left(\|\psi\|_\infty+\int_0^\Lambda|\psi'(v)|\,dv\right).
\]

The jump at the time-cutoff endpoint is included in the variation bound. The sum is zero for \(u>\Lambda\). Therefore \(T\psi(t)\) is zero for \(t>L\) and is \(O_\psi(e^{t/2})\) as \(t\to-\infty\), so it belongs to logarithmic \(L^2\).

For the principal character, the elementary sum–integral comparison gives the same boundedness for

\[
\sum_{n\ge1}\psi(nu)-\frac{I\psi}{u}.
\]

In the constrained space \(I\psi=0\), the theta image again vanishes above \(L\). These arguments apply to each finite linear combination of the time-supported prolate eigenfunctions. They do not assert a bound independent of \(\Lambda\) or of the prolate index.

### 2.2 Exact finite Möbius inversion

Set \(A_\chi\psi(u)=\sum_{n\ge1}\chi(n)\psi(nu)\). For every \(u>0\), only finitely many terms occur, and complete multiplicativity gives

\[
\sum_{k\le\Lambda/u}\mu(k)\chi(k)A_\chi\psi(ku)
=\sum_{m\le\Lambda/u}\chi(m)\psi(mu)\sum_{k\mid m}\mu(k)
=\psi(u).
\]

The same identity holds almost everywhere when the functions are regarded as equivalence classes. Consequently \(T\) is injective on the nonprincipal raw space and on the principal constrained raw space. For the principal unconstrained transform, vanishing above \(L\) first forces \(I\psi=0\), after which the same argument proves injectivity.

If \(\psi_1,\ldots,\psi_d\) is a raw orthonormal basis and \(G_{jk}=\langle T\psi_j,T\psi_k\rangle\), then \(G\) is strictly positive definite for every fixed \(\Lambda\). In coordinates,

\[
Q_\Lambda=T\,G^{-1}T^*.
\]

This is a finite-dimensional fact. It gives **no quantitative lower bound** on \(\lambda_{\min}(G)\), and no bound on a frequency-local quadratic form containing \(G^{-1}\). Those are separate questions.

## 3. Exactly what the stated prolate edge bounds imply

Suppose, as allowed, that selected eigenvalues satisfy \(\nu_j\ge1/4\), and omitted ones satisfy \(\nu_j\le3/4\), for sufficiently large \(\Lambda\). For every \(f\in\operatorname{Ran}P\), expansion in prolate eigenvectors gives

\[
\begin{aligned}
\|(1-R_\Lambda)f\|^2
&\le4\sum_{j\text{ omitted}}(1-\nu_j)|\langle f,\psi_j\rangle|^2\\
&\le4\bigl(\|f\|^2-\langle PBPf,f\rangle\bigr)
=4\|(1-B)f\|^2.
\end{aligned}
\]

Thus

\[
\boxed{\ \|(1-R_\Lambda)f\|\le2\|(1-B)f\|\quad(f\in\operatorname{Ran}P).\ }
\]

Likewise \(\|Bf\|\ge\tfrac12\|f\|\) for \(f\in\operatorname{Ran}R_\Lambda\). If \(g\in\operatorname{Ran}B\), then

\[
\|(1-R_\Lambda)Pg\|\le2\|(1-B)Pg\|
\le2\|(1-P)g\|,
\]

and hence \(\|g-R_\Lambda g\|\le\sqrt5\|(1-P)g\|\).

These are useful and completely quantitative raw-space approximation estimates. They are **not** estimates on theta images. To apply them after \(T\), one needs a suitable theta norm estimate for the errors; to compare orthogonal image projections, one also needs the conditioning of the image map, or a direct argument that bypasses that conditioning.

A two-dimensional example isolates the issue. Let \(T_\epsilon=\operatorname{diag}(\epsilon,1)\), \(E=\operatorname{span}(e_1)\), and \(F_\epsilon=\operatorname{span}(e_1+\epsilon e_2)\). Then the raw projection gap tends to zero, whereas \(T_\epsilon E=\operatorname{span}(e_1)\) and \(T_\epsilon F_\epsilon=\operatorname{span}(e_1+e_2)\) keep a fixed positive angle. This is precisely the type of amplification that an uncontrolled inverse Gram matrix permits.

## 4. Compression positivity and its exact trace identity

For fixed \(\tau\), set \(e_{\tau,L}(t)=1_{[-L,L]}(t)e^{-i\tau t}\). Bessel's inequality gives

\[
\sum_{j=1}^d|\widehat{S_Lz_j}(\tau)|^2
=\sum_{j=1}^d|\langle e_{\tau,L},z_j\rangle|^2
\le\|e_{\tau,L}\|^2=2L.
\]

Therefore \(\mu_\Lambda\) is a nonnegative measure, independently of any prolate, arithmetic, or Hardy theorem. It is basis-independent, and

\[
0\le d\mu_\Lambda(\tau)\le \frac L\pi\,d\tau.
\]

The upper bound grows with \(L\); it is not the claimed uniform polynomial local mass bound.

For \(h\in C_c^\infty\), Plancherel and finite-rank trace cyclicity give the exact identity

\[
\boxed{\ \int H(i\tau)\,d\mu_\Lambda(\tau)
=2Lh(0)-\operatorname{Tr}\bigl(S_LQ_\Lambda S_LV(h)\bigr).\ }
\]

Consequently, the original asserted trace limit also requires

\[
\boxed{\ \operatorname{Tr}\bigl((Q_\Lambda-S_LQ_\Lambda S_L)V(h)\bigr)\longrightarrow0.\ }
\]

This last assertion is not an algebraic consequence of positivity. It is an additional asymptotic estimate.

For example, if \(E_\Lambda=\sum_j\|(1-S_L)z_j\|^2\), the elementary trace-norm estimate only gives

\[
\|Q_\Lambda-S_LQ_\Lambda S_L\|_1\le2\sqrt{dE_\Lambda}.
\]

Since \(d\) grows on the order of \(\Lambda^2\), even \(E_\Lambda\to0\) by itself would not imply the desired trace transfer through this estimate. A frequency-local or smoothing-sensitive estimate can be weaker and more effective, but must actually be proved.

## 5. Mellin zeros and an independently proved one-sided lower bound

### 5.1 Mellin identity and multiplicities

For nonprincipal \(\chi\), dominated convergence applied to finite Dirichlet sums and the variation bound in Section 2 gives, initially and then throughout \(\Re s>0\),

\[
\int_{\mathbb R}(T\psi)(t)e^{(s-1/2)t}\,dt
=L(s,\chi)\,M\psi(s),
\qquad M\psi(s)=\int_0^\infty\psi(u)u^{s-1}\,du.
\]

For principal constrained \(\psi\), the same identity follows first for \(\Re s>1\), then by analytic continuation to \(\Re s>0\): the possible pole at \(1\) is canceled by \(M\psi(1)=I\psi=0\).

Therefore every theta image vanishes, with at least the specified multiplicity, at every nontrivial zero in this Mellin variable. In particular, for \(\rho=1/2+a+i\gamma\) with \(a>0\), every image is orthogonal to the bounded evaluation kernel

\[
k_{\rho,L}(t)=\sqrt{2a}\,e^{a(t-L)}e^{-i\gamma t}1_{(-\infty,L]}(t),
\quad \|k_{\rho,L}\|=1.
\]

This conclusion requires no density theorem and no inverse-Gram estimate.

### 5.2 One zero gives one Cauchy probability measure

Direct integration gives

\[
\left|\widehat{S_Lk_{\rho,L}}(\tau)\right|^2
=\frac{2a}{a^2+(\tau-\gamma)^2}
\left|1-e^{-2L(a+i(\tau-\gamma))}\right|^2.
\]

As \(L\to\infty\), this tends in \(L^1(d\tau)\) to \(2a/(a^2+(\tau-\gamma)^2)\). Since the kernel is orthogonal to the image of \(Q_\Lambda\), Bessel's inequality in the complementary subspace gives

\[
2L-\sum_j|\widehat{S_Lz_j}(\tau)|^2
\ge |\widehat{S_Lk_{\rho,L}}(\tau)|^2.
\]

After multiplying by \(d\tau/(2\pi)\), the limiting lower bound is exactly

\[
\frac{a}{\pi(a^2+(\tau-\gamma)^2)}\,d\tau.
\]

Thus the proposed Cauchy normalization is independently correct for a single right-half-plane zero.

### 5.3 Finitely many zeros and multiplicities

One must not sum the preceding rank-one inequalities for nonorthogonal kernels. Instead, for any finite list \(\lambda_j=a_j+i\gamma_j\), \(a_j>0\), repeated according to multiplicity, form the elementary Blaschke factors

\[
b_j(s)=\frac{s-\lambda_j}{s+\overline{\lambda_j}}.
\]

The finite model space has the orthonormal Malmquist basis

\[
g_j(i\tau)=\left(\prod_{r<j}b_r(i\tau)\right)
\frac{\sqrt{2a_j}}{a_j+i(\tau-\gamma_j)}.
\]

For completeness, its orthogonality follows from the reproducing-kernel evaluation identity: multiplication by a boundary-modulus-one factor is isometric, and each subsequent vector is divisible by the earlier Blaschke factor. Repeated factors encode the derivative constraints. Each basis vector belongs to the Hardy space of transforms of functions supported in \(( -\infty,0]\). Translating those inverse Fourier transforms by \(L\) produces orthonormal vectors orthogonal to every theta image, because the latter has all the stated zero conditions.

The diagonal is exactly

\[
\sum_j|g_j(i\tau)|^2
=\sum_j\frac{2a_j}{a_j^2+(\tau-\gamma_j)^2}.
\]

Compression after translation amounts to cutting the fixed inverse transforms to \([-2L,0]\); this converges in \(L^2\), and the squares of the Fourier transforms therefore converge in \(L^1\). Consequently, for every nonnegative bounded test function \(\varphi\),

\[
\boxed{\ \liminf_{\Lambda\to\infty}\int\varphi\,d\mu_\Lambda
\ge\sum_{\Re\rho>1/2}m_\rho\int\varphi\,d\mu_\rho.\ }
\]

The infinite sum is obtained by first considering arbitrary finite multisets of zeros, then taking their supremum. The assertion is meaningful even if the left-hand side is infinite.

**This is only a one-sided lower bound.** It does not give the contribution of the left-half-plane zeros, does not establish critical-line atoms, does not exclude additional defect, and does not supply a local upper bound.

## 6. What theta–Poisson summation does and does not provide

For nonprincipal primitive \(\chi\), with the prescribed parity and raw Fourier convention, the theta–Poisson relation has the form

\[
\Theta_\chi\psi(t)=W_\chi\,\Theta_{\bar\chi}\widehat\psi(-t-\log q),
\qquad |W_\chi|=1.
\]

If the raw Fourier transform were supported in \([-\Lambda/q,\Lambda/q]\), the right-hand side would vanish for \(t<-L\). This independently confirms that the chosen conductor scale gives the symmetric logarithmic window \([-L,L]\), without an extra \(\log q\) displacement.

The selected prolates, however, are time supported and only approximately band concentrated. The lower logarithmic tail is the theta transform of the Fourier leakage, after reflection and translation. Controlling that tail for a raw orthonormal basis is not enough: the basis that enters the defect is orthonormal after applying theta, and thus contains the inverse Gram matrix.

This is the exact point at which a second-boundary argument must supply a quantitative estimate. The Poisson identity alone does not turn raw leakage into a small trace error.

For critical-line zeros, the Mellin identity does imply \(\widehat z_j(\gamma)=0\), and higher derivatives vanish for multiple zeros. But evaluation on the boundary is not a bounded functional on the one-sided \(L^2\) Hardy space. Therefore the reproducing-kernel argument of Section 5 cannot simply be continued by setting \(a=0\). One needs quantitative control of the lower tail or another finite-section argument to obtain a unit Dirac mass rather than merely a pointwise zero.

## 7. The proposed limiting measure is well defined and tempered

This is a property of the proposed right-hand side, not a proof of convergence to it.

For \(a>0\), the Cauchy Fourier identity gives

\[
\int_{\mathbb R}H(i\tau)\frac{a\,d\tau}{\pi((\tau-\gamma)^2+a^2)}
=\int_{\mathbb R}h(t)e^{i\gamma t-a|t|}\,dt.
\]

For \(a=0\), the same expression is \(H(i\gamma)\). Hence the proposed sum is an exponentially damped Fourier zero sum, and off the critical line it is distinct from the usual evaluation \(H(\rho-1/2)\).

Because nontrivial zeros have \(0<\Re\rho<1\), one has \(0\le a_\rho\le1/2\). The supplied unit-height zero count implies

\[
\mathcal Z_\chi([x,x+1])\ll_\chi\log(3+|x|).
\]

Indeed, zeros within bounded distance of the interval contribute at most their number. For the remaining zeros, each Cauchy mass is bounded by a constant times the inverse square of its distance; summing the unit-height zero count against this square-summable weight gives the displayed bound. Critical-line atoms outside the interval contribute nothing.

Thus \(\mathcal Z_\chi\) is a positive tempered measure, and the sum against every Schwartz function is absolutely convergent. In particular the proposed right-hand side is mathematically well defined for every stated \(h\).

If one could prove vague convergence of \(\mu_\Lambda\) together with

\[
\mu_\Lambda([j,j+1])\le C(1+|j|)^A
\quad\text{with }C,A\text{ independent of sufficiently large }\Lambda,
\]

then convergence on all Schwartz tests would follow by splitting into a compact part and a uniformly summable tail. The uniform mass estimate is therefore a sufficient tightness mechanism, but it is an assertion still requiring proof for the actual finite prolate images.

## 8. Explicit counterexample to the inference from qualitative density

This is **not** a counterexample to the actual arithmetic-prolate theorem. It is a counterexample to a possible proof step: strong convergence/density plus compression positivity does not imply bounded local defect.

For integer \(L\to\infty\), let

\[
e_{k,L}(t)=(2L)^{-1/2}1_{[-L,L]}(t)e^{-i\pi kt/L},
\qquad k\in\mathbb Z.
\]

These form an orthonormal basis of \(L^2([-L,L])\). Set \(N_L=\lceil e^{2L}\rceil\), \(M_L=\lfloor\sqrt L\rfloor\), and let \(Q_L^{\rm ex}\) project onto

\[
\operatorname{span}\{e_{k,L}:M_L<|k|\le N_L\}.
\]

Then \(Q_L^{\rm ex}\to I\) strongly on \(L^2(\mathbb R)\). To see this, first take \(f\in C_c^\infty\). The omitted low-frequency energy is bounded by

\[
\sum_{|k|\le M_L}|\langle f,e_{k,L}\rangle|^2
\le\frac{2M_L+1}{2L}\|f\|_1^2\longrightarrow0.
\]

The omitted high-frequency energy tends to zero by the rapid decay of \(\widehat f(\pi k/L)\) and \(N_L/L\to\infty\). Density and the projection norm bound extend strong convergence to all \(L^2\).

Nevertheless its positive compressed defect has diverging mass on \([-1,1]\). Let \(R_L^{\rm ex}\) include all modes \(|k|\le N_L\). The defect for \(Q_L^{\rm ex}\) equals the nonnegative defect for \(R_L^{\rm ex}\), plus

\[
\sum_{|k|\le M_L}|\widehat e_{k,L}(\tau)|^2\frac{d\tau}{2\pi}.
\]

Each deleted mode has total spectral mass one. Its center is \(\pi k/L=o(1)\), and its mass outside \([-1,1]\) is \(O(1/L)\), uniformly for \(|k|\le M_L\), by the elementary squared-sinc tail estimate. It follows that

\[
\mu_L^{\rm ex}([-1,1])
\ge(2M_L+1)(1-O(L^{-1}))\longrightarrow\infty.
\]

The dimensions can therefore be of the same exponential order in \(L\) as in the intended application, the subspaces can converge strongly to the full ambient space, and positivity can hold, while local trace defects diverge. A quantitative estimate excluding this type of disappearing-frequency concentration is indispensable.

## 9. Principal full graph and the rank-two assertion

Let \(V_\Lambda\) be the principal raw selected space, \(C\psi=(\psi(0),I\psi)\), and

\[
E_\Lambda=\{(T\psi,C\psi):\psi\in V_\Lambda\}\subset L^2(\mathbb R)\oplus\mathbb C^2,
\quad
E^0_\Lambda=\{(T\psi,0):\psi\in V_\Lambda\cap\ker C\}.
\]

Since \(E^0_\Lambda\subset E_\Lambda\),

\[
P_{E_\Lambda}-P_{E^0_\Lambda}
\]

is exactly the orthogonal projection onto \(E_\Lambda\ominus E^0_\Lambda\). Its rank is \(\operatorname{rank}(C|_{V_\Lambda})\le2\); it is exactly two when the two raw functionals are independent on the selected space.

Convergence in trace norm to the vertical projection \(P_{\mathbb C^2}\) is a stronger statement. A sufficient concrete condition is the existence of two lifts \(\psi_{\Lambda,r}\in V_\Lambda\) such that

\[
C\psi_{\Lambda,r}=e_r,
\qquad\|T\psi_{\Lambda,r}\|_2\to0,
\qquad r=1,2.
\]

Indeed, subtract the projection onto \(E^0_\Lambda\) from each \(J\psi_{\Lambda,r}\). The vertical coordinate remains \(e_r\), while the horizontal norm does not increase. The resulting two-dimensional graph tends to the vertical plane, and its projection tends in operator and trace norm to the vertical projection. Conversely, convergence of the projections yields such approximate vertical lifts. Thus this lift construction is an exact, finite-dimensional formulation of the extra principal gate.

The natural scaled narrow and broad raw bumps suggest such lifts, but it still must be shown that projection into the **specified selected prolate space** preserves their boundary coordinates and small theta norms. Raw \(L^2\) approximation alone does not control point evaluation at zero.

Conditional on this trace-norm convergence and on the stated scalar action on the two vertical coordinates, the extra full-graph trace tends to

\[
H(1/2)+H(-1/2)=\int h(t)(e^{t/2}+e^{-t/2})\,dt.
\]

These terms add to the trace and therefore subtract from the corresponding trace defect. This sign should be kept explicit.

## 10. Exact remaining proof obligations

An independent completion must establish, for the actual selected prolate theta spaces, at least the following quantitative assertions or equivalent replacements:

1. **Local image-projection approximation.** Identify the relevant limiting model and control the local spectral trace of the actual image projection, with the full inverse Gram matrix included. An approximation of raw vectors or a closure statement is not enough.
2. **The second boundary and critical zeros.** Prove the estimates that produce the left-half-plane Cauchy contributions and the critical-line Dirac masses, with multiplicity, and exclude all additional defect.
3. **A local upper bound uniform in the cutoff.** Establish \(\mu_\Lambda([j,j+1])\le C(1+|j|)^A\), or another bound strong enough for the requested Schwartz convergence. The elementary bound \(L/\pi\) is inadequate.
4. **Trace transfer.** Prove \(\operatorname{Tr}((Q_\Lambda-S_LQ_\Lambda S_L)V(h))\to0\) for every specified \(h\), retaining the actual image orthonormalization.
5. **Principal vertical lifts.** Prove the two lift estimates in Section 9, including boundary-coordinate control after prolate selection, if the full-graph assertion is part of the theorem.

The supplied Möbius bound, critical-line growth bounds, and one-sided closure theorem may be ingredients in these estimates. I have not derived the needed quantitative assertions from those inputs. In particular, the Möbius bound is a statement about scalar partial sums; the proof still has to show exactly how its powers of \(\log N\), its uniform range in height, and any dependence on derivatives survive prolate projection and inverse-Gram normalization. Without that calculation, referring to it does not close the gate.

## Final independent status

Proved here: finite Gram invertibility; exact raw prolate approximation estimates implied by the stated edge bounds; compression positivity; the exact compressed trace identity; Mellin zero conditions; the right-half-plane Cauchy lower bound including multiplicities; well-definedness and temperedness of the proposed limiting measure; and the precise finite-dimensional reduction of the principal rank-two claim.

Not proved here: convergence to the full claimed zero measure, uniform local mass for the actual construction, transfer to the uncompressed trace, and the principal vertical-lift asymptotics. No proposed-proof text was consulted in obtaining this record. The independent reproof remains incomplete at the quantitative finite-section/image-Gram gate.
