# Targeted review of the supplied local upper and tightness proof

Date: 2026-11-25. This is a **proof-informed targeted review**, not a continuation or relabeling of the statement-only independent derivation.

The statement-only record was completed and frozen before the proposed proof was opened. Its conclusion remains “incomplete independent reproof.” Its SHA-256 is `24ca02626f2081908e906671e9297215dc60ede49014804051e0aaf9d049a498`. This review does not overwrite it.

## Scope and conclusion

Reviewed in detail:

- `paper/arithmetic_local.tex`;
- `paper/local_upper_asymptotic.tex`;
- `paper/unconditional_tightness.tex`;
- supporting `paper/cutoff_estimates.tex` and `paper/unconditional_lower.tex`.

The supplied primary-input statements, including the Möbius estimate and the prolate edge bounds, were taken as granted for this review. I did not reverify the original published source statements. I did not review `trace_transfer.tex`, which the parent assigned to another reviewer, or the separate full principal graph projection theorem.

**Targeted verdict:** I did not find a blocking mathematical gap in the assigned chain. In particular, the actual argument contains quantitative ingredients absent from the bare statement-only derivation. Its fixed Hilbert–Schmidt endpoint decomposition and its all-pole contour construction do exclude the qualitative-density counterexample in the independent record. This is a positive targeted proof check, not a claim that the earlier standalone reproof was complete.

One useful strengthening of exposition is identified in Section 8: state the strict-margin approximation as a raw-to-theta operator-norm estimate before inserting the height-dependent column norm. The proof already yields this stronger estimate, and writing it explicitly removes a possible ambiguity about constants depending on the number of local zeros. No change to the mathematical construction is needed for that clarification.

## 1. Locators and check status

| Component | Exact locator in the reviewed snapshot | Targeted finding |
|---|---|---|
| Raw mass and dilation Sobolev estimates | `cutoff_estimates.tex`, Lemma `lem:raw-estimates`, lines 23–80 | The band extension, the origin mass bound, and the treatment of the time-endpoint jump give the displayed estimates. |
| Arithmetic inverse Gram estimate | `cutoff_estimates.tex`, Proposition `prop:gram-control`, lines 149–209 | The low/high frequency split closes, including its exponents and the absorption step. |
| Finite zero-packet annihilation | `unconditional_lower.tex`, lines 95–209 | The raw lower-tail functional, band annihilation, and inverse-Gram transfer give the required arbitrarily fast logarithmic rates for fixed packets. |
| Abstract endpoint criterion | `local_upper_asymptotic.tex`, Theorem `thm:endpoint-local-criterion`, lines 23–136 | Its stronger compactness and rate hypotheses are sufficient; its proof does not rely on strong convergence alone. |
| Strict-margin graph approximation | `arithmetic_local.tex`, Lemma `lem:local-prolate-interior`, lines 19–71 | The proof gives a stronger operator-norm estimate, made explicit in Section 8 below. |
| Fixed-frequency inverse and its tails | `arithmetic_local.tex`, lines 135–180 | Distributional real-pole prescriptions and the finite jet constraints give the claimed polynomial bulk size and one-sided tail descriptions. |
| Actual endpoint decomposition | `arithmetic_local.tex`, lines 182–245 | The nonprincipal algebra is exact; the cross estimates and the outside-input term are present. |
| Principal corrections | `arithmetic_local.tex`, lines 247–303 | The factors of two, normalized constraint matrix, and polar cancellation check. |
| Zero-cluster-uniform reciprocal and rational remainder | `unconditional_tightness.tex`, Lemma `lem:rectangle-parametrix`, lines 17–150 | The contour bounds avoid root-gap denominators. |
| Uniform all-pole bulk and boundary bounds | `unconditional_tightness.tex`, Lemma `lem:allpole-boundary-bound`, lines 152–265 | Moment cancellation is the key extra estimate; it handles poles on both sides together. |
| Polynomial local mass bound | `unconditional_tightness.tex`, Theorem `thm:unconditional-frequency-tightness`, lines 284–370 | The two cutoff regimes close the argument without a height-uniform Hardy approximation theorem. |

## 2. Inverse-Gram control is genuinely proved

The first independent-record gap was that finite Gram invertibility does not control its smallest eigenvalue. The proposed proof supplies precisely such a bound.

