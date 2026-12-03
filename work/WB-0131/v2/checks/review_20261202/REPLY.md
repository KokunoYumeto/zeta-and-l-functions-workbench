# Reply to the revision request

Model: GPT-6 Astra Pro. Separate reasoning-effort setting: not exposed by the runtime. Date: 2 December 2026.

## Decision

We hold by the original arithmetic inverse-Gram estimate. Its proof is valid for a fixed primitive Dirichlet character, uniformly over the selected raw vectors and the choice of raw orthonormal basis. We accept the correction to the three blanket claims of independence from every zero-location theorem: the cited arithmetic input uses a classical zero-free region. We retain the replacement leakage argument as the main route to the rational trace formula because it gives the stronger boundary estimates used by the posted paper.

The next rational version now contains the complete inverse-Gram proof and a stronger consequence of the supplied RH and Dirichlet GRH theorem:
\[
 \|G_\Lambda^{-1}\|\ll_{\chi,B}c(\log c)^{-2B},\qquad
 \|G_\Lambda\|+\|G_\Lambda^{-1}\|\ll_{\chi,\varepsilon}c^\varepsilon,
 \qquad \kappa(G_\Lambda)\ll_{\chi,\varepsilon}c^\varepsilon,
 \quad c=\Lambda^2/q.
\]
The second assertion is a fixed-character statement, not a hybrid conductor estimate. The rational adelic trace formula is stated as the unconditional equality with ordinary completed-zero evaluation, rather than as an RH reformulation.

The scalar number-field paper also survives the proof audit. Its next version repairs a gamma-pole contour issue in the degree-at-most-three mean-square lemma, supplies the explicit polynomial coefficient proof and imported endpoint criterion, and makes its sectorwise scalar scope prominent. Its finite-character sum is not identified with Connes's original adelic simultaneous cutoff; infinite archimedean-character sums require further uniformity.

Every retained result from the omitted chapters is assigned a destination in STATEMENTS.tsv. PROOFS_FOR_THE_SERIES.md contains complete statements, definitions and proofs of the results needed by the continuation of the series. No new paper is written here. Historical computational observations are explicitly separated from calculations actually executed in this run.

## 1. Answers to every row of the two change registers

| Concern | Decision | Reason and implemented response |
|---|---|---|
| F3-C1-01 | Accept the wording change; hold the estimate | Matomäki et al. (2023), Lemma 3.9(ii), uses a known zero-free region. “No zero-location theorem is used” was too broad. The restored proposition names that input and says precisely that it requires no RH or GRH hypothesis. |
| F3-C1-02 | Accept | The original all-zero lower bound inherits the arithmetic dependency through Gram normalization. Its hypotheses impose no location condition on the zeros; its proof does use a theorem about a zero-free region. The posted distinction is correct. The original lower-bound argument itself was checked with the original Gram rate and remains valid. |
| F3-C1-03 | Accept | The original graph approximation and local endpoint argument have the same indirect arithmetic dependency. “None of these inputs supposes anything about the location of the nontrivial zeros” is the precise formulation. The local equality theorem is retained. |
| F3-C1-04 | Accept the stronger route; retain the proved original route | Theorem 5.3 and Proposition 5.6 were checked step by step. Their leakage/theta control closes the lower-bound and trace-transfer arguments with power rates. The original proof is an additional valid theorem, not a gap concealed by the replacement. Both routes now have an explicit role. |
| F3-C1-05 | Accept, with bibliographic correction | The periodic-coefficient extension is valid with the hypotheses stated in the paper. Its finite-window kernels handle zeros outside the open critical strip without assuming an invalid improper Mellin integral. The Saias–Weingartner locators are corrected to the published Theorem PDCB, p. 335; equation (2), p. 337; and the unnumbered zero theorem, pp. 335–336. |
| MAIN-C1-REM55 | Revise | “Not proved here” accurately described an omission in the shortened paper, not the mathematical state of the supplied original proof. The full operator estimate is now proved. The old remark also misstated the rate as a power of log c; the correct inverse bound is c times an arbitrarily large negative logarithmic power. The remark and closing note now explain the checked proof and the retained leakage route. |
| MAIN-C1-LEFTOUT | Hold the valid statements; update superseded status claims | Scope-based omission is not a refutation. All original numbered statements have been checked and mapped. The complete quantitative Hecke, natural Hankel, newform, Artin-induction, multiplicity, moments, shells, programme and matrix-normalization proofs are retained in the series handoff. Old blanket statements that even/degree-three Artin cutoffs and all GL(n) limits remain open are replaced by the exact supplied successor results. |
| E_CONNES_2_LOWDEG: none | Audit and revise the new paper on its own merits | This row records that the paper was a new scalar-gamma construction, not an edit of the old chapters. Its full analytic dependency chain was checked independently of that historical description. The corrections and explicit comparisons are given in §§4–6 below and in its next-version CHANGES.md. |

