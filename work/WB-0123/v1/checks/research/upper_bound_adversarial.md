# Adversarial audit of the upper bound and completeness arguments

**Date:** 25 November 2026.  
**Role:** Fresh targeted proof auditor, using the same inherited model.  
**Scope:** The rational prolate cutoff and the $\mathbb Q(\sqrt{-3})$ high-concentration Hankel cutoff.  
**Protocol:** I read the proof files and their named local dependencies before writing this audit. I did not read the existing review or audit records. I made no changes to the paper.

## 1. Finding

**I found no blocking mathematical flaw in the upper/completeness chain inspected here.** In particular, I did not find an illicit inference from the all-zero lower bound to equality, a circular invocation of the asserted limit, an omitted principal row, a hidden zero-separation hypothesis, or an unjustified exchange of a growing zero packet with the cutoff limit.

This is a targeted verification of the manuscript's supplied proof, not a claim to have independently reconstructed the theorem from its statement. The verdict is also not a certification of every earlier arithmetic input or of the manuscript's unrelated extensions. The rational inverse-Gram estimate, the improper Mellin identities, and the Hecke finite-packet estimate remain named dependencies. I inspected the local proofs relevant to their use, and separately checked the primary Burnol closure source and the stated cusp-form subconvexity input. I did not re-prove the external short-interval theorem underlying the rational Gram estimate.

The crucial positive finding is that the manuscript supplies two distinct arguments where two are needed:

1. A fixed-frequency endpoint decomposition identifies the entire local defect, including the complementary Hardy model spaces.
2. A separate all-pole parametrix gives a polynomial bound at moving frequency height, without attempting to orthonormalize a growing packet quantitatively.

Their separation is mathematically substantive. The first argument may have constants depending badly on a fixed reciprocal $a/L$. The second replaces that reciprocal estimate by a combined-residue estimate and pays only a logarithmic rank cost for nearby zeros.

## 2. Audit map and exact locators

Line numbers refer to the files as read for this audit.

| Link in the argument | Locators | Result |
|---|---|---|
| Abstract endpoint theorem and its order of limits | `paper/local_upper_asymptotic.tex`, lines 23–142 | Valid under the stated hypotheses; the boundary identification is proved, not assumed. |
| Critical input packet and its scalar contribution | `paper/local_upper_asymptotic.tex`, lines 145–200 | Valid; bounded inverse Gram matrices replace any false exact commutation assertion. |
| Rational strict-margin graph approximation | `paper/arithmetic_local.tex`, lines 23–84; `paper/cutoff_estimates.tex`, lines 36–92 | The needed estimate is an operator estimate, so it applies to Hilbert–Schmidt columns without dimension-dependent constants. |
| Fixed $a/L$, real poles, and dual reciprocal | `paper/arithmetic_local.tex`, lines 157–217; `paper/hecke_local_upper.tex`, lines 356–392 | Pole prescriptions and zero-jet cancellations give the claimed polynomial bulk and one-sided boundary behavior. |
| Boundary decomposition and outside-input term | `paper/arithmetic_local.tex`, lines 219–282; `paper/hecke_local_upper.tex`, lines 394–427 | Algebra and support directions check. The necessary $S_LC_a(1-S_L)$ term is present. |
| Principal corrections and coordinate restoration | `paper/arithmetic_local.tex`, lines 284–342; `paper/hecke_local_upper.tex`, lines 121–178, 257–282, 429–473 | Both mean and value rows are present. Their constants and support cutoffs check. |
| Half-line closure | `paper/arithmetic_local.tex`, lines 95–141; `paper/hecke_local_upper.tex`, lines 300–343 | The identified inner factor is the zero Blaschke product; the principal pole introduces no additional inner zero. |
| Fixed-packet annihilation and model-space exhaustion | `paper/arithmetic_local.tex`, lines 344–366; `paper/hecke_local_upper.tex`, lines 475–533 | The finite-packet rates dominate the fixed polynomial bulk before packet exhaustion. |
| Reciprocal estimate without root separation | `paper/unconditional_tightness.tex`, lines 17–150; `paper/hecke_local_upper.tex`, lines 548–642 | Combined principal parts admit polynomial bounds independently of individual residue size. |
| All-pole bulk and boundary estimates | `paper/unconditional_tightness.tex`, lines 152–265; `paper/hecke_local_upper.tex`, lines 644–727 | The moment conditions remove the whole positive-time residue polynomial before estimation. |
| Moving-height principal rows and mass bound | `paper/unconditional_tightness.tex`, lines 298–371; `paper/hecke_local_upper.tex`, lines 743–821 | Fixed derivative budgets and the threshold $L\geq H^D$ give a genuine uniform polynomial mass bound. |