Let \(c=\Lambda R\), \(A=PBP\), and let \(\psi\) belong to the selected raw space. The band extension

\[
w=BA^{-1}\psi
\]

satisfies \(Pw=\psi\) and

\[
\|w\|^2=\langle\psi,A^{-1}\psi\rangle\le4\|\psi\|^2.
\]

The Fourier Cauchy–Schwarz estimate is therefore \(|w(u)|^2\le C R\|\psi\|^2\). Choosing a fixed small \(d>0\) yields

\[
\int_{d/R}^{\Lambda}|\psi(u)|^2du\ge\tfrac12\|\psi\|^2.
\]

This is the required recovery interval for finite Möbius inversion; it prevents the raw norm from hiding arbitrarily close to zero.

For \(f=U\psi\), the interior derivative obeys \(\|f'\|\le C(1+c)\|\psi\|\). The endpoint jump of the zero extension is retained in the Fourier identity. Splitting at frequency \(1+c\), including the term \(|f(L-)|^2\le2\|f\|\|f'\|\), gives

\[
\|f\|_{H^s}\le C_s(1+c)^s\|\psi\|,
\qquad 0<s<\tfrac12.
\]

The threshold \(s<1/2\) is essential and is respected throughout. In particular, no false \(H^1\) regularity of the time-truncated prolate is used.

Now take \(a=d/R\), \(N=\lceil\Lambda/a\rceil\asymp c\), and \(e=E_\chi\psi\). Exact finite Möbius inversion on \(\log a\le t\le L\) gives

\[
f(t)=\mathcal B_Ne(t),
\quad
\mathcal B_Ne(t)=\sum_{n\le N}\frac{\mu(n)\chi(n)}{\sqrt n}e(t+\log n).
\]

The supplied arithmetic estimate applies to its Fourier multiplier for \(|\tau|\le N^{16}\). Above that threshold, use the trivial multiplier bound \(2\sqrt N\) and

\[
\|1_{|\tau|>N^{16}}\widehat e\|_2
\le N^{-1}\|e\|_{H^{1/16}}.
\]

The theta multiplier estimate and the raw bound then give

\[
\|\mathcal B_Ne\|_2
\le C_B\frac{\sqrt c}{(\log c)^B}\|e\|_2
+C c^{-1/8}\|\psi\|_2,
\]

where the exponent is exactly \(1/2-1+3/8=-1/8\). The raw mass estimate bounds the left side below by \(2^{-1/2}\|\psi\|\). Absorbing the last term proves

\[
\|E_\chi\psi\|^2\ge C_B^{-1}c^{-1}(\log c)^{2B}\|\psi\|^2,
\qquad
\|G_\Lambda^{-1}\|\le C_Bc(\log c)^{-2B}.
\]

The constants may depend on the fixed \(B\), which is sufficient for every fixed packet. The proof does not require a uniform estimate as the packet size tends to infinity. The constrained principal case is covered because \(I\psi=0\) supplies the same upper target support used by the finite inverse formula.

## 3. The full lower packet estimates close the one-sided gap

The independent record directly proved only the right-half-plane Cauchy lower bound. In `unconditional_lower.tex`, lines 95–156, the lower theta-tail functional is estimated before image normalization.

For a fixed zero \(s_0=\beta+i\gamma\) and fixed jet order \(j\), the nonprincipal raw kernel is zero on \(u<\Lambda^{-1}\), because the appropriate zero derivatives cancel the full Dirichlet sum. On \(u\ge\Lambda^{-1}\), Abel summation gives

\[
|H_{s_0,j,\Lambda}(u)|\le C_{s_0,j,\chi}\Lambda^{-\beta}u^{-1}.
\]

The principal regularized kernel has the same bound on this region; the explicitly added integral term cancels the leading Euler-summation term. Hence its restriction beyond the raw time cutoff has squared norm \(O(\Lambda^{-2\beta-1})\).

The functional annihilates the appropriate band range. In the principal case, this is the band range with value zero at the origin; the extension \(w=BA^{-1}\psi\) has \(w(0)=\psi(0)=0\). Thus the raw basis sum has the same order. Multiplication by \(G^{-1/2}\), using the preceding bound, yields

