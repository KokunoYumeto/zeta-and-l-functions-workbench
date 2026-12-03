# Review of E_ALPA_05_CUE and the next version of hexagon:2612.00030

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 2 December 2026. A separate instance of the same model checked the isolated-pair critical-value calculation. This is a mathematical proof review by models; no human or general formal verification is claimed.

## 1. Disposition of the letter

The supplied posted text has three diff hunks. They change front matter, credit and the description of earlier checks; the only bibliography change identifies Alpöge's note as untitled. They do not change a theorem statement or a displayed proof calculation. In particular, the `proof marked incomplete` kind attached to c01 is not supported by any change in the supplied diff. The accompanying reason correctly identifies Ben Arous–Bourgade, Forrester–Lebowitz and Csordas–Smith–Varga as the authors of the inputs or comparison. Those credits are accepted.

Every substantive change and the incidental page-break decision has a row in `VERDICTS.tsv`. The publication destination is the restored final's collision paper, which becomes version 2 of hexagon:2612.00030. No duplicate next-version manuscript is created in this review folder. The source and built PDF are in `papers/cue_collisions/`; `next_version.diff` compares that complete source with the supplied posted text, and `stage2_changes.diff` compares it with the supplied 1 December final.

The revision restores the title-footnote dedication and describes the historical Claude reading as its record reports it. The abstract is 166 words, begins with the early-collision theorem, and ends with the producing model, setting and check statement. The main body explicitly identifies its relation to the posted version. The mathematical statements A–E, the centered-product lemma and the distant-label corollary are preserved. The proof of A now prints the error caused by the critical-point shift, and the determinant bound is cited as Bornemann's Section 4, equation (4.1).

## 2. Statement-only reconstruction of Theorem A

The reviewer first read the theorem statement and definitions, without opening its producing proof. The following reconstruction was sent to the root worker before the body was read. The root then read the centered-product lemma and the complete producing proof, checked the reconstruction, and explicitly confirmed the coefficient, parity, remainder derivatives, root count and crossing argument. This is a statement-only reconstruction by one instance followed by a targeted proof check by another instance of the same model.

Write the two zeros as (b\pm\delta/2), and put
\[
 f(b+h)=G(b)e^{Lh}(h^2-\delta^2/4)R(h),\qquad
 L=G'(b)/G(b).
\]
The centered Hadamard product is
\[
 R(h)=\prod_{G(\xi)=0}\left(1+\frac{h}{b-\xi}\right)e^{-h/(b-\xi)}.
\]
The elementary inequality 
\(|(1+z)e^{-z}|\le e^{|z|^2/2}\) follows from 
\(\log(1+2\Re z+|z|^2)\le2\Re z+|z|^2\), with zero factors treated directly. Consequently 
\(|R(h)|\le e^{S|h|^2/2}\), where 
\(S=\sum(b-\xi)^{-2}\). The genus-one exponential factor cancels because the value and logarithmic derivative are matched at (b).

Set (\kappa=\delta^2S) and 
\(t_3=\delta^3\sum(b-\xi)^{-3}\). Expansion of the logarithm and then exponentiation give
\[
 R(\delta w)=1-\frac\kappa2w^2+\frac{t_3}{3}w^3+
 O\!\left(\kappa^2|w|^4e^{2\kappa|w|^2}\right),
 \qquad |t_3|\le\kappa^{3/2}.
\]
Here the cubic bound follows from the inclusion of square-summable sequences in cube-summable sequences. A fully global remainder follows by scaling (h\sqrt S), using Cauchy's coefficient bound on the unit circle for the inner disk, and the growth estimate outside that disk. This also covers (S=0), when (R=1).

The exact conjugation identity is
\[
 e^{aD^2}(e^{Lh}p(h))
 =e^{Lh+aL^2}(e^{aD^2}p)(h+2aL).
\]
Its proof is expansion of the three commuting terms in 
\((D+L)^2\). Equivalently, it follows by completing the square in the Gaussian transform. With (a=\delta^2u), 
\(z=b-2aL+\delta y\) and a standard normal (V), the nonzero factors divide out and the zero equation becomes
\[
 J(u,y)=\mathbb E[(W^2-1/4)R(\delta W)]=0,
 \qquad W=y+\sqrt{2u}\,V.
\]
Gaussian domination gives holomorphy on fixed bounded complex (u,y) sets for sufficiently small absolute (\kappa), with the same remainder order for fixed derivatives on smaller compact sets. The expectation is even in \(\sqrt u\), so there is no branch ambiguity at zero.