## 3. The abstract endpoint criterion does not assume completeness

Write $A_L=S_LC_a$. The potentially dangerous conclusion is

\[
\lim_{L\to\infty}\|(1-Q_L)A_L\|_{\mathcal S_2}^{2}
=\sigma_a+\|P_{K_+}C_a\|_{\mathcal S_2}^{2}
 +\|P_{K_-}C_a\|_{\mathcal S_2}^{2}.
\]

The manuscript obtains this from a decomposition with fixed Hilbert–Schmidt boundary operators, not merely from a lower bound on zero packets. The proof has three logically separate parts.

First, approximation on $M_\pm$, annihilation on a dense union of finite-dimensional subspaces of $K_\pm$, and contractivity give strong convergence of the translated defect projections on the relevant half-line. There is no need for operator-norm convergence on the entire half-line. If $R_L\to R$ strongly and the $R_L$ are uniformly bounded, then $R_LB\to RB$ in Hilbert–Schmidt norm for fixed Hilbert–Schmidt $B$. Approximation of $B$ by a finite-rank operator proves exactly the asserted upgrade. This validates lines 64–79 of `local_upper_asymptotic.tex`.

Second, the projected boundary operator is identified as $P_KC_a$. This is the step that would fail if the manuscript merely bounded a residual by some unspecified boundary norm. For a fixed finite packet $K_{+,n}$, the identity

\[
\begin{aligned}
\|P_{K_{+,n}}\tau_{-L}F_L\tau_L\|_2
&\leq \|Q_L\tau_LP_{K_{+,n}}\|\,\|F_L\|_2
       +\|(1-Q_L)F_L\|_2
\end{aligned}
\]

is legitimate: insert $Q_L+(1-Q_L)$ on the output of $F_L$, then use adjoints in the first term. If $\|F_L\|_2=O(L^d)$, choose the fixed-packet decay exponent $N>d$. The packet index $n$ is held fixed throughout. Thus no height-uniform or packet-uniform estimate is being smuggled into this inequality.

The opposite boundary tends to zero after this finite output projection because $B_-^*$ is compact and translations of a fixed $L^2$ vector tend weakly to zero. On the left side, the translated input projection tends strongly to zero; applying the adjoint to an orthonormal basis of the fixed output packet gives convergence to $P_{K_{+,n}}C_a$ in Hilbert–Schmidt norm. This proves the exact operator identity

\[
P_{K_{+,n}}B_+=P_{K_{+,n}}C_a
\]

for each $n$. Exhaustion occurs only after that identity has been obtained. See lines 84–126.

Third, the two translated boundary residuals become Hilbert–Schmidt orthogonal. Truncating their output ranges to bounded intervals makes the translated ranges disjoint for large $L$; the discarded norms are small uniformly in the translations. Finally, the critical input packet and its orthogonal complement split the squared Hilbert–Schmidt norm exactly. This validates lines 128–142.

**Attempted objection and disposition.** I looked for a limit interchange of the form “first exhaust all zeros, then use a finite-packet estimate with a constant depending on the exhaustion.” The proof does not make that interchange. It establishes an identity for each fixed packet, then uses density on fixed Hilbert–Schmidt operators. The polynomial bulk assumption is essential, and its use is explicit.

## 4. Fixed-frequency inversion and the strict-margin bulk

### 4.1 Real pole subtraction

For fixed compact frequency support, the prescription

\[
b(\tau)=a(\tau)/L(1/2+i\tau,\chi)
\]

with negative-time boundary values at real poles is a compactly supported distribution. One may take the smooth Taylor quotient at each real zero, subtract a finite sum of compactly cut off principal parts, and leave a smooth compactly supported remainder. Its inverse transform is smooth; its positive tail is Schwartz, while its negative tail consists of a finite exponential polynomial plus a Schwartz remainder. Smoothness of $a$, rather than analyticity of $a$, suffices for this real-axis division.

The input projection $W_L=S_L-P_{0,L}$ imposes every required moment

\[
\int_{-L}^{L}f(s)s^j e^{i\gamma s}\,ds=0,
\qquad 0\leq j<m_\gamma.
\]