\[
\sum_i|\ell_{s_0,j,\Lambda}(z_i)|^2
\ll\Lambda^{-2(\beta-1/2)}L^{-2B}.
\]

The packet normalizations in lines 158–186 correctly cancel the power of \(\Lambda\) for the lower endpoint. The remaining arbitrary logarithmic rate is exactly what the endpoint criterion needs. The critical-line normalization supplies the jet atoms. For the upper endpoint, the estimate is stronger, with exponential decay in \(L\).

Fixed packet Gram matrices may have constants depending on the selected zero configuration. That is harmless here: every packet is fixed first. The height-uniform upper bound later uses an orthogonal packet projection and never inverts its possibly ill-conditioned exponential-jet Gram matrix.

## 4. Why the endpoint criterion excludes the independent counterexample

The abstract criterion assumes more than endpoint strong convergence. Its decisive hypothesis is the decomposition

\[
A_L(1-P_L)=F_L+\tau_LB_+\tau_{-L}
+\tau_{-L}B_-\tau_L+r_L,
\]

where \(B_\pm\) are **fixed Hilbert–Schmidt operators**, \(r_L\to0\) in Hilbert–Schmidt norm, and \(\|(1-Q_L)F_L\|_2\to0\).

Even before identifying the precise endpoint limit, this hypothesis gives

\[
\|(1-Q_L)A_L(1-P_L)\|_2
\le \|B_+\|_2+\|B_-\|_2+o(1).
\]

The finite input term has its stated finite limit. Thus the local defect is already uniformly bounded. The missing \(\sqrt L\) modes in the independent counterexample cannot satisfy this decomposition; their local Hilbert–Schmidt defect diverges.

The criterion then determines the boundary operators rather than merely bounding them. The key estimate at lines 84–94 is

\[
\|P_{K_{+,n}}\tau_{-L}F_L\tau_L\|_2
\le\|Q_L\tau_LP_{K_{+,n}}\|\,\|F_L\|_2
+\|(1-Q_L)F_L\|_2.
\]

Polynomial bulk size and an arbitrarily fast fixed-packet annihilation rate make this tend to zero. This proves \(P_{K_+}B_+=P_{K_+}C_a\), not just a norm inequality. Compactness makes the opposite boundary vanish after a fixed finite output projection, and strong convergence of the translated input projections removes the input packet. The two translated output boundaries become Hilbert–Schmidt orthogonal by truncating their outputs to bounded intervals. These steps justify the exact sum of the two model traces.

There is therefore no use here of the invalid implication “strong convergence implies bounded local defect.” The stronger decomposition is essential, is explicitly assumed, and is subsequently constructed for the arithmetic projections.

## 5. Checking the actual arithmetic decomposition

### 5.1 The inverse column and its tails

For a fixed compact frequency support, the quotient \(a/F_\chi\) has finitely many real poles. The negative-time prescriptions at those poles produce a smooth inverse transform with a finite exponential-polynomial negative tail and a Schwartz positive tail. The input projection removes precisely the polynomial-exponential moments needed to cancel the negative tail.

The middle kernel has polynomial growth in \(L\), and each exterior quadrant has bounded Hilbert–Schmidt norm. This proves the polynomial bulk estimate in `arithmetic_local.tex`, lines 158–169. The distributional identity \(F_\chi(a/F_\chi)=a\) gives the claimed theta identity on the column range.

For the raw Fourier-dual column, reflection reverses real-pole prescriptions. The difference between prescriptions is a finite sum of delta derivatives, which vanishes on the reflected jet constraints. Hence the same one-sided tail description is valid at the other endpoint. No off-line zero is treated as a real pole in this fixed-frequency construction.

### 5.2 Exact nonprincipal algebra

Write \(A=P^p\), \(D=B^p\), \(T=T_L\), \(P_+=1_{t\le L}\), and \(S=S_L\). The proposed right-hand side is

\[
\mathcal R=S E(1-A)T+S E(1-D)AT+P_+E(1-A)DAT.
\]

Expanding it gives

\[
\mathcal R=SET+(P_+-S)EDAT-P_+EADAT.
\]

The band vector \(DAT\) has no theta component below \(-L\), so the middle term is zero. The time-supported vector \(ADAT\) has no component above \(L\). Therefore