The Gaussian moments now give
\[
\begin{split}
 J(u,y)={}&y^2+2u-\frac14
 -\frac\kappa2\left[y^4+(12u-\tfrac14)y^2+12u^2-\tfrac u2\right]\\
 &+\frac{t_3}{3}\left[y^5+(20u-\tfrac14)y^3+(60u^2-\tfrac32u)y\right]
 +O(\kappa^2).
\end{split}
\]
The quadratic-order correction is even in (y); the cubic-order correction is odd. On 
\(|y|=2\) and (0\le u\le1/4), the base quadratic has modulus at least (15/4). Rouché therefore counts exactly two zeros in the moving disk for the entire time interval. The same argument for (J_y=2y+O(\kappa)) counts one critical point. Its real analyticity and reality follow from uniqueness and conjugation, and (J_{yy}=2+O(\kappa)>0) on the real disk.

At (y=0), (J_y(u,0)=O(\kappa^{3/2})), hence the critical point satisfies (y_*(u)=O(\kappa^{3/2})). Taylor's formula gives the decisive error estimate
\[
 J(u,y_*)-J(u,0)=J_y(u,0)y_*+O(y_*^2)=O(\kappa^3).
\]
Thus the critical value is
\[
 D(u)=2u-\frac14-\frac\kappa2(12u^2-u/2)+O(\kappa^2),
 \qquad D'(u)=2+O(\kappa)>0.
\]
Its endpoint signs are opposite, so it has one zero. First (u_c=1/8+O(\kappa)); then 
\(12(1/8)^2-(1/8)/2=1/8\) gives
\[
 u_c=\frac18+\frac\kappa{32}+O(\kappa^2).
\]
At the crossing, the critical second derivative and critical-value derivative are nonzero. The local quadratic factor has a simple discriminant zero. Its two real roots before the crossing become a conjugate nonreal pair after it. A further crossing would require another zero of (D), which strict monotonicity excludes. Returning to the original coordinate gives
\(z_c=b-2a_cL+O(\delta\kappa^{3/2})\), with no size restriction on (L). This proves every conclusion of A at the stated scope.

The added displayed remainder in the manuscript is precisely the Taylor calculation above. The two-angle example and the literal-cubic controls also reproduce the time coefficient and reject an incorrect coefficient or heat sign.

## 3. Complete proof review of the remaining statements

The producing proofs were opened before these checks. These are targeted proof reviews, not statement-only reconstructions. The first-part review does not relabel inherited 1 December reconstructions as new checks; further statement-only work requested by the parent run remains a separate event.