For output $t<-L$, the exponential-polynomial part of the kernel has $t-s<0$ for every input $s\in[-L,L]$. Expanding its polynomial in $t-s$ shows that the entire polynomial contribution is annihilated. The remainder is a Schwartz quadrant kernel. The positive exterior quadrant is already Schwartz. On the middle interval, the fixed finite pole order gives a polynomial in $L$. The same statements hold after any fixed output derivative. This supplies the Hilbert–Schmidt Sobolev bound on $T_L=U^{-1}C_bW_L$.

The equality $E_\chi T_L=C_aW_L$ is an equality of the closed Mellin multipliers: multiplication by the analytic $L$-factor cancels the prescribed real poles exactly. No off-line inverse bound enters this fixed-frequency argument. The constants may depend on how small $L$ is near the chosen real interval; that dependence is allowed at this stage.

Relevant locators are `arithmetic_local.tex`, lines 163–191, and `hecke_local_upper.tex`, lines 363–379.

### 4.2 The dual column

The rational Fourier identity produces the reciprocal of the conjugate character after reflection, with the explicit analytic conductor phase $q^{-i\tau}$. A reflected real-pole prescription differs from the chosen prescription by delta derivatives. The reflected input zero jets annihilate those delta derivatives. The fixed conductor translation is harmless and places the dual raw endpoint at the required target endpoint $-L$.

In the Hankel case, the exact identity

\[
L_K(s,\bar\chi)g_c(s)
=\varepsilon_{\bar\chi}L_K(1-s,\chi)
\]

gives

\[
\frac{g_c(s)}{L_K(1-s,\chi)}
=\frac{\varepsilon_{\bar\chi}}{L_K(s,\bar\chi)}.
\]

Thus the gamma quotient is removed by the functional equation in the dual reciprocal, rather than estimated as an uncontrolled multiplier. This is particularly useful in the moving-height argument. See `arithmetic_local.tex`, lines 193–217, and `hecke_local_upper.tex`, lines 381–392 and 715–726.

### 4.3 Raw approximation is upgraded before projecting the arithmetic image

The rational operator estimate in `arithmetic_local.tex`, lines 23–84, first bounds the raw concentration error of the strict-margin operator $P^pB^pP^p$, then interpolates it with a coarse logarithmic Sobolev bound. The theta multiplier bound is applied only after interpolation. This avoids the invalid inference that small raw $L^2$ error alone makes the theta images close.

The operator formulation also avoids a growing-column problem. If the raw column operator has Hilbert–Schmidt norm $O(L^d)$, multiplying it by an arbitrarily strong strict-margin operator error still tends to zero. All derivative orders used for graph interpolation are fixed in advance.

The Hankel counterpart is `hankel_high_concentration.tex`, lines 207–236, using `hankel_cutoff_estimates.tex`, lines 169–238. The high-concentration spectral gap costs $\Lambda^{M/2}$, but $M=56$ is fixed, and strict-margin raw errors have every polynomial rate. The fixed loss is absorbed by taking a stronger raw decay exponent. The coarse $H_D^s$ bound remains polynomial because the selected space is contained in the fixed-threshold space.

For the Hecke theta map, the graph exponent $3/8<1/2$ is an explicit subconvexity input, not a consequence of degree-two convexity. The cited cusp-form theorem indeed states the $t^{1/3}\log t$ bound with no weight-one exclusion; its discussion also separately includes the weight-one finite-image cases (Booker et al., 2019, Theorem 1.1 and the footnote in Lemma 2.2). This supports the use in `hecke_arithmetic_main.tex`, lines 219–235. I did not re-audit every external input in the reducible branch.

## 5. Boundary decomposition and its range assumptions

Let $A$ denote the soft time cutoff, $B$ the soft band cutoff, $P_+=1_{t\leq L}$, and $g=ABA T$. Put

\[
\mathcal R_0
=S_LE(1-A)T+S_LE(1-B)AT+P_+E(1-A)BAT.
\]

Direct expansion gives

\[
\mathcal R_0
=S_LET+(P_+-S_L)EBAT-P_+Eg.
\]

For a nonprincipal character, the band support gap kills the second term and raw time support kills $(1-P_+)Eg$. Therefore the displayed residual identity is exact. The manuscript's cutoff directions are correct: the last term has only the upper target cutoff, while the middle term obtains its lower-endpoint interpretation from the theta–Fourier or theta–Hankel identity.