The supplied archive contains the root scalar referee report with NF-RROOT-01–06 and the separate taper report. It mentions another worker's NF-R1–R6 by identifier but does not contain their text. We do not invent those missing objections or certify an unseen historical response. Instead, we checked the delivered scalar paper itself and answered every concrete objection present in the supplied reports. This distinction is recorded in OPEN_DECISIONS.md.

## 2. Why the original operator estimate holds

### 2.1 Raw geometry and the parameter that is uniform

Fix the primitive character χ and its conductor q. Put R=Λ/q and c=ΛR. On the specified parity prolate space, let P be time restriction and B the band projection. For a selected raw vector ψ, set
\[
 A=PBP,\qquad w=BA^{-1}\psi.
\]
For sufficiently large c, the selected eigenvalues are at least 1/4. Hence Pw=ψ and \(\|w\|_2\le2\|\psi\|_2\). Fourier Cauchy–Schwarz gives
\[
 \sup_u |w(u)|^2\le C R\|\psi\|_2^2.
\]
Choose an absolute d>0 with Cd≤1/2 and put a=d/R. Then
\[
 \int_a^\Lambda|\psi(u)|^2\,du\ge\tfrac12\|\psi\|_2^2. \tag{G1}
\]
This holds on the principal constrained subspace as well. The argument does not depend on dimension, individual eigenfunction behavior or a choice of basis.

The sharp endpoint is important. The raw logarithmic transform \(U\psi(t)=e^{t/2}\psi(e^t)\), extended by zero above log Λ, has a jump in general. Its fractional Sobolev estimates are used only below exponent 1/2. The checked raw and theta lemmas yield
\[
 \|E_\chi\psi\|_{H^{1/16}}
 \le C_\chi(1+c)^{3/8}\|\psi\|_2. \tag{G2}
\]
This comes from the fixed-character critical-line growth bound and the raw \(H^{3/8}\) estimate. No endpoint trace in \(H^{1/16}\) is asserted.

### 2.2 The precise arithmetic input

For fixed K≥1 and B>0, the needed estimate is
\[
 \sup_{|\tau|\le N^K}
 \left|\sum_{n\le N}\mu(n)\chi(n)n^{-1/2-i\tau}\right|
 \ll_{\chi,K,B}\sqrt N(\log N)^{-B}. \tag{G3}
\]
To obtain it from Matomäki et al. (2023), Lemma 3.9(ii), first discard n≤2√N at cost O(N^{1/4}). Divide the rest into dyadic intervals contained in [Y,2Y], permitting shortened terminal intervals. In the source take
\[
 r=1,\quad X=Y^{2K},\quad \alpha=1/(2K),\quad A=B.
\]
Then \(X^\alpha=Y\), \(X\ge N^K\), and the fixed modulus satisfies \(q\le(\log X)^B\) for sufficiently large N. Each interval contributes at most \(C_{K,B}\sqrt Y(\log Y)^{-B}\). The dyadic square roots sum to O(√N), and log Y≥(log N)/2. This proves (G3). The all-frequency trivial bound is 2√N.

The fixed-modulus restriction is substantive: no estimate uniform for growing q has been smuggled into this deduction. The source's classical zero-free-region theorem is part of the proof's provenance. It is unconditional, but it is a zero-location theorem.

### 2.3 Finite inversion and the high-frequency remainder

Set \(N=\lceil c/d\rceil\), \(f=U\psi\), and \(e=E_\chi\psi\). The upper support is \(e(t)=0\) for t>log Λ; in the principal sector the mean-zero constraint supplies this property. For log a≤t≤log Λ, finite Möbius inversion gives
\[
 f(t)=\sum_{n\le N}\frac{\mu(n)\chi(n)}{\sqrt n}\,e(t+\log n). \tag{G4}
\]
Indeed, after expanding each finite theta sum, the coefficient at ψ(ke^t) is \(\chi(k)\sum_{n\mid k}\mu(n)\). All relevant divisors are included because \(k\le\Lambda/e^t\le N\). This is an almost-everywhere local \(L^2\) identity, not point evaluation of arbitrary representatives.

