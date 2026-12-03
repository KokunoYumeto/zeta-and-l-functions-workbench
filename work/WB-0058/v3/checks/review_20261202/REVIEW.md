# Review of hexagon:2612.00031v2

**Reviewer and reviser:** GPT-6 Astra (OpenAI), ChatGPT Pro mode. **Date:** 2 December 2026. **Scope:** the complete Claude rewrite, all 35 hunks of the supplied diff, the two CHANGES.tsv pointers, and the three edits in the supplied self-correction diff. This is a proof-aware review. Separate targeted checks of the inserted mathematical corrections were performed by another instance of the same model. Historical checks recorded in the posted paper are preserved as historical records; they are not counted as new checks.

## 1. Decision and exact comparison of the supplied texts

The general admissible-test theorem is supported by its proof, with the clarifications below. Its specialized exponent 1.1910181727… was already implicit in the displayed argument of Wiktorowicz, including the endpoint with Mori's logarithmic factors. Version 2's statement that Wiktorowicz has an O(ℓ√κ) error is contradicted by the primary text. This is the most substantial correction to the paper's credit and novelty account.

The supplement describes three missing greedy edits. The actual self-correction diff contains three changes: the date, one sentence changing point-set agreement to a cardinality inequality, and the closing method sentence. The supplied posted version 2 already dates 1 December, already states the cardinality inequality and gives an induction, and already acknowledges the 1 December correction. Its precise content therefore takes precedence over that description. Version 3 keeps these corrections, expands the existence and limiting steps, and dates the new revision 2 December. No mathematical statement is restored by silently replacing a supplied version with another source.

The title footnote, blank author line, CC0 dedication, series identification and both records URLs are preserved. The abstract states the general theorem first and has ordinary article length. The model name uses the exact requested form. The paper invokes Alpöge's announced zero-location theorem on p. 1 of the primary note; only its zeta specialization enters. It makes no claim to have rerun that Lean proof.

## 2. Endpoint credit: the primary statement and the full substitution

Primary sources were opened again as actual PDFs downloaded from their Zenodo record APIs. Their hashes and precise locators appear in SOURCES.tsv. Wiktorowicz, §4 Step 1, p. 2, displays, uniformly for 1 ≤ V/K ≤ 11/10,

\[
N_J+2P_h(J)\le\frac{\ell}{2\pi}\left(aV^2/K+bK\right)+O(\ell).
\]

Step 2 displays

\[
\frac{2\pi p_h(J)}{\ell K}\ge H_1(V/K)-O(1/K),\qquad
H_1(r)=\frac{3r-ar^2-b}{2}.
\]

It verifies that the minimum near r = 1 is d = (3−a−b)/2, and compares with the two triangular-test branches farther out. Thus the relevant all-interval packing density is dK/(2π)−O(1). The Fourier loss is O(η²); choosing η=K^(−1/2), h=η/K=K^(−3/2), converts its contribution to O(ℓ), because the main term in this range is O(ℓK).

Step 3 itself makes this choice, states K=(s+1+2π)/d+O(1), and invokes Mori's Proposition 4.4. It does not have an O(ℓ√K) error. An intermediate draft of this review described Step 3 as weakening the error; rereading the actual PDF showed that description was also inaccurate, and it has been removed. The weakening occurs only in the final statement, which absorbs the logarithmic factors into an arbitrary larger exponent.

Here is the complete substitution into Mori's notation, without identifying his density letter d with the test constant. In Mori, *Windowed Weil forms under RH alone*, v3, §2.1, p. 6,

\[
s=\log\mu,\qquad a=s/2.
\]

Write r_s=(s+1)/(2π) for the density in Proposition 4.4, pp. 14–15. Its hypothesis (12) is p_h(J)≥(r_s+1)|J| on V≥K, |J|≥ℓ_* with 1≤ℓ_*≤2e^K. The verified estimate supplies it with ℓ_*=e^K and K=(s+1+2π)/d+C, for a sufficiently large fixed C. Greedy selection loses at most one point. The surplus one pays that loss on long intervals, and the two remaining interval cases have deficit at most

\[
D=2r_se^K=\frac{s+1}{\pi}e^K.
\]

Rescaling ordinates by s/(2π) gives density 1+1/s and separation

\[
q=\frac{s}{2\pi}K^{-3/2}.
\]

Mori (13) therefore gives

\[
-\log\lambda_{\min}(\sqrt\mu)
\le (D+3)\left(2\log(1/q)+4\log s+v_{VH}\right)+c_{VH}-\log s.
\]

Exactly,