The cross errors replace $AT$ by $T$ in the middle term and $BAT$ by $AT$ in the last term. The first raw endpoint error, after upper translation, has kernel

\[
(1-p(e^t))\kappa(t-s)1_{[-2L,0]}(s).
\]

The output coordinate is bounded below, and the input coordinate is nonpositive. Hence only a bounded portion of the polynomial negative tail is encountered, while the unbounded part of the quadrant lies in the Schwartz positive tail. This gives a fixed Hilbert–Schmidt limit. The finite critical-packet correction disappears by strong convergence of the translated packet projection, after composition with the fixed Hilbert–Schmidt kernel. The finite output derivatives needed for the cross errors obey the same reasoning.

The nonprincipal decomposition is at `arithmetic_local.tex`, lines 250–270, and `hecke_local_upper.tex`, lines 410–425. The Hankel cross estimate at lines 199–244 is adequate: in logarithmic coordinates $\mathcal D^N$ is $e^{-Nt}$ times a fixed differential polynomial, and $e^{-Nt}$ is bounded on the upper-boundary support. Rescaling changes the opposite spectral radius to $\Lambda^2$, giving arbitrary polynomial decay with fixed derivative budgets.

The additional input contribution is essential:

\[
S_LC_a(1-P_{0,L})
=S_LC_aW_L+S_LC_a(1-S_L).
\]

The two outside-input quadrants of the second term have fixed Hilbert–Schmidt limits because $\check a$ is Schwartz. They are included at `arithmetic_local.tex`, lines 272–278, and `hecke_local_upper.tex`, lines 426–427. Without them the abstract identification would only recover an input-half-line compression. Their presence removes this possible obstruction.

The target cutoffs give the required boundary ranges $B_+\mathcal H\subset\mathcal H_-$ and $B_-\mathcal H\subset\mathcal H_+$. The far opposite target cutoff can be removed after translation by strong convergence on the fixed Hilbert–Schmidt limit. Thus the range assumptions in the abstract theorem are actually supplied.

## 6. Principal sector: explicit check of both rows

The principal-sector constants can be checked in one notation. Let the principal theta subtraction be $-rIf\,e^{-t/2}$, and let the raw involution satisfy

\[
(\mathcal Tf)(0)=c_0If,
\qquad I(\mathcal Tf)=f(0)/c_0.
\]

For the rational even Fourier transform, $r=1$, $c_0=2$. For the Eisenstein-field Hankel transform, $r=r_K=c/6$, $c_0=c$. Choose $I\beta=1$, $\beta(0)=0$, and set

\[
b_+=D_\Lambda\beta,
\qquad b_-=c_0^{-1}\mathcal TD_\Lambda\beta.
\]

Their matrix for the normalized functionals $I/\sqrt\Lambda$, $\mathrm{ev}_0/\sqrt\Lambda$ is exactly the identity:

\[
\begin{pmatrix}
I b_+/\sqrt\Lambda&I b_-/\sqrt\Lambda\\
b_+(0)/\sqrt\Lambda&b_-(0)/\sqrt\Lambda
\end{pmatrix}
=\begin{pmatrix}1&0\\0&1\end{pmatrix}.
\]

For $g=ABA T$, define $r_+=Ig/\sqrt\Lambda$, $r_-=g(0)/\sqrt\Lambda$, and $g^0=g-b_+r_+-b_-r_-$.

The exact expansion from the previous section gives

\[
S_LET-Eg
=\mathcal R_0
+rIg\,e^{-t/2}1_{t>L}
+(r/c_0)g(0)e^{t/2}1_{t<-L}.
\]

Here $g(0)=(BAT)(0)$ because the soft time cutoff equals one at zero. Adding $Eb_+r_++Eb_-r_-$ cancels the two displayed polar tails exactly, leaving

\[
S_LET-Eg^0
=\mathcal R_0
+1_{t\leq L}Eb_+r_+
+1_{t\geq-L}Eb_-r_-.
\]

This is precisely the two-row correction claimed in the manuscript. No third polar row is missing. It is unnecessary for $Eb_+$ to have a lower support gap or for $Eb_-$ to have an upper support gap; their surviving half-line pieces are the boundary operators.