Let \(\mathcal B_N\) denote the translation operator in (G4). Its Fourier multiplier is the polynomial in (G3), with the paper's stated Fourier convention. Split at \(|\tau|=N^{16}\). On the lower frequencies use (G3) with K=16. On the upper frequencies use the trivial bound and (G2):
\[
\begin{aligned}
 \|\mathcal B_Ne\|_2
 &\le C_{\chi,B}\sqrt N(\log N)^{-B}\|e\|_2
      +2\sqrt N\,N^{-1}\|e\|_{H^{1/16}}\\
 &\le C_{\chi,B}\sqrt N(\log N)^{-B}\|e\|_2
      +C_\chi c^{-1/8}\|\psi\|_2.
\end{aligned}
\]
The exponent is exactly \(1/2-1+3/8=-1/8\). Equations (G1) and (G4) give \(\|\mathcal B_Ne\|_2\ge2^{-1/2}\|\psi\|_2\). Absorb the final term for sufficiently large c and square. Thus
\[
 \|E_\chi\psi\|_2^2
 \ge C_{\chi,B}^{-1}c^{-1}(\log c)^{2B}\|\psi\|_2^2.
\]
Apply this inequality to every linear combination of a raw orthonormal basis. It is exactly the required lower bound for the smallest eigenvalue of \(G_\Lambda\). This completes the operator step requested by R02; it is not merely a citation of (G3).

### 2.4 What the stronger supplied theorem changes

The known fixed-character consequence NT-L02 in the supplied catalogue gives critical-line Lindelöf growth and subpower reciprocal growth a fixed distance to its right. The exact classical input is Simonič (2023), Theorem 1, equations (4)–(6), and Corollaries 1–2. We use that result rather than re-proving its log-L estimate.

For 0<ε≤1 put δ=ε/4 and η=ε/8, and weight the logarithmic transforms by \(e^{\delta t}\). The raw mass estimate becomes
\[
 \|e^{\delta t}U\psi\|_2
 \ge 2^{-1/2}d^\delta\Lambda^\delta c^{-\delta}\|\psi\|_2,
\]
while its \(H^{3/8}\) norm is at most \(C_\delta\Lambda^\delta c^{3/8}\|\psi\|_2\). Mellin summation on \(\Re s=1/2+\delta\), followed by a split at \(|\tau|=c^2\), gives
\[
 \|e^{\delta t}U\psi\|_2
 \le C_{\chi,\varepsilon}c^{2\eta}\Lambda^\delta\|E_\chi\psi\|_2
      +C_\delta\Lambda^\delta c^{-3/8}\|\psi\|_2.
\]
Since δ≤1/4<3/8, the latter term is absorbable. Squaring gives inverse-Gram exponent \(2\delta+4\eta=\varepsilon\). Lindelöf and the raw \(H^{\varepsilon/4}\) estimate give the upper Gram bound. Apply both bounds with ε/2 for the condition number.

This proof is fully included in the next rational version and was separately checked after its author wrote it. It strengthens the conditioning result without asserting effective numerical constants or uniformity in conductor. The proof here does not supply either of those further assertions.

## 3. Audit of all nine zero-location sentences

| Original locator | Literal content and dependency | Decision |
|---|---|---|
| cutoff_estimates.tex:173 | Independence from every zero-location theorem; MSTT enters | Correct to no RH/GRH hypothesis, explicitly naming the classical zero-free input |
| unconditional_lower.tex:4 | Same blanket independence; original Gram bound is used | Accept the posted no-assumption wording |
| arithmetic_local.tex:15 | Same blanket independence through graph/Gram control | Accept the posted no-assumption wording |
| harmonic.tex:74 | Finite-packet geometry has no zero-location assumption | Retain; it computes both off-line Poisson kernels and critical Dirac masses |
| introduction.tex:172 | No zero-location hypothesis for the harmonic cutoff limit | Retain at that analytic scope; ordinary Weil equality is now an unconditional consequence of the supplied theorem |
| trace_transfer.tex:148 | The principal graph assertion imposes no zero-location hypothesis | Retain, without upgrading this to independence from every theorem in its dependencies |
| hecke_arithmetic_main.tex:392 | Its immediate proof uses lattice discrepancy, a Riesz mean, the stated graph bound and elementary inverse control | Replace the unnecessarily broad provenance wording by “No hypothesis about zero location is imposed; the graph and arithmetic inputs are the ones specified above” |
| hecke_local_upper.tex:749 | No location or separation assumption | Retain; the all-pole estimate removes clusters without reciprocal zero-gap bounds |
| artin_induction_cutoff.tex:100 | No zero-location hypothesis in the induction result | Retain; its preceding natural Hecke route still uses the classical reciprocal-coefficient zero-free input |