**Theorem B.** The polynomial in (w=e^{iz}) has degree (N) and nonzero endpoint coefficients throughout every compact heat interval. Polynomial and reciprocal bounds keep its roots in a compact annulus, which establishes that the first loss of reality takes place by collision. The cotangent velocity computation gives 
\(g'\ge-2\cot(g/2)\), so 
\((\cos(g/2))'\le\cos(g/2)\). A closing gap must have positive initial cosine and closing time at least 
\(-\log\cos(g(0)/2)\ge g(0)^2/8\). The even/odd terminal Fourier modes establish finite first-collision time; the relevant coefficient zero sets have measure zero.

The three-point Gram determinant extracts the squared Vandermonde and gives 
\(\rho_3\le CN^9\prod_{i<j}|x_i-x_j|^2\). Integration over a forward arc of length 
\(\ell=N^{-7/6}\) gives (CN^9\ell^8=O(N^{-1/3})). On the resulting no-triples event the shell bound is (S\le C\ell^{-2}), including all periodic copies. The Ben Arous–Bourgade minimum-gap scale is (N^{-4/3}), so 
\(\delta_N^2S=O_{\mathbb P}(N^{-1/3})\). This proves the ratio estimate. The joint order-statistic limit has almost surely separated first two points, so the global closing-time lower bound identifies the first pair with probability tending to one.

The whole-window argument was checked independently of real-root velocity after the first collision. Take (T=AN^{-8/3}), (h=N^{1/24}N^{-4/3}), pair gaps at most (h), and use singleton disks for the remaining points. The no-triples event makes these clusters disjoint. The respective centered transforms have exactly two and one roots by Rouché, uniformly even as a paired gap divided by \(\sqrt T\) tends to zero. Pair disks have radius (O(h)=o(\ell)), singleton disks radius (O(\sqrt T)=o(h)), and their explicit drift bounds preserve disjointness. Their counts add to (N), which exhausts the polynomial divisor at every time. The monotone pair critical value prohibits a return on this interval. Squaring the normalized gap coordinate maps (3y^2dy\,db/(2\pi)) exactly to 
\((3/2)\sqrt v\,dv\,db/(2\pi)\). There is no missing population of roots after collision and no hidden replacement of angular heat by polynomial heat.

**Theorem C.** The one-point Palm projection is the codimension-one removal of the normalized evaluation vector. The finite Vandermonde expansion gives the multiplier determinant directly. The leakage estimate follows by multiplying its squared singular values and using (1-t\le e^{-t}). A rank-one removal changes the leakage by at most one. For each odd phase mode, the symbol has two jumps of modulus two; its Fourier expansion yields the coefficient (4/\pi^2) in front of \(\log N\). Even modes vanish exactly by Haar rotation. Insertion of a bounded local count generating factor costs a bounded Hilbert–Schmidt norm, so the odd mixed determinant still tends to zero. Cauchy coefficient extraction gives each fixed count event, and hence each fixed neighbor gap. The rescaled Palm kernels converge to the reduced sine kernel, with a summable Fredholm-series majorant; cyclic summation gives the required tightness. Finally the trace-moment estimate bounds the exterior-phase derivative uniformly for (r\le r_0<1). Its change across a tight scaled gap vanishes. The independent uniform phase then gives exactly the printed triangular sign correlation.

**Theorem E.** Under rotation, the common index correction is an integer and contributes one common sign, which disappears on squaring. Averaging the square over one phase period produces the exact positive odd-harmonic weights (8/(\pi^2 k^2)). The two-point Palm projection has codimension two; its determinant loss is at most the constant factor (e). At each sign jump the integration region contributes 
\((4/\pi^2)\int\sin^2(t/2)dt/t\); both endpoints therefore give 
\((4/\pi^2)\log(1+N\ell)-O(1)\). The determinant takes one half of this exponent, giving (p=2/\pi^2). The smooth part costs a bounded amount at 
\(\ell=\min(d_*/4,[8k(1+H)]^{-1})\). This yields 
\(C_{r_0}k^p(1+Nd_*)^{-p}\), valid for every odd (k). The spatial singularity is integrable because (p<1), and 
\(\sum_{k\ {m odd}}k^{p-2}<\infty\). Both integrations preserve the exponent. The stale (1/32) in the note fragment is therefore corrected to (2/\pi^2), in agreement with the paper and the root revision table.

**Distant-label corollary.** Forrester–Lebowitz's continuous-density bulk-spacing local limit is stated at the required Palm scope. Scheffé's identity upgrades its pointwise density convergence to (L^1). The Gaussian characteristic function and that (L^1) error then give vanishing at every fixed nonzero frequency. The absolutely convergent triangular Fourier series passes this to the sign correlation. Simultaneous sign-reversal invariance determines all four pair probabilities; the order of the two limits is preserved.

**Theorem D.** Differentiation of the sine void probability gives (E''=f_1) with (E(0)=1,E'(0)=-1). Two integrations by parts against (d_2(1-s)) give the alternating integer-void series; the two boundary contributions at zero cancel. The Fourier-feature Taylor remainder gives the printed Hilbert–Schmidt error and trace-norm product bound. Bornemann's general perturbation inequality is applicable to the two trace-class operators. The odd/even monomial Gram matrices yield the stated finite determinant by Sylvester's identity, including its signs. The positive block Schur complement gives (E(s+t)\le E(s)E(t)); the sine compression has no eigenvalue one because a compactly supported band-limited eigenfunction would vanish. The resulting geometric series bounds the entire tail. The fresh ball calculation below verifies the strict printed endpoints.

## 4. Literature and source checks

`SOURCE_LOCATORS.tsv` gives every bibliography input and the opened locator. Eight arXiv source packages were fetched and their TeX read, including the classical extreme-gap and spacing papers. Source SHA-256 values are in `SOURCE_FETCH_RECEIPTS.json`; no external source text is copied into the deliverable. The Csordas–Smith–Varga scan pages 109–110 were visually read; their lower-bound expression expands, using (g=2S+O(\delta^2S^2)), to 
\(-\delta^2/8-\delta^4S/32+O(\delta^6S^2)\), exactly the comparison printed in the paper. The author announcement page 1 was opened through web retrieval, and its editorial title was checked.

The current source comparisons retain the operator maps: with (w=e^{i\theta}), 
\(\partial_\theta^2=-(w\partial_w)^2\), and the real characteristic polynomial contains (w^{-N/2}). Hall–Ho's multiplicative operator is printed explicitly, and Kabluchko's angular operator and heat direction are given. Hall–Ho's Conjectures 1.4 and 1.8, HHJK Theorem 2.6 and Sections 2.3/6.4, Assiotis's planar theorem, and Nishigaki's consecutive-spacing and ratio formulas were matched with the text's actual claims. The comparison makes no claim that these subjects lack mathematical connections.

Fresh searches on 2 December 2026 used “CUE heat collisions extreme eigenvalue gaps,” “CUE phase sign Palm collision,” “unitary early heat collisions,” and “CUE empirical labels balance,” with the current-year range where supported. The searches returned the posted paper and the surrounding primary literature already identified above; they produced no additional theorem to add to this review. This is a search report, not a proof of novelty or an exhaustive assertion about all publications.

Bornemann's February 2010 erratum was also opened. It adds a quadratic error term to the special positive-operator Lemma 4.1. The certificate uses the general equation (4.1) at the start of Section 4, whose exponential maximum-trace-norm factor was verified in the primary TeX. That erratum calls for no change to the enclosure.

## 5. Computations and check provenance

The three delivered programs were run from a fresh directory containing only those program files. Their current metadata identifies GPT-6 Astra (OpenAI), ChatGPT Pro mode. The receipts distinguish an existing program replay from a newly written implementation.

* The heat/Palm program passed all 69 checks at 70 decimal digits. It applies the heat operator to a literal cubic, checks the exact two-angle collision, and constructs one- and two-point compressed multipliers from Fourier integrals. The incorrect heat sign, incorrect second collision coefficient and constant-phase substitute are adverse controls.
* The empirical program passed its exact rational rotation identities and finite energy checks. The measured logarithmic coefficient was 0.4052847348373704, against (4/\pi^2=0.4052847345693511\); the false doubled coefficient was rejected. These floating computations are finite controls, not ball certificates or asymptotic proofs.
* The adjacent certificate used degree 128 and 768 Arb bits. It reproduced 
\(A_{\rm adj}\in[0.6665466018372107200719020708703782\pm6.03\cdot10^{-35}]\), with a tail bound below (4.231\cdot10^{-35}), verified both strict theorem endpoints and rejected the false (2/3) control.

The supplement reports a separate reading by Claude Opus 5.5 (Anthropic), effort max, dated 2 December 2026: 50-digit recomputation of the adjacent probability, a hand check of the alternating series, and label simulations through (N=500). It expressly did not check collision Theorems A and B. That reading is recorded as supplied historical evidence; it does not replace any fresh event above. The earlier 30 November Claude reading is likewise preserved as a dated record, without asserting that this stage performed it.

## 6. Production and remaining verification boundary

The current source is standalone, with an internal bibliography and the original workbench and registry links. It builds with the supplied pdfLaTeX builder in three passes. The largest overfull box is 0 pt and there are no unresolved references or citations. Every one of the 18 rendered pages was inspected, including the title footnote, all theorem displays, the long root-exhaustion proof, the numerical enclosure, the closing note and references. No clipping, overlap or missing glyph was observed. The text was read once as a proof checker and again for the reader's sequence of definitions, credit, main theorem, proof overview and scope.

This review establishes the first-part letter dispositions and fresh targeted proof checks. Fresh statement-only reconstructions of B–E are separately assigned by the parent run; inherited checks are not substituted for that assignment. The next-version source is already corrected and built, so those further checks can act on its current statements.

A next version in `papers/cue_collisions/`, with the explicit critical-value remainder, restored credit and dedication, accurate version and check provenance, exact determinant locator, and corrected empirical-rate record.