The mean row reduces, up to a superpolynomial cross error, to $\Lambda^{-1/2}I(A^2T)$. After translation, its kernel is obtained by integrating against $e^{t/2}p(e^t)^2$. The value row uses the dual column and the weight $c_0e^{t/2}p(e^t)$. These weights have exponential negative tails and bounded upper support. For a fixed reciprocal kernel, their resulting unprojected row kernels lie in $L^2(s\leq0)$, with polynomial input moments. The translated critical projections tend strongly to zero, so the projected rows converge in unweighted $L^2$. The fixed output profiles are $L^2$ on their respective half-lines, making the corrections Hilbert–Schmidt.

The paper correctly avoids deriving point evaluation from $H_D^{3/8}$ or $H_D^{5/16}$. It uses raw $L^2$ smallness and an ordinary local derivative bound with the one-dimensional trace inequality, then sums by Cauchy–Schwarz over columns. The mean coordinate is handled by compact-support Cauchy–Schwarz and the rapidly decaying exterior part of the dual correction profile. Consequently the projected two-by-two coordinate matrix converges to the identity and can be inverted with a bounded norm for large cutoff. Restoring the constraints is a graph-small correction.

**Attempted objection and disposition.** A uniform polynomial input-moment bound after orthogonal projection would be unjustified. The rational text explicitly disclaims that claim; the moving-height Hecke text does so too. The actual principal boundary estimate only needs the unweighted $L^2$ row norm. That norm is preserved by right composition with an orthogonal projection.

## 7. Half-line closure and model-space completeness

The core images are supported in the correct target half-line and are stable under raw contractions. The closed image is therefore invariant under the half-line translation semigroup. Beurling–Lax identifies such a nonzero closed subspace with an inner multiple of the half-plane Hardy space. The subsequent identification of that inner factor needs three checks, all of which are present.

### Common zeros

For nonprincipal characters, the transforms are $L(s,\chi)\mathcal M\phi(s)$. A sufficiently narrow bump can make the second factor nonzero at any one prescribed point. The common zeros, with their minimal common orders, are exactly those of $L$ in the Hardy half-plane.

For the principal core, $\psi=(u\partial_u+1)\phi$ gives multiplier

\[
(1-s)\zeta(s)\mathcal M\phi(s),
\]

or its Dedekind-zeta analogue. The value at $s=1$ is nonzero after the simple pole is canceled. This creates no new inner zero. In fact the differentiated family covers every compactly supported smooth mean-zero profile: for such $\psi$,

\[
\phi(u)=u^{-1}\int_0^u\psi(v)\,dv
\]

is again compactly supported in $(0,1)$, and $(u\phi)'=\psi$. Thus there is no hidden loss from using the differentiated family. The value-at-zero condition is automatic on this core.

### Singular factor and delay

Each nonzero generator continues analytically through every finite boundary point. The inner factor of such an $H^2$ function has no singular measure on an interval of continuation where the function is nonzero; an isolated finite-order boundary zero does not support a singular atom. A single generator therefore excludes a continuous singular measure, and the finite-order argument excludes atoms at its isolated zeros. The common inner divisor cannot contain a finite-boundary singular factor.

A common exponential inner factor would impose a fixed terminal gap below logarithmic zero on every target image. Bumps whose supports approach raw $u=1$ contradict such a gap: in the upper part of that interval the theta sum has only its leading term. The differentiated principal bump still has zero mean and a nonzero leading term arbitrarily close to the endpoint. Thus there is no common delay.

Burnol's primary paper gives the relevant invariant-subspace mechanism and, in its number-field proof, fixes standard finite local vectors while varying smooth archimedean profiles supported in $(0,1)$ (Burnol, 2001, Theorem 3.2; arXiv version, pp. 14–15). Its zeta discussion separately explains the finite-boundary singular-factor and delay checks (arXiv version, pp. 6–7). The manuscript's principal two-constraint argument is an additional explicit verification; it does not have to be inferred directly from Burnol's unconstrained principal normalization.

### Exhaustion by finite packets

For a pure Blaschke product, the reproducing kernels and derivative kernels at its zeros span a dense subspace of its model space. Equivalently, finite subproducts give nested model spaces exhausting the full space. Repetition records multiplicity. The finite Malmquist basis gives the boundary diagonal

\[
\sum_{\rho\text{ in packet}}
\frac{2|\alpha_\rho|}{(\tau-\gamma_\rho)^2+\alpha_\rho^2}.
\]

The manuscript proves the finite calculation at `harmonic.tex`, lines 117–150. Positive monotone exhaustion and the zero-count summability at lines 34–58 prove that $P_{K_\pm}C_a$ is Hilbert–Schmidt and give the all-zero Poisson trace. No uniform inverse Gram estimate for an increasing set of close zeros is needed.