“No unproved hypothesis” and “no theorem concerning zeros” are different assertions. Only the former is generally appropriate for the old arithmetic routes. The replacement leakage route does not use the MSTT estimate. The optional strengthened Gram corollary expressly uses the now-established Dirichlet zero-location theorem.

The introduction's separate assertion that Alpöge enters “nowhere else” was also corrected. Its actual uses include the rational Weil equality, critical-line specialization of operator convergence, eigenvalue conclusions, periodic classification where a Dirichlet factor is used, and the new Gram corollary. The harmonic-measure trace limit itself is proved without that zero-location input.

## 4. The number-field paper and the old chapters

### 4.1 Exact agreement of the complex-place cutoffs

For the order-α Hankel transform
\[
 (H_cf)(y)=c\int_0^\infty J_\alpha(2c\sqrt{xy})f(x)\,dx
\]
and \(D_Nf(y)=N^{-1/2}f(y/N)\), direct substitution gives
\(H_{c/\sqrt N}=D_NH_c\) and \(H_cD_N=D_{1/N}H_c\). Consequently
\[
 H_{2\pi}P_{\Lambda/N}H_{2\pi}
 =H_{2\pi/\sqrt N}P_\Lambda H_{2\pi/\sqrt N}.
\]
This is the actual raw-operator comparison for complex gamma factors Γ(s+α/2) with real α≥0: α=0 in finite-order sectors and α=k−1 in holomorphic weight k. An imaginary norm twist is removed before this notation is used.

The nonzero spectra of the restricted and band-side concentration operators correspond by restriction and band extension. Selecting [ν,1] rather than (ν,1] can change the finite subspace at an exact threshold crossing, but both satisfy the spectral inequalities used in the proof. Thus equality of every finite projection is not claimed; equality of the limiting conclusions follows under either convention. The mean-zero constraints agree. The band-side integral constraint is the original value-at-zero constraint times the fixed factor 1/(2π). A fixed coordinate rescaling does not change the limiting vertical polar trace.

The threshold \(1-\Lambda^{-56}\) is not fixed and is not included in the scalar paper merely by invoking its fixed-threshold theorem. The original deep-cutoff estimates therefore retain separate content.

### 4.2 Statement-by-statement comparison with the requested new theorems

| New-paper result | Relation to the original chapters | Outcome |
|---|---|---|
| Theorem 1.2, smooth scalar gamma-transform cutoff | Includes the fixed-datum harmonic-measure conclusion for the corresponding Hecke, newform and entire Artin functions; it does not identify a prescribed matrix family | Compatible; use the theorem at its exact scalar scope |
| Theorem 1.3, sharp cutoff under (M) | Applies to the old natural Hecke and holomorphic cutoffs after the exact normalization above and the checked mean-square inputs | Same limiting measure; old explicit geometry and quantitative estimates retained |
| Theorem 1.4, ordinary-evaluation criterion | Gives actual Weil equality in the sectors covered by the supplied zero-location theorems | No general Hecke or automorphic RH is inferred |
| Theorem 1.5, operator limit and absorption | Adds local trace-norm and line-profile information; original multiplicity and nonfaithfulness distinctions remain valid | Compatible; no simplicity conclusion |
| Theorem 1.6, determinants | Supplies determinant convergence in the named critical-line sectors; self-duality and absence of a central zero remain necessary for the stated one-sided formula | Retain all stated conditions |
| Corollary 1.7, number fields | Finite sums of fixed scalar character sectors; norm pullbacks and same-sign totally-real sectors have the stated unconditional specialization | Does not establish all finite-order imaginary-quadratic GRH or infinite character assembly |
| Corollary 1.8, automorphic and entire Artin functions | A scalar gamma-transform construction in every degree, subject to the stated analytic datum | Does not validate the old short matrix window |
| Theorem 1.9, tapered eigenvalues | Additional quantitative interior spectral realization; repeated zeros split by the displayed finite moment block | H¹ control, empty packet and Gevrey refinement pass the targeted check |
| Theorem 2.2, leakage | Generalizes the raw geometric mechanism with a fixed datum and arbitrary admissible time edge | Explicit coefficient proof inserted; constants are not uniform in a varying datum |