\[
2\log(1/q)+4\log s
=2\log(2\pi)+3\log K+2\log s.
\]

Since K=s/d+O(1), one has e^K=O(e^(s/d))=O(μ^(1/d)), D=O(s e^(s/d)), and log K=O(1+log s). The displayed bound becomes

\[
-\log\lambda_{\min}(\sqrt\mu)
\le C\mu^{1/d}\log\mu(1+\log\log\mu).
\]

For the present paper, L=s/2 and μ=e^(2L). With its Fourier convention, F(x)=f̂(πx/L) belongs to PW_π, satisfies F(sγ/(2π))=f̂(γ), and has squared norm (L/π)‖f̂‖₂²=2L‖f‖₂²=s‖f‖₂². This verifies every factor 2π in the transfer. Hence the endpoint credit belongs to the displayed predecessor argument; the present paper provides the argument for the whole stated admissible class. The same calculation establishes why the older open-range claim in version 1 must be removed.

## 3. Complete statement and proof audit

Every numbered statement and its proof was read step by step, with the external interfaces opened at the locators in SOURCES.tsv. PROOF_AUDIT.tsv and CHECK_EVENTS_weil.tsv identify the individual events.

**Definition 1.1 and the elementary bounds.** For continuous integrable W with nonnegative transform, Gaussian regularization and monotone convergence give integrability of the transform with integral 2πW(0); inversion then gives |W(v)|≤A. The sign of W outside [−1,1] gives 1=∫W≤∫[−1,1]W≤2A. Thus A≥1/2. Also B≥0 and B≤A. These statements justify all later coercivity bounds. Positivity is preserved under the Gaussian averaging used to obtain inversion; no smoothness beyond the stated continuity is being assumed.

**Lemma 3.1, three tests.** The triangular transform is the squared sinc and its constants are A=1, B=1/3, d=5/6. The cosine density has integral one and is nonnegative; its autocorrelation has positive Fourier transform and compact support. Direct integration yields A=csc²(c)/4+c cot(c)/2 and B=1/2+c cot(c)/2−csc²(c)/4. The CDF identity for the absolute difference gives the stated B independently of expanding the convolution. The variance estimate bounds A−1 by4/225. The printed Taylor bounds give d>5/6 and d<.84. The CGL correction has exact p(R²)=0; the rational certificates establish q>0 for p(y)=(R²−y)q(y), and positivity of the transformed polynomial. The normalization mass is positive. Polynomial times Gaussian gives all absolute moments. Exact arithmetic and interval calculations were remade here, and a separate direct quadrature agrees to48 decimal places. Details are in checks/README.md.

**Lemma 3.2, arithmetic interface.** Mori's Lemma3.3 gives the exact decomposition and global energy term; Lemma3.5 gives both prime sums. Montgomery–Vaughan Theorem2(1.7), p.74, bounds each endpoint Hilbert form by(3π/2)Σ|a_n|²/δ_n. For logarithmic frequencies, δ_n≥log(1+1/n)≥1/(2n). The two endpoints therefore contribute6πΣn|a_n|². Translating an interval changes phases only, so constants are uniform in position. The weighted sum is finite for the coefficients used, and finite truncations converge in L². No dependence on the midpoint is introduced.

**Proposition 4.1, uniform pairs.** The exact signed average is absolutely convergent: the Poisson-type zero sum is locally uniformly bounded by the Riemann–von Mangoldt estimate, uniformly in frequency, and W is integrable. The negative tail u≥κ can be discarded in an upper bound. On0≤u≤κ the nonnegative weight defines a quotient Hilbert space, as now explicitly stated. Its three squares satisfy the displayed bounds; ∫₀^κe^u(u+1)du=κe^κ, so the first error is O(e^κ). The A–B cross term is integrated in u after Cauchy in t, using convergence of ∫e^(−u)√(u+C)du and ∫e^(−u/2)√(u+1)du; it is O(ℓV/κ), not the loss obtained by Cauchy on the whole product space. H≥ℓ/2 controls enlargement, and Q≥ℓV²/(2κ), V≥κ, ℓ≥e^κ convert every error to O(Q/κ); the E term has square O(Q/κ²). The triangle inequality therefore preserves the relative error.

The transformed double sum is absolutely summable and nonnegative. At distances<h, κh=κ^(−1/2), so Ŵ≥1−M₂/(2κ). The convolution integral is2π/(4+Δ²); deleting the two tails costs at most2/(3Y³). Multiplication by4 gives2π(1−O(1/κ)) per ordered close label pair. There are exactlyN+2P such pairs, including diagonal labels and coincident distinct labels. This proves the claimed coefficient and uniformity. No compact support of W was inserted.