For the rational upper endpoint, the exponential rate in `unconditional_lower.tex`, lines 171–179, implies every fixed negative logarithmic power. At the lower endpoint, the freely chosen logarithmic exponent in the inverse-Gram input supplies those powers, as used at lines 162–170. For the Hecke cutoff, `hecke_arithmetic_main.tex`, lines 379–458, supplies a fixed negative power of $\Lambda$, which is more than enough. Truncating a fixed off-line half-line jet at the opposite endpoint has exponentially small error. These facts establish the finite-packet hypothesis of the abstract theorem with the required quantifiers.

## 8. Moving-frequency reciprocal: the no-separation argument

### 8.1 Polynomial reciprocal bounds on a surrounding contour

The rectangle lemma uses a fixed-size disk at height $T$, a polynomial upper bound for $L$, and the Euler-product lower bound at a center to the right of one. Jensen bounds the local zero count by $N_0=O(\log H)$, $H=2+|T|$. Dividing out the disk Blaschke factors leaves a zero-free analytic function with polynomial upper bound. Harnack applied to a constant minus its logarithmic modulus gives a polynomial reciprocal bound on a smaller fixed disk.

The vertical lines are chosen by averaging the sum of the logarithms of the distances to the real projections of all the disk zeros. The product lower bound $e^{-CN_0}$ implies an individual distance lower bound of that size because every factor has been truncated at one. A strip width at least a fixed negative power of $H$, made smaller by an $N_0$ factor if necessary, preserves a comparable product bound. The horizontal sides are a fixed distance from the critical strip. Thus the contour reciprocal bound is polynomial without any assumption about gaps between zeros.

### 8.2 Why large individual residues are harmless

Let $P(z)=\prod_{k=1}^{N}(z-z_k)$, and let $R(z)$ be the proper rational sum of the principal parts of $G(z)=z^j/F_\chi(z)$ at all packet roots. The polynomial numerator $Q=PR$ can be represented using

\[
\frac{P(z)-P(w)}{z-w}
\]

inside the contour integral. This is a polynomial in $z$ of degree $N-1$. On a fixed-size contour, its coefficients in powers of $z-T$ cost at most $C^N$, multiplied by the polynomial contour bound for $G$. Since $N=O(\log H)$, that cost is polynomial in $H$. No coefficient formula with an inverse root gap is required.

For $z$ inside the contour, $G(z)-R(z)$ is the holomorphic Cauchy remainder. In the transition strips one moves a vertical contour through a zero-free region. For real $z$ outside the bump support, the remainder is $-R(z)$, whose rational tail has the stated $1/|z-T|$ decay, with fixed derivatives improving that decay. This proves the real $L^2$-Sobolev bounds for the smooth remainder.

The difference of the two inverse-transform residue polynomials equals the integral around the surrounding contour. On a bounded time interval, the exponential in that integral is uniformly bounded. Thus the *combined* difference is polynomially bounded even when individual residues diverge as roots merge or approach the axis.

These details validate `unconditional_tightness.tex`, lines 50–149, and the corresponding Hecke lemma. A useful presentational strengthening would be to display the formula involving $(P(z)-P(w))/(z-w)$; it makes the absence of gap denominators immediate. Its omission is not a missing mathematical input.

### 8.3 The all-pole packet and the bulk estimate

The packet projection removes the span of

\[
1_{[-L,L]}t^j e^{-i\overline{z_k}t}.
\]

Consequently the input Fourier transforms vanish at every $z_k$, with multiplicity. The conjugation here is correct under the manuscript's Fourier convention.

A proper rational function with denominator $P$ has a Newton expansion in successive inverse factors. Its coefficients can be bounded from the polynomial numerator using complete homogeneous polynomials or polynomial divided differences; only $C^N$ combinatorial factors occur, not inverse root gaps. Division by $z-z_k$ can be performed using the decaying first-order integration kernel, whose modulus is at most one. The zero moment forces the result to vanish beyond the other endpoint, so it remains supported in $[-L,L]$. Each division costs at most $2L$; it removes one required zero and preserves the rest. The first factor can be estimated in Hilbert–Schmidt norm and the remaining factors in operator norm. Thus a $j$-factor term costs at most $(2L)^j$.

Adding the smooth remainder yields