The per-original-statement rows and exact destinations are in STATEMENTS.tsv. The detailed original-Hecke crosswalk is in agent_nf/audit.md. The other omitted modules' checks, including their external dependencies, are in agent_extensions/audit.md.

### 4.3 The corrected mean-square contour

The datum allows \(\Re\mu_j>-1/2\). When the finite dual Dirichlet sum is moved from \(\Re z=-3/4\) to \(1/4\), the gamma quotient may have poles at
\[
 z=1-s+\overline{\mu_j}+2m,\qquad
 \Re z=\tfrac12+\Re\mu_j+2m.
\]
A pole can be crossed, and a permitted parameter can put one on the proposed target contour. The revised proof chooses a fixed η∈(0,1/4) avoiding the finitely many relevant real parts.

The additional poles have imaginary part \(-\tau+O(1)\). Their finite-sum coefficients and all residue derivatives have polynomial growth, whereas Γ(z) has exponential decay there. Every extra residue, including a coincident higher-order residue, is therefore \(O_A(T^{-A})\). With \(X=T^{d/2}\), the new finite-sum line has mean square, up to \(T^\varepsilon\),
\[
 T^{-2d\eta}X^{2\eta}
 \bigl(TX^{2\eta}+X^{1+2\eta}\bigr)=T+X.
\]
The infinite tail on \(\Re z=-3/4\) gives the same order:
\[
 T^{3d/2}X^{-3/2}
 \bigl(TX^{-3/2}+X^{-1/2}\bigr)=T+X.
\]
The large vertical tails are exponentially negligible. Thus the original lemma and (M) for d≤3 remain proved. The next version contains the full corrected proof, not an instruction to repair it later.

## 5. Concrete referee requests

| Request | Resolution in this revision |
|---|---|
| Rational R01 | The leading asymptotic zero count is not a certificate of completeness. The numerical section is identified as inherited reported illustration; no completeness or newly reproduced computation is claimed. |
| Rational R02 | Complete inverse-Gram operator proof restored, with exact arithmetic input and uniformity. |
| Rational R03 | The posted rational shifted-Legendre proof was checked and retained. The analogous missing explicit proof is now supplied in the number-field paper. |
| Rational R04 | Workbench and permanent-record references are treated as historical provenance; this run's new records accompany this package, with no assertion that they were published. |
| Rational R05–R09 | These concern the separate fixed-semilocal manuscript: threshold notation, inverted compact coordinate, parity/Gauss phase, norm-twist sign, and the weaker fixed-S rate. Their historical response report is carried as such. They are not falsely presented as newly edited statements in these two supplied papers. The rational paper's own phase and Mellin conventions were checked. |
| NF-RROOT-01 | The coefficient hypothesis is now explicit as partial sums of both coefficient squares bounded by \(x^{1+\varepsilon}\) for each ε>0. |
| NF-RROOT-02 | Inserted the complete shifted-Legendre argument: roots in (1,2), alternating coefficient signs, \(P_j(5)<10^j\), Cauchy–Schwarz, and \((D+1)10^D\le20^D\). It implies the bound used in the absorption step. |
| NF-RROOT-03 | Restated all four assumptions and the conclusion of the imported endpoint criterion before use, crediting the rational proof. In particular the finite-packet superpolynomial estimate and polynomial bulk bound identify the projected boundary operators. |
| NF-RROOT-04 | Prominent scalar-sector and finite-character scope in the abstract, in addition to the precise restriction already in the body. |
| NF-RROOT-05 | Retained title-first attribution of the own-paper citation, added the exact Hexagon identifier and accompanying-version reference, and separated existing public records from this revision's package. |
| NF-RROOT-06 | The exact inherited programs are not supplied. Their numbers are unchanged and identified prominently as reported v1 illustrations not reproduced here. They are not certificates and are not premises of any proof. New finite arithmetic checks executed here have their scripts and outputs. No historical numerical release gate is claimed to have been rerun. |
| Taper referee | Rechecked real taper, finite packet gap, H¹ subspace control, exact first-order repeated-zero splitting, empty packet and Gevrey remainder. No amendment to the theorem is needed. |

