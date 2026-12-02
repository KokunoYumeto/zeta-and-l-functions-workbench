# Independent review of the rational compact-frequency assembly

Reviewer: GPT-6 Astra, `literature_gate`, 24 November 2026. This is a targeted full-proof check, not an independent reconstruction of the arithmetic theorem. The abstract endpoint theorem and the band estimate were independently derived before reading their proofs. The reviewed snapshots were:

| File | SHA-256 |
|---|---|
| `workbench/research/arithmetic_local.tex`, 325 lines | `7f54a59dea44bee7dd494d9e6b1df188ba5b8b5a178fd415611f160c049889eb` |
| `workbench/paper/harmonic.tex`, 241 lines | `947b035c5014a2f0d9b38fbcda109d9986bdeadceee70c283b7410e2dee42455` |

## 1. Verdict

The compact-frequency assembly is valid **conditional on its listed analytic cutoff inputs**, with the clarifications and local evaluation estimate below. I found no contradiction in its finite-pole inverse, one-sided kernel tails, dual pole-prescription change, endpoint support decomposition, or principal two-profile polar correction. The argument uses fixed frequency support; it supplies no uniform control of reciprocal (L\)-values when that support moves, and no tightness estimate for all Schwartz tests.

The notation must explicitly distinguish the full parity prolate projection \(\Pi_\Lambda\) from the principal constrained projection \(\Pi^0_\Lambda\) onto
\[
 \operatorname{Ran}\Pi_\Lambda\cap\ker I\cap\ker\operatorname{ev}_0.
\]
The interior approximation lemma is a statement for the **unconstrained** \(\Pi_\Lambda\). It would be false for the constrained projection on arbitrary smooth interior profiles: removing the polar directions can remove vectors that are well concentrated in both variables. The principal correction is applied after the full projection. The parent independently identified this ambiguity and is correcting it.

The statement that graph approximation controls the normalized constraint matrix also needs an ordinary local Sobolev estimate at the raw origin. Dilation Sobolev regularity (H_D^{5/16}\) by itself does not control evaluation at (u=0\). Section 5 supplies the missing estimate from the same raw superpolynomial approximation and band-extension bounds. With it, the principal matrix correction is justified.

## 2. Inputs that this file does not itself prove

| Input | Use | Review status here |
|---|---|---|
| Uniform selected eigenvalue lower bound \(\nu>0\) | Band extension and graph bounds | Published Landau transition opened in the literature audit; normalization and bounded index rounding checked |
| Uniform upper bound (<1\) for the first omitted parity eigenvalue | Raw interior approximation from small time/band tails | Additional side of the same Landau transition; must be explicit, because a selected lower bound alone is insufficient |
| Unconditional inverse theta Gram bound | Projection annihilation of finite zero packets | Imported from the lower theorem; not independently reproved in this arithmetic review |
| Exact Mellin identity and theta–Poisson identities on the stated domains | Zero constraints, support gaps, dual endpoint | Treated as separately stated analytic inputs; no zero-location assumption is used |
| Closed theta realization as multiplier \(L(1/2+i\tau,\chi)\), bounded (H_D^{5/16}\to L^2\) | Applying theta to kernel limits and projection errors | Follows from the critical-line polynomial bound with exponent below (5/16\); the global domain/core argument must be supplied or cited separately |
| Finite zero-packet projection estimate | Endpoint annihilation on model spaces | Supplied by `unconditional_lower.tex`; the extensions auditor owns its independent proof |
| Burnol/Beurling–Lax closure identification | Approximation of the endpoint ranges | Burnol's theorem opened; the principal moment-constrained variant in the present file is checked in §4 below |
| Trace compression estimate for compact logarithmic tests | Returning from the positive contraction to the original uncompressed trace | Not needed for the local positive-defect theorem; remains an additional input for that return |

The parent is writing a separate appendix to discharge the raw/Gram inputs. This note does not certify an appendix not yet read. Conditional theorem status should remain until that proof has its own review.

## 3. Finite-pole inverse and kernel estimates

Fix a compact frequency interval containing \(\operatorname{supp}a\) in its interior, and remove all critical zero jets there by (W_L=S_L-P_{0,L}\). The compactly supported distribution
\[
 b(\tau)=a(\tau)/L(1/2+i\tau,\chi)
\]
is defined by a consistent boundary-value prescription at each real pole. With the transform convention of the paper, ((\tau-\gamma-i0)^{-j}\) has inverse transform proportional to (1_{t<0}t^{j-1}e^{-i\gamma t}\). After multiplying by a compact smooth cutoff, it is an exponential polynomial at the negative end, modulo a Schwartz remainder, and Schwartz at the positive end. The inverse transform is smooth since the distribution has compact support.