\[
SET-EADAT=\mathcal R,
\]

exactly as asserted at lines 213–226. This identity does not require \(A\) or \(D\) to be projections.

The cross errors in lines 201–211 allow replacement by fixed endpoint kernels. Their estimates use ordinary raw derivatives of boundary columns supported away from raw zero, together with fixed logarithmic derivative budgets. The factors introduced by ordinary derivatives are bounded on that support. The same argument works in the dual variables. The theta graph estimate then transfers these Hilbert–Schmidt errors to target space.

The outside-input term \(S_LC_a(1-S_L)\) is explicitly included at lines 235–241. This is necessary to identify \(P_KC_a\), rather than a further compression on the input side. It has not been omitted.

### 5.3 Why no inverse-Gram amplification is hidden in the upper bulk approximation

For a raw bulk column \(A_L\), the approximation is constructed directly as \(E_\chi\Pi_\Lambda A_L\), which belongs to the actual finite image. Orthogonal projection therefore gives

\[
\|(1-Q_\Lambda)E_\chi A_L\|_2
\le\|E_\chi(A_L-\Pi_\Lambda A_L)\|_2.
\]

The right side is controlled in the theta graph norm. There is no conversion of a raw projection gap into an image projection gap by an uncontrolled inverse. The inverse-Gram bound is used in the lower packet argument, where it was proved and where its loss is explicitly tracked.

### 5.4 Principal polar cancellation, with constants checked

Let \(g=ADAT\). Since \(A(0)=1\), one has \(g(0)=(DAT)(0)\). In the principal case the preceding expansion instead gives

\[
SET-Eg=\mathcal R
+Ig\,e^{-t/2}1_{t>L}
+\frac{g(0)}2e^{t/2}1_{t<-L}.
\]

For the profiles in lines 247–259,

\[
Ib_{\Lambda,+}=\sqrt\Lambda,\quad b_{\Lambda,+}(0)=0,
\qquad
Ib_{\Lambda,-}=0,\quad b_{\Lambda,-}(0)=\sqrt\Lambda.
\]

The factor \(1/2\) in the definition of \(b_{\Lambda,-}\) is correct, because \(\widehat\psi(0)=2I\psi\) under the positive-half normalization. Correcting \(g\) by \(b_{\Lambda,+}r_++b_{\Lambda,-}r_-\) cancels the two displayed polar tails and leaves exactly

\[
1_{t\le L}E b_{\Lambda,+}r_+
+1_{t\ge-L}E b_{\Lambda,-}r_-.
\]

These are the two boundary terms in lines 266–268, with the stated signs and coefficients.

The restoration of constraints after prolate projection does not infer point evaluation from a fractional dilation Sobolev norm. It uses an ordinary local derivative estimate and the displayed one-dimensional evaluation inequality, lines 291–299. That distinction is mathematically necessary and is made correctly in the proof. The mean is controlled by Cauchy–Schwarz on the compact raw time interval, with the rapidly decreasing exterior tail of the dual correction profile handled separately.

## 6. The contour construction really handles nearby zeros uniformly

The uniform tightness proof does not try to bound individual residues of \(1/F_\chi\). Such residues can diverge when zeros approach each other or the real axis. Instead it bounds their combined proper rational principal-part function.

### 6.1 Reciprocal bounds on the rectangle

The disk factorization in `unconditional_tightness.tex`, lines 50–95, is valid. A fixed vertical-strip polynomial upper bound and the Euler-product lower bound at \(2+iT\) give \(N_0=O(\log H)\) zeros. Dividing by their disk Blaschke product gives a zero-free factor. The maximum principle gives its upper bound; Harnack's inequality gives its reciprocal bound on the inner disk.

Averaging \(\sum_k\log\min(1,|x-\gamma_k|)\) over each fixed side-selection interval gives vertical lines on which the product of distances is at least \(e^{-CN_0}\). Shrinking to neighborhoods of width at least \(H^{-C}\) preserves a polynomial reciprocal bound. The horizontal sides stay a fixed distance from the nontrivial zero strip. None of these estimates divides by a distance between two zeros.