\[
\|UT_{L,T}\|_{\mathcal S_2(L^2,H^j)}
\leq H^{C_j}(1+L)^{N+C_j}.
\]

Fixed logarithmic output derivatives cost only fixed powers of $H$, because the output frequency support is compact near $T$. This is exactly the allowed bulk growth; its exponent in $L$ is not asserted to be independent of the packet size.

### 8.4 Uniform boundary estimate

After upper translation, the input lies in $[-2L,0]$ and still satisfies all exponential moment conditions. The entire positive-time residue polynomial $R_+(t-s)$, extended to all $t-s$, is annihilated by those conditions. Subtract it before taking norms. On the boundary quadrant $t\geq-A$, $s\leq0$, the rational kernel that remains is

\[
1_{t-s<0}\bigl(R_-(t-s)-R_+(t-s)\bigr).
\]

Its support is the fixed triangle $-A\leq t\leq s\leq0$. The contour bound from the preceding subsection therefore gives the required polynomial Hilbert–Schmidt bound. The smooth remainder is controlled by its fixed weighted time $L^2$ norms, obtained from the frequency derivative estimates by Plancherel. Right composition with the packet projection cannot increase the norm.

For each output derivative one uses the principal parts of $z^j/F_\chi(z)$ afresh. This correctly includes the distributional terms at time zero that would be missed by differentiating only a piecewise residue formula. The dual argument uses the exact functional equation already checked.

The elementary $F(z)=z^2+a^2$ example in `unconditional_tightness.tex`, lines 267–282, is consistent with this algebra: the remaining rational kernel is $1_{t<s}\sinh(a(t-s))/a$, uniformly bounded on the triangle as $a\downarrow0$. It is a relevant stress test, not a proof by numerical example.

## 9. Moving-height principal rows and passage to Schwartz tests

For $\theta_k(t)=e^{t/2}p(e^t)^k$, the derivative $(\partial_t-1/2)\theta_k$ has compact support. Hence

\[
\widehat\theta_k(z)
=-\frac{\widehat{(\partial_t-1/2)\theta_k}(z)}{1/2+iz}.
\]

The only possible pole of this continuation is at $z=i/2$. The reflected numerator has its possible pole at $-i/2$. Neither lies in a fixed-size rectangle centered at sufficiently large real height. Thus the analytic-numerator version of the rectangle lemma applies.

The upper mean row is the restriction to $s\leq0$ of

\[
\check{\bigl(b_T\widehat\theta_2(-\cdot)\bigr)}(-s),
\]

followed by the translated input projection. On $-s\geq0$, the residue part is the reflected positive-time residue polynomial. Its exponential moments are precisely those annihilated by the input packet. The smooth remainder has polynomial $L^2$ norm. The value row is the same dual calculation with the stated factor $c_0\widehat\theta_1(-\cdot)$. No uniform weighted norm after projection is needed. The output polar profiles have fixed translated norms, so both rank-one principal boundaries obey polynomial Hilbert–Schmidt bounds uniformly in $L$.

The strict-margin estimate remains an operator estimate with fixed derivative budgets. Combining it with the bulk estimate gives an error of the form

\[
H^C(1+L)^{C\log H+C}e^{-\eta L}.
\]

The exponent $M=56$ in the Hecke cutoff is not being enlarged with $H$. Nor is the number of derivatives being enlarged with the zero count. Only the elementary bulk power $N=O(\log H)$ changes.

A fixed threshold $L\geq H^D$ makes all the approximation errors at most one. Indeed the logarithm of the error is at most

\[
C\log H+(C\log H+C)\log(1+L)-\eta L,
\]

which is negative and eventually decreasing throughout that range for a sufficiently large fixed $D$. Above the threshold, contractivity of $1-Q_\Lambda$ bounds the boundary residual by $H^C$. The removed input packet has rank $O(\log H)$, and $\|C_{a_T}\|\leq1$, so its squared Hilbert–Schmidt contribution is at most that rank. There is no use here of an inverse Gram matrix for this moving packet and no need for its vectors to be well separated.

Below the threshold, the exact Bessel bound

\[
0\leq\frac{d\mu_\Lambda}{d\tau}\leq\frac{L}{\pi}
\]

gives the required polynomial estimate directly. Bounded frequency heights are handled by a single fixed compact test and the already proved local convergence, with the remaining bounded cutoff range covered by the same Bessel estimate. Finally, a Schwartz test is summed over unit intervals against the polynomial mass bound; its tails are uniformly summable. This proves the claimed extension of vague convergence without an illicit interchange of a moving frequency window and a local asymptotic.