Every exponential-polynomial term in the convolution tail below (-L\) vanishes against (W_L\), because the latter imposes precisely the necessary Fourier derivative conditions at each pole. At the other end the kernel is already Schwartz. On the middle square the polynomial degree is fixed. These observations give the asserted polynomial Hilbert–Schmidt bounds into every fixed logarithmic (H^j\). Equivalently, multiplication of the Fourier transform of (W_Lf\) by (b\) removes its real poles, giving a compactly supported smooth function for every fixed input vector; the kernel estimate supplies the needed operator norm control.

Raw Fourier transformation is reflection in the logarithmic Mellin variable followed by a smooth unimodular gamma multiplier. Reflection changes the pole prescription. Switching it back changes only a finite sum of delta derivatives at the reflected critical ordinates, and these vanish on the reflected jet-constrained input. The compact frequency support keeps all gamma-multiplier derivatives bounded. Therefore the same one-sided kernel bounds are available for the raw Fourier transform, with the conductor producing only a fixed logarithmic translation. Off-line zeros introduce no real-axis distributional pole.

**Regularity caveat.** These statements imply logarithmic Sobolev regularity, not global ordinary raw (H^1\), raw Schwartz decay, or a globally integrable raw mean. A logarithmic Schwartz tail may correspond to (u^{-1/2}\) times a function decreasing only in \(\log u\). Consequently one must not write (I(T_L)\) or apply the pointwise polar-subtraction series to (T_L\) without justification. The argument is valid with the closed multiplier theta map on (T_L\), and uses the ordinary mean only after a raw time cutoff. Ordinary raw derivatives are used only for the upper raw boundary, which is bounded away from (u=0\), and for smoothed band vectors. On those pieces the required estimates hold.

For example the translated upper boundary kernel is
\[
 (1-p(e^t))\kappa(t-s)1_{s\le0},
\]
with (t\) bounded below. The positive Schwartz tail of \(\kappa\) gives all squared kernel moments in (s\) and all output logarithmic derivatives. An ordinary raw derivative inserts (e^{-t}\), bounded on this output support. This is sufficient for arbitrary polynomial Fourier-tail decay at the scale (c\). The reflected argument handles the dual boundary. There is no need to claim ordinary raw differentiability of (T_L\) at the origin.

## 4. Support algebra and principal polar terms

For the soft raw cutoffs abbreviate (P=P^p\), (B=B^p\), set (U=BP T_L\), (A=PU\), and let (J_+=1_{t\le L}\), (J_-=1_{t\ge-L}\). The raw algebra
\[
 T_L-A=(1-P)T_L+(1-B)P T_L+(1-P)BP T_L
\]
is exact even though (P\) and (B\) are soft multipliers rather than projections. In a nonprincipal sector, (E U\) has no lower tail below (-L\), and (EA\) has no upper tail above (L\). It follows directly that
\[
 S_LE T_L-EA
 =S_LE(1-P)T_L+S_LE(1-B)P T_L+J_+E(1-P)BP T_L.
\]
The two cross estimates in the manuscript justify its subsequent replacements, in theta graph Hilbert–Schmidt norm. Adding (S_LC_a(1-S_L)\) is essential: it supplies the outside-input boundary required by the abstract theorem.

For the principal sector the exact polar tails are
\[
 EA(t)=-I(A)e^{-t/2}\quad(t>L),\qquad
 EU(t)=-\tfrac12U(0)e^{t/2}\quad(t<-L).
\]
Thus the same residual formula has the additional terms
\[
 I(A)1_{t>L}e^{-t/2}
 +\tfrac12U(0)1_{t<-L}e^{t/2}.
\]
Because (p=1\) near zero, (A(0)=U(0)\). For even \(\beta\), supported away from zero and with positive-half-line integral (I\beta=1\), the chosen profiles
\[
 b_{\Lambda,+}=D_\Lambda\beta,
 \qquad b_{\Lambda,-}=\tfrac12\mathcal F D_\Lambda\beta
\]
have exactly the identity matrix for the normalized constraints (I/\sqrt\Lambda\), \(\operatorname{ev}_0/\sqrt\Lambda\). In particular \(\mathcal F D_\Lambda\beta(0)=2\sqrt\Lambda\) in the even positive-half-line normalization. This verifies the factor (1/2\), rather than treating it as arbitrary.

After setting (r_+=I(A)/\sqrt\Lambda\), (r_-=A(0)/\sqrt\Lambda\), replacing (A\) by (A-b_+r_+-b_-r_-\) adds the full theta images of the correction profiles. Their exterior tails cancel precisely the two preceding polar terms. What remains is
\[
 J_+E b_+r_+ +J_-E b_-r_-.
\]
This confirms the manuscript's principal residual, including its signs and factors. The row (r_+\), after translation, is obtained from the fixed kernel by integration against (e^{t/2}p(e^t)^2\); its negative exponential tail and bounded upper support give a fixed (L^2\) row limit. Moving (B-1\) onto that smooth normalized test produces a superpolynomial error. The row (r_-\) is the reflected band-evaluation version. Both output profiles are fixed (L^2\) functions after their respective endpoint translations. These are therefore genuine fixed Hilbert–Schmidt boundary terms.