**Lemma 5.1 and Proposition 5.2.** The scalar proof and the lower bound on d needed to make its errors relative are written out in §4 below. The source interval count includes both signs and intervals crossing zero. Set N₀=ℓV/(2π), β=κ/V. The pair upper bounds are N₀ min(ρ_W,ρ_F)(1+O(1/κ)); the count isN₀(1−O(1/κ)). The deletion estimate supplies the two ranges β≥3/5; the reciprocal graph bound supplies β≤3/5. In that last range, the relative count errors are uniform even as β→0. This verifies the absence of a hidden upper-height restriction.

**Lemma 6.1, Voss–Hall.** The all-interval density assumption establishes Hall's condition separately on each connected union of matching intervals. In a component containingm centers its length is at least(m−1)/ρ₀+2r, so the required count is at leastm. Crossing assignments can be swapped without enlarging either displacement; local finiteness gives the diagonal increasing matching. The choices M=floor(ρ₀r)+1 and δ₀=min(1,ρ₀q)/2 satisfy the strict inequalities in Voss. Its exponential type isτ=π/ρ₀<π. Sample summability follows from the displayed local fundamental-theorem/Cauchy estimate and Bernstein's inequality. Opening Theorem2 and Corollary1, pp.195–196, confirms the explicit H_V factors. With M≤D+2, δ₀≥q/2, π−τ≥πε/3, their logarithms give the claimed bound. Both rescaling identities were checked directly.

**Lemma 6.2, one global set.** The complete finite cardinality and diagonal arguments are in §4 below. The three interval cases yield D_s=2r_se^κ with no need to split an interval at0. Scaling s/(2π) produces1+1/s exactly. q_s=sκ^(−3/2)/(2π) is comparable to s^(−1/2), andD_s=O(s e^(s/d)).

**Theorem A and Corollary B.** The analytic, packing and sampling inputs just audited compose directly; §2 above checks the precise normalization. The argument allows an infinite form value, so it covers the full stated L² space. Taking the required infima is valid. Corollary B uses only the independently checked test constants. The endpoint numbers are correct; the revision changes their attribution.

**Corollary 7.1, closed sampled form.** Each sampling coordinate is a continuous linear functional onL²([−L,L]), bounded by√(2L). A graph-norm Cauchy sequence converges inL² and in weightedℓ²; coordinate continuity identifies the limits. This proves completeness. Smooth compact support gives rapid Fourier decay and the zero-count growth gives convergence of its sample sum. Reflection preserves the form by symmetry of ordinates and multiplicities. The lower estimate holds on every stated subdomain. No spectral compactness or unattained infimum is used.

## 4. Complete proofs of the smaller corrections

### Greedy cardinality, duplicates and diagonal passage

On a finite multiset, choose the first coordinate, then successively the first available coordinate at distance at least h from the last chosen coordinate. If g_i is the i-th greedy coordinate and q_i the i-th coordinate of any h-separated selection, induction gives g_i≤q_i: g_1 is minimal, and q_(i+1)≥q_i+h≥g_i+h is available by the time the next greedy coordinate is chosen. Thus greedy has maximum cardinality.

Let q_1<…<q_m be the greedy selection within a subinterval J. For m≤1 the claimed lower bound m−1 follows from nonnegativity. For m≥2, consider the larger greedy selection. If the coordinate q_1 occurs in that selection, its first point inJ is at mostq_1≤q_2. This phrasing handles repeated labels. If that coordinate does not occur, the last selected predecessor b satisfiesq_1−h<b<q_1; sinceq_1 is the smallest available coordinate inJ, b precedesJ. The coordinateq_2 is eligible afterb becauseq_2≥q_1+h>b+h. Hence a selected pointg_1 inJ exists byq_2. Ifg_i≤q_(i+1), thenq_(i+2)≥q_(i+1)+h≥g_i+h ensures thatg_(i+1) exists byq_(i+2). Induction supplies at leastm−1 selected coordinates inJ.

The loss one is attained: withh=1 andX={0,1/2,1,3/2,2,5/2}, the global greedy set is{0,1,2}, while the local greedy set inJ=[1/2,5/2] is{1/2,3/2,5/2}. The global restriction is{1,2}. Their cardinalities differ byone, while their point sets are disjoint. This disproves the old point-set formulation and supports exactly the retained cardinality statement.