## 10. Classification of the concerns tested

| Concern | Classification after inspection | Explanation or useful expansion |
|---|---|---|
| Lower bounds alone cannot prove equality | Genuine general concern, avoided here | The finite-output projection argument identifies $P_KB=P_KC_a$ exactly. |
| A multiplier does not commute with a finite critical packet projection | Genuine general concern, avoided here | The critical packet proof uses column errors and a convergent inverse Gram matrix. |
| Boundary terms might contain only an input-half-line compression | Genuine general concern, avoided here | Both outside-input quadrants of $S_LC_a(1-S_L)$ are included. |
| Principal mean subtraction may leave a value row | Genuine general concern, avoided here | The value row is explicit, with factors $1/2$ and $c^{-1}$ in the respective normalizations. |
| A principal pole might add an unwanted Hardy inner zero | Not a flaw in the supplied proof | The factor $1-s$ cancels the simple pole and has nonzero limiting product at $s=1$. |
| Analytic continuation alone is cited too briefly to exclude singular factors | Expository expansion useful, not blocking | The Hecke version gives the local nonzero-interval and finite-order-zero explanation; the same argument applies rationally. |
| A growing packet may have arbitrarily ill-conditioned Gram matrices | Genuine general concern, avoided in the mass bound | Only orthogonal projection contractivity and the rank bound are used there. |
| Individual residues may explode in a near-real zero cluster | Genuine general concern, avoided here | The proof subtracts a whole residue polynomial and estimates the combined contour integral. |
| Principal projected input moments may fail to stay uniformly bounded | True warning, but no invalid use found | The proof needs and claims only unweighted row $L^2$ bounds after projection. |
| Deep Hankel selection might lose approximation through its shrinking gap | Not a flaw for fixed $M$ | The gap costs a fixed power of $\Lambda$, absorbed by arbitrary strict-margin decay. |
| The proof might silently use convexity for a degree-two exponent below $1/2$ | Not found | The subconvexity input is explicit and has the required fixed-form scope. |

The most useful editorial additions would be the explicit nonprincipal/principal residual expansion in Sections 5–6 of this audit, the polynomial-numerator contour identity in Section 8, and a single sentence fixing the order “$L\to\infty$ at fixed packet, then packet exhaustion.” These are explanations of arguments already supported by the supplied hypotheses. I did not find a new estimate that would have to be assumed to complete the inspected upper bound.

## 11. Limits of this verdict

The analysis concerns fixed characters and conductors, the exact rational prolate cutoff defined in the manuscript, and the Eisenstein-field Hankel cutoff with fixed exponent $M=56$. It does not establish conductor-uniform estimates, the analogous claim for the earlier $1/2$-threshold Hankel cutoff, or a higher-rank generalization. It also does not settle any separate claim obtained by comparing the harmonic-measure limit with a different zero distribution.

The earlier statement-only failures described in the assignment are not evidence of a mathematical counterexample. After reading the supplied upper argument directly, I can account for its completeness mechanism. The appropriate conclusion from this targeted audit is that **the inspected upper/completeness proof survives the attempted attacks, subject to its stated arithmetic and classical analytic dependencies**.

## References

Booker, A. R., Milinovich, M. B., & Ng, N. (2019). Subconvexity for modular form $L$-functions in the $t$ aspect. *Advances in Mathematics, 341*, 299–335. https://doi.org/10.1016/j.aim.2018.10.037  
Primary version inspected: https://arxiv.org/pdf/1707.01576, version 3, Theorem 1.1 on printed p. 2 and the footnote in Lemma 2.2 on printed p. 4. The statement covers primitive holomorphic cusp forms of arbitrary level; the weight-one cases are not excluded.

Burnol, J.-F. (2001). An adelic causality problem related to abelian $L$-functions. *Journal of Number Theory, 87*(2), 253–269. https://arxiv.org/abs/math/0001013  
Primary version inspected: https://arxiv.org/pdf/math/0001013, version 3, the Beurling–Lax and inner-factor discussion on printed pp. 6–7, and Theorem 3.2 with the number-field construction on printed pp. 14–15.

The manuscript files and their exact local locators are listed in Section 2; subsequent sections state the narrower locators for each calculation. No pre-existing review record was used as evidence for this verdict.