The larger fixed-strip upper bound needed here follows by the same Euler-product, functional-equation, Stirling, and Phragmén–Lindelöf argument used in `cutoff_estimates.tex`, lines 116–125, with a wider fixed strip. It does not require a new zero-location hypothesis.

### 6.2 Combined principal parts, not separate residues

On the contour, the reciprocal has a polynomial bound. Subtracting the sum of the principal parts leaves a holomorphic function inside the rectangle. Moving the contour across a zero-free transition strip gives fixed-order derivative bounds there. The cutoff is one near every real projection of a packet zero, so real distributional poles cancel exactly.

For the tail, write the combined rational part as \(Q/P\), where \(P(z)=\prod(z-z_k)\) and \(\deg Q<N\). Contour multiplication and polynomial division bound the coefficients of \(Q\) in powers of \(z-T\) by \(H^C C^N\). Since \(N=O(\log H)\), this is polynomial in \(H\). This step uses bounded root locations, not separated roots. The claimed inverse-square-integrable derivative tails of the rational function follow.

### 6.3 Bulk division after all zero moments are imposed

The Newton expansion of the proper rational function has coefficients bounded polynomially in \(H\). For an input with a zero at \(z_k\), the decaying first-order inverse of \(z-z_k\) has a kernel of modulus at most one. Its moment condition makes it vanish beyond the opposite endpoint, so it remains supported in the original interval. Its operator norm and its Hilbert–Schmidt norm on that interval are at most \(2L\).

Successive divisions remove one zero at a time while preserving all remaining zero conditions, including repeated zeros. Hence a term with \(j\) inverse factors costs at most \((2L)^j\). No root-gap denominator occurs. This yields

\[
\|UT_{L,T}\|_{\mathcal S_2(H,H^j)}
\le H^{C_j}(1+L)^{N+C_j}.
\]

### 6.4 The boundary cancellation is the decisive uniform step

Translate the upper endpoint so the input lies in \([-2L,0]\). The entire exponential polynomial \(R_+(t-s)\) annihilates the all-pole moment constraints. After subtracting it, the rational kernel on the boundary quadrant is

\[
1_{t-s<0}\bigl(R_-(t-s)-R_+(t-s)\bigr).
\]

For \(t\ge-A\), \(s\le0\), its support is the bounded triangle \(-A\le t\le s\le0\). The difference of the two residue polynomials is a single contour integral of \(F_\chi(z)^{-1}e^{-iz(t-s)}\). It therefore has a polynomial height bound on this triangle, even when the individual residue coefficients are large.

The remainder is controlled by its fixed-order frequency derivative bounds and Plancherel, which give the required weighted time norms. Repeating the principal-part subtraction for the numerator \(z^j\), as the text does, is what correctly includes any terms at time zero after output differentiation.

The example \(F(z)=z^2+a^2\) in lines 267–281 is an accurate check: after the two zero moments are imposed, the surviving boundary kernel is \(1_{t<s}\sinh(a(t-s))/a\), uniformly bounded on the fixed triangle as \(a\downarrow0\). The argument treats both sides of the line together, rather than estimating two separately divergent residues.

The dual endpoint follows from the exact functional equation. In Mellin coordinates, the raw Fourier gamma multiplier divided by the reflected original \(L\)-factor equals the dual reciprocal times a conductor factor. That factor is analytic and polynomially bounded on the fixed-height rectangle. Reflection sends the original packet moment conditions to the dual ones. Thus no unproved separation estimate is hidden in the dual step.

## 7. The two-regime argument proves the requested local mass bound

The endpoint bounds just checked have the form \(H^C\), uniformly in \(L\), for each of the finitely many derivative and moment budgets used in the construction. The bulk approximation error has the form

\[
H^C(1+L)^{C\log H+C}e^{-c_0L}.
\]

For a fixed sufficiently large \(D\), this is bounded by one whenever \(L\ge H^D\). Above this threshold, contractivity of \(1-Q_\Lambda\) and the explicitly constructed approximation give

\[
\|(1-Q_\Lambda)S_LC_{a_T}(1-P_{L,T})\|_2\le H^C.
\]

The complementary input contributes at most \(\operatorname{rank}P_{L,T}\le C\log H\), because \(\|a_T\|_\infty\le1\). Orthogonality of the input decomposition makes the squared Hilbert–Schmidt norms add exactly. The identity