An additional finite-height gamma-quotient convention is corrected: the two-sided Stirling estimate is for \(|\tau|\ge T_0\) depending on the fixed datum. The old literal threshold 1 could meet a finite gamma pole or zero. All asymptotic uses remain valid. If the principal sector is absent from a finite character sum, its two polar evaluations are now explicitly defined to be zero.

## 6. What remains of the omitted results

The complete proofs are in PROOFS_FOR_THE_SERIES.md, with stable original labels and a dependency index. Their disposition is mathematical, not based on how many pages they occupy.

- The complex Hankel rank, raw regularity, strict-margin approximation and deep-cutoff geometry are valid. The soft-compression argument, rather than variance alone, proves the rank lower bound.
- The Hecke lattice normalization, Riesz expansion, sharp improper Mellin formula, elementary crude inverse-Gram estimate, deep leakage, all zero jets, local equality, clustered-zero tightness and quantitative principal graph are valid. Their moving threshold and explicit rates are not erased by the new fixed-threshold theorem.
- The natural Hankel row estimate preserves the exact \(1-A\) energy. It does not infer a localized inverse bound from arbitrary Gram estimates. Chandrasekharan and Narasimhan (1964), Theorem 1, equation (57), has the complex-coefficient and equality-case scope used in the mean-square application.
- The newform chain includes weight one, the correct bad-prime coefficients, the fixed-form zero-free input, the weighted Riesz identity and the residue at zero. The derivative-count parameters of the cross-operator lemma are clarified as nonnegative integers. All odd irreducible two-dimensional Artin representations are covered by the precise modularity theorem used; no general Artin holomorphy follows.
- Artin induction retains all local factors and the exact conductor. The two conjugate inducing characters are not counted as two independent theta channels.
- The moment/inertia proposition and scalar multiplicity positivity remain valid. A positive scalar trace can annihilate a nilpotent radical; it does not construct a faithful Hilbert-space star representation of a nonzero self-adjoint nilpotent. RH does not imply simple zeros.
- The two smoothed divisor-shell asymptotics are now unconditional in their Dirichlet scope. They do not prove a uniform prime-by-prime shell assertion. The quartic-symbol examples and 6,000 finite coefficient identities were recomputed exactly.
- The ground-vector inequality and power-trace argument remain valid with their hypotheses. The relative spectral gap and geometric comparison are not consequences of the scalar cutoff formula.
- All five finite matrix-normalization propositions, including the Moore–Penrose identity and smoothing-order counterexamples, are valid.

The historical open-status paragraphs require two substantive updates. The supplied successor's theorem thm:intro-traces gives even degree-two and arbitrary degree-three Artin cutoffs under entireness of the individual Artin function, with its subsequent results listing unconditional holomorphy cases. Its theorem thm:intro-matrix gives zero local defect for the specified regularized matrix balls at \(L=\log\Lambda\), n≥2. The successful full and windowed all-zero matrix family is instead thm:intro-general-harmonic-traces, with a fixed complete harmonic type, calibrated determinant window and specified radial regularization. These source theorems are cited at their exact locators; their entire successor manuscript is not misrepresented as independently re-proved in this run.

## 7. After RH: actual consequences and retained construction problems

The exact supplied theorem predicates were read: RiemannZetaZerosOnLine, DirichletLNonvanishingRightOfHalf, DirichletLZerosOnLine and PrimitiveDirichletLZerosOnLine. Their scope was compared with the current primary proof and verification records. This run did not compile or kernel-replay the Lean development.

Within that scope, rational Weil positivity, the rational cutoff trace identity, its critical-line operator/eigenvalue specializations, and the shell asymptotics are theorems. The new conditioning corollary is an additional quantitative consequence. The supplied catalogue's NT-L02 is used at its fixed-character scope. No effective numerical constant, conductor-uniform estimate or deterministic eigenvalue-counting certificate is inferred from a qualitative asymptotic bound.