For the zero multiset, perform the finite construction on[−n,n]. Local finiteness gives finitely many coordinate indicators on every[−j,j]. Choose successive subsequences on which those indicators stabilize, then a diagonal subsequence. Its selected coordinates remain h-separated, and for each boundedJ all finitely many relevant indicators eventually stabilize. The finite cardinality inequality passes to that limit. The resulting single set therefore satisfies every bounded-interval inequality simultaneously, including open and half-open intervals. It is not necessary to choose countably many interval endpoints.

### Scalar concavity and positive density

The first scalar difference is

\[
\frac{(1-\beta)((3-A)\beta-A)}{2\beta}.
\]

ForA≤11/10 andβ≥9/10, its second numerator factor is at least27/10−(19/10)A≥61/100>0. The second difference has numeratorP_d(β)=3β−1−(1/3+2d)β². AlthoughP_d need not itself be concave for all d permitted by the lemma, for d≤43/50,

\[
P_d(\beta)=P_{43/50}(\beta)+2(43/50-d)\beta^2\ge P_{43/50}(\beta).
\]

The quadratic on the right is concave, with coefficient154/75>0 in front of−β². On[3/5,9/10], its minimum is at an endpoint, with respective values38/625 and23/625. This proves the second branch under the exact stated hypotheses. Finally1+β²/3≤28/25 forβ≤3/5, soρ_F^−1≥25β/28>(43/50)β≥dβ.

Admissibility supplies0≤W(v)≤A on[−1,1], hence0≤B≤A∫[−1,1]|v|dv=A. ThereforeA≤11/10 impliesd=(3−A−B)/2≥(3−22/10)/2=2/5. Onβ≥3/5 this givesdβ≥6/25, justifying conversion of additiveO(1/κ) errors into relative ones in the packing proposition. The new source includes this derivation.

### Removal of the unused lower hypothesis on d

Theorem A no longer assumes d≥5/6. The derivation just given supplies d≥2/5. For β≥3/5 this gives dβ≥6/25, so the scalar error absorption remains uniform; for β≤3/5 the bound25/28>d supplies the reciprocal branch. The choice κ=(s+1+2π)/d+C₁+1 is positive for large s and satisfies κ=s/d+O_W(1); q_s is asymptotic to d^(3/2)/(2π√s), and D_s=O_W(s exp(s/d)). Every subsequent step uses only these facts and d>0. This deletion therefore enlarges the admissible class with no change to the proof or three-test corollary. A separate instance independently checked this argument before insertion. The three-test lemma retains its true narrower numerical range.

### Weighted norm

The measure(2/κ)W(u/κ)du dt is nonnegative on the product domain. Its quadratic expression vanishes precisely on functions zero almost everywhere for that measure. Factoring by that null subspace gives the ordinaryL² norm; Cauchy and the triangle inequality used in the proof descend to the quotient. The correction only makes the domain of the already valid inequalities explicit.

## 5. Literature, computation and remaining review scope

The primary Xu source gives TheoremB's0.8536823046. The later Knausgård PDF, Theorem1.3, p.2, and§9, pp.34–35, gives the conservative rational bounds8573/10000 distinct and3573/5000 simple. The reciprocal is10000/8573=1.16645281698…, below each of the three Weil exponents. The revised paper states these identifiable results and avoids an exhaustive “best-known” assertion. This change does not alter any proof of the Weil estimate.

The own check program verifies92,160 finite greedy interval cases and2,373 multiset graph cases. It includes a false point-set agreement control and a deliberately negative Fourier-polynomial control. The numerical input is an exact rational transformation of the published row, identified by SHA-256; it is not an unchanged source copy. Both real-space and Fourier positivity are certified by rational lower polynomials, exact Bernstein subdivision on[0,64], and positive Taylor coefficients after64.1024-bit Arb enclosures reproduce A,B,d and1/d, and an independent100-digit direct quadrature agrees to48 digits. Every delivered program was rerun from an initially empty directory containing only the two scripts and their delivered input. JSON outputs agree with the first runs apart from elapsed time. The replay receipt records commands and hashes.

This worker's whole-paper check is proof-aware. The root instance's targeted correction checks are separate same-model checks. A fresh statement-only reproduction of the generalized main theorem and a final separate full referee review are distinct whole-project gates; they are not asserted by this dossier. Their status belongs to the root CHECK_EVENTS ledger. No external publication was attempted. The PDF was built three times, has14 pages, no undefined citations/references and no overfull boxes; all 14 rendered pages were inspected.

a next version in `next_version/`: complete version 3 corrects endpoint credit, expands and checks greedy cardinality, removes an unused lower hypothesis on d, clarifies scalar and packing arguments, updates the distinct-zero comparison and method record, and preserves the main lower bound with verified numerical certificates.