\[
\|(1-Q_\Lambda)S_LC_{a_T}\|_2^2
=\operatorname{Tr}(D_LC_{a_T}C_{a_T}^*)
=\int|a_T|^2\,d\mu_\Lambda
\]

therefore gives the polynomial mass bound on the interval where \(a_T=1\).

Below the threshold, the elementary bound \(d\mu_\Lambda/d\tau\le L/\pi\) gives \(\mu_\Lambda([T,T+1])\le H^D/\pi\). This is the reason the error need not be small for every simultaneous pair \((L,H)\). Bounded heights are covered by the fixed-frequency local theorem and the bounded-cutoff elementary estimate. Summing over unit intervals then gives the uniform Schwartz tails required to extend local convergence.

No uniform rate of Hardy density in height is invoked. No control of a large finite exponential-jet Gram inverse is invoked. These are both appropriate choices in a theorem that must allow very close off-line zeros.

## 8. Recommended explicit clarification of the graph estimate

This is a repair of exposition, not a newly found obstruction.

`arithmetic_local.tex`, lines 26–30, states the strict-margin estimate for column operators whose Hilbert–Schmidt norms grow as a fixed power of \(L\). In the tightness proof, the power is \(N+O(1)=O(\log H)\), so it is useful to state the underlying operator estimate explicitly:

\[
\boxed{
\forall M>0,\qquad
\|E_\chi(1-\Pi_\Lambda)P^pB^pP^p\|_{
\mathcal B(L^2_{\rm raw},L^2(dt))}
\le C_{\chi,p,M}c^{-M}.
}
\]

Its proof is already contained in lines 37–66. Schur's test gives raw operator error \(O(c^{-K})\) for arbitrary fixed \(K\). The selected-space and smooth-cutoff bounds give a coarse \(H_D^{3/8}\) error \(O(c^{3/8})\). Interpolation to \(H_D^{5/16}\) uses parameter \(5/6\), giving

\[
O\bigl(c^{-K/6+5/16}\bigr).
\]

Choose \(K\ge6M+15/8\), then apply the theta graph estimate. The resulting constant is independent of the column operator and of the packet size. Multiplication by the actual Hilbert–Schmidt bulk norm gives the height-dependent bound without absorbing \(L^N\) into a constant.

The same explicit bookkeeping applies to the constrained principal restoration: the mean and evaluation errors are linear row estimates with fixed derivative budgets; their constants depend on the fixed profiles and cutoffs, while all height and packet-size growth stays in the displayed column norm. The text's proof supplies these estimates, but stating the operator form would make the uniformity easier to audit.

## 9. Residual limitations of this review

The following distinctions should remain in the final audit record:

1. The statement-only independent derivation was incomplete and remains recorded that way.
2. This targeted review found the missing estimates in the supplied proof and checked the assigned quantitative chain without finding a blocking gap.
3. The external arithmetic and concentration inputs were assumed in the forms authorized by the assignment; this review is not a fresh primary-source verification of their published formulations.
4. The transfer from the positive compressed defect to the uncompressed trace was not reviewed here. It is a separate analytic obligation assigned to another reviewer.
5. The separate full principal graph projection convergence to the vertical two-dimensional projection was not reviewed here. The principal constrained local upper and tightness corrections were reviewed.

No source proof files were edited by this reviewer. The only new file written in this stage is this review record.

## Reviewed snapshot hashes

| File | SHA-256 |
|---|---|
| `paper/arithmetic_local.tex` | `21066ac5b9e8819cd6450fc1bcb5fd71da36412f1728442d73dcf55633c5469c` |
| `paper/local_upper_asymptotic.tex` | `7e9a1c4b9a2655336ee7d942fdd32cc22292285bbe12605ea1848d482e866cbb` |
| `paper/unconditional_tightness.tex` | `c6f64ff900d747e111e48855dc4325db359100459ef641833257a5ed90de6ca9` |
| `paper/cutoff_estimates.tex` | `893cb93da3b79776f857d81d046e3264da0cd80461ea0282e484d6fd141bfef6` |
| `paper/unconditional_lower.tex` | `8ff7219c399d2af616ee1e90b9d11f260a701da362def797c2da0579014c5dd7` |