The closure argument also checks in the principal sector. For \(\psi=(u\partial_u+1)\phi\), with \(\phi\in C_c^\infty(0,1)\), both raw constraints vanish and the transform is ((1-s)\zeta(s)\mathcal M\phi(s)\). The apparent factor at (s=1\) cancels the simple zeta pole, so it adds no zero in the right Hardy half-plane. Varying the bump removes any other common zero beyond the nontrivial zeta zeros. Analytic continuation rules out a common singular boundary factor; raw bumps arbitrarily close to (u=1\) rule out a common exponential delay because the theta sum there has only the (n=1\) term. This identifies the same pure Blaschke inner factor. It should be described as an adaptation of Burnol's argument, not as the literal wording of his unconstrained principal theorem.

## 5. Ordinary local estimate that repairs evaluation at zero

Let \(\Pi_\Lambda\) be the full parity prolate projection, with selected concentration eigenvalues at least \(\nu>0\). For any selected raw (f\), the band extension
\[
 g=B(PBP)^{-1}f
\]
satisfies (Pg=f\), \(\|g\|\le\nu^{-1/2}\|f\|\), and
\[
 \|g'\|_2\le2\pi R\nu^{-1/2}\|f\|_2.
 \tag{E1}
\]
In particular this gives the same derivative bound for (f\) on a fixed neighborhood ((-1,1)\) of the origin once \(\Lambda>2\).

For a Hilbert–Schmidt column operator (A=P^pB^pP^pT_L\), differentiation of the smooth cutoff and the band restriction gives
\[
 \|\partial_u A\|_{\mathrm{HS}}
 \le C(R+\Lambda^{-1})\|T_L\|_{\mathrm{HS}}.
 \tag{E2}
\]
The same type of polynomial bound holds for the selected projection by (E1). If (F=(\Pi_\Lambda-1)A\), the interior lemma gives a raw Hilbert–Schmidt error \(\varepsilon_L\) decreasing faster than every power of (c\), whereas its local derivative norm (M_L\) has at most polynomial growth. The elementary one-dimensional estimate
\[
 |f(0)|^2\le C\|f\|_{L^2(-1,1)}
       \bigl(\|f'\|_{L^2(-1,1)}+\|f\|_{L^2(-1,1)}\bigr)
\]
and Cauchy–Schwarz over columns imply
\[
 \sum_i|F_i(0)|^2\le C\varepsilon_L(M_L+\varepsilon_L).
 \tag{E3}
\]
This is superpolynomially small. It proves the required normalized evaluation-row estimate. It is an ordinary local raw Sobolev argument, independent of the weaker dilation graph topology.

The normalized mean error is bounded by the raw (L^2\) error on ((0,\Lambda)\). For the dual correction profile, its remaining raw tail beyond \(\Lambda\) is superpolynomially small because it is the Fourier transform of a fixed smooth compact bump at the scale \(\Lambda^2\). Equations (E1)–(E3) likewise apply to the two fixed correction profiles. Their projected normalized constraint matrix is consequently (I+O_A(c^{-A})\) for every fixed (A\), hence invertible for large \(\Lambda\).

Project the already corrected bulk with the full \(\Pi_\Lambda\), and subtract its residual two constraint rows using those two projected profiles and the inverse (2\times2\) matrix. The resulting columns lie in the constrained selected space. The theta graph error tends to zero: the residual rows are superpolynomially small, while the theta norms of the projected fixed profiles stay bounded by their fixed-profile graph approximation. This completes the principal projection argument without assuming continuity of \(\operatorname{ev}_0\) on (H_D^{5/16}\).

## 6. Check of `harmonic.tex`

The weighted-zero summability proof is correct, including its estimate uniform as the real part approaches the critical line. The finite-packet proof correctly retains the full endpoint Gram matrix and uses the finite Blaschke model-space diagonal; no false individual asymptotic orthogonality is used within a same-side packet. The sign counterexamples are valid convolution squares. The Fourier convention, denominator (a+i(\tau-\gamma)\), and half-plane Blaschke factor in the proof are consistent.

Before reading that file, I independently derived its exact band constant. For one centered zero set (b=|a|\) and
\[
 k_a(t)=h(t)(e^{-b|t|}-e^{at}).
\]
The distributional second derivative has atom (-2b h(0)\delta_0\). The regular terms are (h''\) times the exponential difference, (2h'\) times its first derivative, and (b^2h\) times the exponential difference. Their pointwise bounds give
\[
 \|k_a-k_a''\|_{\mathrm{TV}}
 \le2b\left[|h(0)|+\int e^{\delta|t|}
 (|t||h''|+2|h'|+(1+\delta^2)|t||h|)\,dt\right].
\]
Fourier transformation and division by (1+\gamma^2\) give the manuscript's bound; absolute summation over the zero divisor is justified by its weighted count. No pairing of zeros is required for this estimate. The constant still contains the weighted zero count (Z_2\); uniformity across varying conductors or fields requires a corresponding uniform zero-count bound, not merely the common half-plane width.