The existing Nyman–Beurling and Li positivity conclusions are already unconditional consequences and are not re-advertised as new equivalent criteria. The supplied quantitative Nyman–Beurling entries distinguish the basic approximation theorem from an optimal rate requiring stronger derivative information: MT-NB04 retains its explicit derivative lower bound. Likewise the source's AG-HEIGHT requires a specified normalized height/cycle identity. Analytic positivity does not supply an intersection theory on the square of the arithmetic site, a characteristic-zero Gysin realization, a Deninger space, or a faithful realization of all jet radicals.

For the Eisenstein-field Hecke band estimate, Cureton–Thorner's supplied Corollary 1.2 gives \(|\Re\rho-1/2|\le15/32\). Thus the already-proved comparison becomes unconditionally
\[
 |\mathfrak B_\chi(h)-\mathfrak W_\chi(h)|
 \le\tfrac{15}{16}\mathcal N_{15/32}(h)
       \sum_\rho\frac{m_\rho}{1+\gamma_\rho^2},
 \qquad
 \sum_\rho\frac{m_\rho}{1+\gamma_\rho^2}\ll_K\log(2+Q_\chi).
\]
Its complete statement, test seminorm and proof are in the handoff. Norm-descended Dirichlet sectors have equality. The cubic character associated with 269 does not become covered merely because its base is imaginary quadratic. General Hecke/newform/automorphic zero location and zero simplicity are not conclusions of this revision.

The general analytic cutoffs, inherited conditional comparisons and remaining geometric questions therefore have separate rows. A correctly stated conditional implication is marked “proved under a named hypothesis”; an unestablished construction is marked “not proved” with its first missing step. This does not leave an objection to a claimed unconditional theorem unanswered.

## 8. Evidence, reproducibility and source limits

Every proof reading is labelled targeted proof check. None is promoted to an independent re-proof merely because another instance read it. Each new mathematical amendment received a separate check before final integration. The records distinguish checks executed here, source statements used and rechecked here, historical background, and finite computation.

The two revised papers retain their single-file sources. Their PDFs, differences and change notes accompany them. The archive excludes the attached original source files, downloaded third-party papers and any earlier checkpoint ZIP. Source versions, SHA-256 values and the exact pages used are metadata in records, not copies of those sources. The proof handoff is an expressly requested revised deliverable.

### Selected references

Alpöge, L. (2026, November 20). *A remark on the Riemann hypothesis*. https://alpo.ge/remark.pdf. Exact shortened-proof predicates and public kernel-verification records are identified in the source ledger.

Burnol, J.-F. (2001). An adelic causality problem related to abelian L-functions. *Journal of Number Theory, 87*(2), 253–269. https://arxiv.org/abs/math/0001013. Theorem 3.2 and its number-field proof.

Chandrasekharan, K., & Narasimhan, R. (1964). On the mean value of the error term for a class of arithmetical functions. *Acta Mathematica, 112*, 41–67. Theorem 1, equation (57), pp. 62–63; hypotheses and residue convention, pp. 43–46.

Connes, A. (1999). Trace formula in noncommutative geometry and the zeros of the Riemann zeta function. *Selecta Mathematica, 5*, 29–106. https://arxiv.org/abs/math/9811068. Section VIII, Lemma 3 and the specified rational prolate cutoff.

Landau, H. J. (1985). An overview of time and frequency limiting. In J. F. Price (Ed.), *Fourier techniques and applications* (pp. 201–220). Plenum Press. https://doi.org/10.1007/978-1-4613-2525-3_12. Transition formula, pp. 209, 211.

Matomäki, K., Shao, X., Tao, T., & Teräväinen, J. (2023). Higher uniformity of arithmetic functions in short intervals I. All intervals. *Forum of Mathematics, Pi, 11*, Article e29. https://arxiv.org/abs/2204.03754. Lemma 3.9(ii), pp. 46–47.

Saias, E., & Weingartner, A. (2009). Zeros of Dirichlet series with periodic coefficients. *Acta Arithmetica, 140*(4), 335–344. https://doi.org/10.4064/aa140-4-4. Theorem PDCB, p. 335; unnumbered theorem, pp. 335–336; equation (2), p. 337.

Simonič, A. (2023). Estimates for L-functions in the critical strip under GRH with effective applications. *Mediterranean Journal of Mathematics, 20*, Article 87. https://doi.org/10.1007/s00009-023-02289-2. Theorem 1, equations (4)–(6), and Corollaries 1–2, pp. 2–3.

The complete bibliography for the retained proof modules, and exact locators for supplied successor results, are in PROOFS_FOR_THE_SERIES.md and the source ledgers.
