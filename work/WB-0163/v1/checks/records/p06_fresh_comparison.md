# Paper06: comparison after acceptance of the independent reconstruction

## 1. Decision and the independence boundary

**All six main theorem statements agree with the accepted, frozen independent reconstruction. I found no counterexample, missing main-theorem case, normalization discrepancy, or erroneous displayed numerical certificate in the comparison copy. The two broader auxiliary arguments that were explicitly outside my pre-freeze proof—the general conductor correction and generalized Hecke reduction—are closed by the manuscript's actual arguments, with the qualifications about source scope explained below. Their closure is a post-freeze comparison result. It must not be attributed retrospectively to the independent reconstruction.**

This report concerns only the authorized comparison copy. It does not assess editorial changes made afterward, and it does not certify the manuscript's separate computational files, which I was not authorized to inspect. Where the comparison uses computation, the programs are my own and the inputs are either my original statement-only input or literal data from the authorized comparison copy. The main six-theorem proof was already complete and accepted before that copy was opened.

The immutable mathematical proof is `records/p06_fresh_independent.md`, 332335 bytes, SHA256 `7e4d505cbbecd2ebf29bfe57577d32208bbbd9c257f87bb51154dbdbccedb75d`, frozen at 2026-12-07T03:15:03.393538+00:00. Its original 75-event exposure inventory is `records/p06_fresh_exposures.jsonl`, 89178 bytes, SHA256 `04c6c57e0f3175fd215b7384e8b6e1c6d9a8d93921af1f9b5e7259224ab475ad`. Both remain mode 0444 and have been rehashed unchanged during this comparison.

Root's acceptance record is `records/p06_root_fresh_acceptance.json`, dated 2026-12-07T03:24:16.476520+00:00. Root expressly authorized opening only `records/p06_comparison_manuscript.tex` for the present comparison. Before reading its body I checked the authorized SHA256. The copy has 93739 bytes and SHA256 `6b0763086263d362c7363da849885e10b9d4d17490f18fd6b1046d14f3a0d577`; the final check gives the same hash. All lines of this comparison copy, including the tables, appendix, and bibliography, have now been read. No updated manuscript, sibling proof, sibling computational program, or other target-paper source was opened.

The pre-freeze statement input already exposed the detailed formula-only conductor and Hecke definitions, in addition to the six statements, fifteen polynomials, and two tables. That exposure was fully disclosed in the frozen proof and inventory. The claim of independence is statement-led reconstruction with those explicit formula inputs, not discovery of the statements or formulas without being told them.

Every new external-source search, failed open, substantive passage, and incidental search-result exposure is recorded separately in `records/p06_fresh_comparison_exposures.jsonl`. The frozen 75-event inventory has not been extended or modified. A failed attempt to delegate the exploratory receipt task created no child agent because the concurrency limit had been reached; it supplied no mathematical information.

## 2. Separate status of the six main statements

| Main statement in the comparison copy | Pre-freeze independent status | Comparison result |
|---|---|---|
| `thm-ogg-covers`: the fifteen covers | Complete, with exact modular identities and all fifteen polynomial checks | Agrees. The manuscript's differential construction is a valid alternative to the independent eta-trace construction. |
| `thm-ogg-cm`: all rational CM values | Complete classification of all 121 rows, with exact completeness arguments and certified evaluations | Agrees. The manuscript's endpoint elimination is an alternative completeness and value computation. All 121 literal rows match the initial statement input. |
| `thm-ogg-cm-differences-main`: the opening finite CM-difference assertion | Complete for all 505 nonzero same-level differences | Agrees. Neither a generic auxiliary lemma nor an unperformed computation was needed to fill a finite case in the frozen proof. |
| `thm-ogg-17-all`: the level-seventeen classification | Complete for all 1218 nontrivial fundamental-discriminant twists: 122 rational, 57 locally soluble empty, 1039 locally obstructed | Agrees. The manuscript's covariant and finite-field proof differs from the independent trace and halving proof; its displayed alternate certificates check exactly. |
| `thm-ogg-fricke-factorization`: the general fundamental-discriminant factorization | Complete at its stated generality, including the permitted even and noncoprime cases | Agrees. The unsquared Borcherds product, two oriented CM components, and local coefficient normalization give the same factor (1/2). |
| `thm-ogg-all-cm-differences`: the detailed finite 505 theorem | Complete, including integral vector principal parts, finite zero-index cancellation, and all 502 reducible pairs plus the three vertical pairs | Agrees. An additional post-freeze check verifies all 952 admissible orientations and the manuscript's canonical count of 34 nonzero corrections. |

“Complete” in the middle column refers to the actual frozen proof and its prior exact executions, accepted by root. The right column records comparison with the supplied proof. These are separate assertions. The appendix's additional higher-genus enumerations are outside these six independent targets; their scope is addressed in Section 8 below.

## 3. Covers, rational CM completeness, and the general factorization

### 3.1 The fifteen covers

The independent construction expresses a suitable eta quotient and its Fricke conjugate through a trace polynomial (P(t)), then proves a polynomial identity of the form (P(t)^2-4b=R(t)^2F_p(t)). Its modular-function pole analysis establishes equality globally; checking a long finite series alone was not the argument. All fifteen (F_p) were certified as squarefree and with the required degrees.

The comparison copy instead triangularizes a basis of cusp forms and uses a quotient for (t), with the differential (q,dt/dq) divided by a chosen cusp form to construct (y). Its finite identity lemma applies because the specified principal parts remove every possible pole. A holomorphic function on the compact curve is constant, and the remaining constant is fixed by the cusp expansion. The cusp hypothesis needed in the construction is justified: the Fricke involution exchanges the two cusps, so neither cusp is a branch point of the hyperelliptic quotient. The ordinary-point gap sequence used there is therefore applicable. The resulting polynomials have the same normalized coordinate and agree with the independently certified fifteen models.

The two constructions thus supply different routes to the same global identities. There is no need to identify the individual intermediate modular forms in one proof with the eta expressions in the other.

### 3.2 All 121 rational CM values

The essential completeness restriction is the degree-two map from the modular curve to its Fricke quotient. A rational quotient point gives an unordered rational pair of CM (j)-endpoints. If the endpoints are exchanged by Galois, their common minimal polynomial has degree two; if each is individually fixed, both are rational. For distinct endomorphism conductors, Galois cannot exchange the two endpoints, since it preserves the endomorphism order. This excludes a hidden family of vertical points with nonrational individual endpoints.

My proof used the class-group action and the complete class-number-one and class-number-two order lists, then certified the values by rigorous evaluation bounds. The manuscript uses exact symmetric endpoint functions (A_p=j+j') and (B_p=jj'), and tests the 91 unordered pairs from the thirteen class-number-one (j)-values and the 29 class-number-two class polynomials. These are 120 candidates per level and 1800 candidate eliminations overall. The gcd elimination equations are a complete test once the class-number restriction is established. Their stated finite result agrees with the independent classification.

The new comparison checker parses the 121 literal CM rows from the authorized copy into numerical data and compares them with the independently used statement input. The ordered lists agree exactly, including the endomorphism-discriminant annotations, branch labels, and square classes. This comparison checks the table transcription. The earlier independent completeness argument and certified evaluation, not this equality of two tables, establish its mathematics.

The four vertical values receive the separate inputs required by their endpoint structure. In particular, they are not silently treated as a single primitive horizontal order. The manuscript's imprimitive-divisor subtraction and self-opposite component doubling agree with the vector principal parts in the independent certificates.

### 3.3 General fundamental-discriminant factorization

The general theorem was reconstructed before access to the manuscript; it was not inferred from its finite numerical instances. The proof in the comparison copy follows the same primary-theorem chain: Kim identifies the normalized class product, Schofer supplies the regularized CM average, and the explicit Kudla–Yang local coefficients convert the average into prime exponents. The rational lattice splitting and gluing calculation are written out in the supplied proof.

The critical normalization checks agree:

1. The input corresponding to the scalar form (2f_{d,p}) has vector principal part (q^{-d/(4p)}(e_\beta+e_{-\beta})). When the two components coincide, the coefficient is two rather than one.
2. The Borcherds product used for the cycle product is unsquared. Squaring it at this stage would double the final exponent.
3. Both orientations of the negative plane enter the CM average. Their contribution is accounted for before converting the lift into a logarithm.
4. The gluing residue is (r\equiv\mu\beta\pmod{2p}), and the negative-lattice index is (m_r=(dD-r^2)/(4pD)).
5. The local coefficient and CM mass normalizations yield precisely (e_q=\tfrac12\sum_r2^{o_D(m_r)}B_{D,q}(m_r)).

The negative-plane lattice is identified with the appropriate ideal lattice; the manuscript's basis differs harmlessly in sign from mine. It meets the hypotheses of the explicit local formula. The local theorem actually used includes the permitted even fundamental discriminants. A restriction to odd discriminants in an older special-case statement of Schofer's factorization is therefore not being misapplied as a proof of the even case. The conditions of the main theorem exclude the zero-index collision that requires the separate conductor lemma. No coprimality assumption between (D) and (d) has entered the argument.

## 4. General conductor correction: what is now justified

### 4.1 Pre-freeze scope and post-freeze status

The frozen proof certified the conductor expression on every principal part and every evaluation needed for the finite 502-pair domain. It did **not** claim a proof for arbitrary finite combinations of the (F_d). The comparison copy's lemma `lem-ogg-cm-conductor-correction` makes that broader assertion. Its proof provides the missing analytic passage, and that passage withstands the present source and normalization check.

The hypotheses matter. The evaluation discriminant is fundamental; (D=3,4) are expressly allowed. The CM orbit has a constant rational Fricke image (t_D). The input is a finite rational combination (F=\sum_dc_dF_d), its constant term is zero, its vector principal part is integral, and the resulting Borcherds product is finite and nonzero at the evaluation point. These are the hypotheses under which I accept the supplied general argument. This is not a claim about arbitrary harmonic Maass inputs, nonzero-weight products, or nonmaximal negative-plane lattices.

### 4.2 Cancellation is geometric, not an extra assumption

The two displayed coordinates in the definition of (z_D(d)) test membership of zero in the negative projection of the relevant lattice coset. Thus they select precisely the vectors parallel to the positive line at the CM lift. The two components (\beta_d) and (-\beta_d) contribute equal counts. A self-opposite component has doubled coefficient, so the same accounting remains valid there.

Borcherds' divisor formula counts one ray from each pair of opposite vectors. The local order on the upper half plane is consequently

\[
\operatorname{ord}_{z_D}\Psi_F=\sum_dc_dz_D(d).
\]

A finite nonzero value forces this order to vanish. This proves the zero-index cancellation required later. It also shows why the cancellation must be checked with vector coefficients and actual stabilizer orders, rather than with a scalar coefficient convention that discards the self-opposite doubling.

### 4.3 The raw lift is available on the cancelled support

Schofer's Theorem 3.4 in arXiv:math/0603714v1, PDF pp. 25–26, assumes weak holomorphy and integral nonpositive coefficients. It states finiteness of the pointwise regularized lift at a CM point and its average formula. It does not require the CM point to avoid the individual special divisors. The separate logarithmic corollary has an avoidance condition. The manuscript correctly applies the raw theorem first. The zero constant term and integral vector principal part meet its coefficient hypotheses. The zero-index coefficient is a common constant times the characteristic function evaluated at zero, so it disappears after the geometric cancellation above. This is a legitimate use of the raw theorem, including for even (D). (Schofer, 2006/2009, Theorem 3.4; retained source IDs in the supplement.)

For positive indices, the same ideal lattice and local Whittaker calculation used in the main theorem apply. The class-number normalization is (\Lambda(0,\chi_{-D})=2h_D/w_D), retaining (w_D=6,4) at (D=3,4). It gives the coefficient (w_D/(4h_D)) multiplying the finite sums (S_q(D,d)).

### 4.4 Why a conductor term remains after the orders cancel

The manuscript explicitly computes the finite difference between pointwise regularization and the continuous value of the logarithm. This step is essential. Vanishing of the total divisor order alone does not permit replacing every singular summand by its logarithmic value at the CM point.

Fix a reference vector (v_0) on the positive line. A vector of discriminant (Df^2) is (fv_0), up to sign and the fixed normalization of that line. Its small transverse parameter is therefore multiplied by (f^2). For the tail integral

\[
E_1(f^2x)=\int_1^\infty e^{-f^2xu}\,\frac{du}{u},
\]

the regularized value at (x=0) is the constant term of (1/s), namely zero. The nearby expansion is

\[
E_1(f^2x)=-\gamma-\log x-2\log f+o(1).
\]

Writing (c(v)) for the actual vector coefficient, the cancellation of local orders gives (\sum_vc(v)=0). Both the universal constant and the coefficient of (\log x) vanish in the sum. The remaining finite term is (-2\sum_vc(v)\log f). Since the zero-weight lift satisfies (\Phi=-4\log|\Psi|) off the individual supports, the continuous logarithm acquires (\tfrac12\sum_vc(v)\log f). The pair of opposite components contributes (2c_dz_D(d)), producing exactly

\[
\sum_{d=Df_d^2}c_dz_D(d)\log f_d.
\]

The sign and the factor of two are therefore correct. Adding this finite term to the positive-index contribution gives the stated exponent formula.

There is a sound continuity argument for the residual integral. The principal part has finite support. For each of its finitely many norms, the vectors perpendicular to the CM plane form a finite set in a positive definite lattice. After those terms are removed, the negative projection is nonzero. On a sufficiently small compact neighborhood, the positive definite majorants are uniformly comparable. The finitely many bounded vectors remain separated from the singular locus, while all sufficiently large vectors have a uniform Gaussian bound. These bounds give a common summable exponential majorant for the cusp tail and allow its limit to pass through the remaining sum and integral. No uniformity over an unbounded family of input forms is asserted or needed.

The external local formula was checked directly: Andreatta–Goren–Howard–Madapusi Pera's Proposition 5.5.1 and equations (5.14)–(5.17), author-final PDF pp. 49–50, distinguish the pointwise regularized value from the smooth value after the logarithmic terms are removed. Their proof displays the incomplete-gamma tail and its small-argument expansion. The broader arithmetic setup in that paper assumes odd field discriminant. Here only this complex local calculation is used; its proof and the manuscript's explicit tail calculation do not use that arithmetic assumption. The application to even (D) is thus justified by the local calculation itself and Borcherds' general singularity argument, not by an unstated extension of an integral-model theorem. (Andreatta et al., 2017, Proposition 5.5.1; Borcherds, 1998, §6.)

The manuscript's level-two example (D=4), (F=(F_{16}-F_4)/2) is a useful exact sign check: the positive-index product is (2^2 3^4), the correction supplies one factor of two, and the result is (648=|-104-544|). My independent finite certificates already verify this instance.

The lemma's notation (v_q) should be read as the exponent in its finite positive prime-power product. For an arbitrary allowed combination those exponents may be rational. The manuscript explicitly says that the applications below have rational values; the lemma does not need a blanket assertion that every possible Ψ-value is rational with integral exponents. This is a matter of preserving the stated interpretation, not a change to the result.

## 5. General Hecke reduction and cancelled intermediate values

### 5.1 The imported equivariance theorem has the required scope

The proof uses the full multiplicative Hecke norm, rather than only an identity between negative principal parts. The relevant published source is Jeon–Kang–Kim (2023), arXiv:2208.03924v2, dated 8 April 2023, §3, equation (3.1) and Theorem 3.1, PDF pp. 6–7. Its prime restriction is that the Hecke prime divides neither the modular level (N) nor the twisting discriminant Δ. In the untwisted specialization Δ=1 and (N=p), this is exactly ℓ∤p, including ℓ=2 at odd level. Theorem 2.1 requires real coefficients and integral nonpositive coefficients. The canonical weakly holomorphic inputs and their integral vector principal parts meet these conditions. Their zero constant coefficient gives weight zero. The norm is normalized to leading coefficient one, and its normalizing factor has absolute value one. (Jeon et al., 2023, Theorems 2.1 and 3.1.)

Thus the statement is not relying on the more restrictive odd-prime scalar Hecke convention without explanation. In the relevant normalization,

\[
\mathcal H_\ell F_d=F_{d\ell^2}+\left(\frac{-d}{\ell}\right)F_d+\ell F_{d/\ell^2},
\]

and the product of Ψ over the ℓ+1 cyclic branches is the product attached to ℓ(T_{1/2}(\ell^2)F), up to the stated unit-modulus normalizing factor.

### 5.2 The conductor graph polynomial is correct

The hypotheses require constant Fricke images at each conductor (1,\ell,\ldots,\ell^k). The argument is not claiming that an arbitrary CM class has a conductor-independent value. Write χ=⁠((-D/\ell)), (a=\ell-\chi), and (b=1+\chi). At conductor one, the ℓ+1 cyclic subgroups give (b) horizontal and (a) descending edges. At positive ℓ-power conductor there is one ascending edge and ℓ descending edges. The level-(p) subgroup transports uniquely along a cyclic ℓ-isogeny because ℓ∤p. Multiplicities count kernels, so the exceptional unit groups at discriminants (-3,-4) do not invalidate the counts.

With (e_j) denoting evaluation at conductor (\ell^j), the relations are

\[
H e_0=b e_0+a e_1,\qquad H e_j=e_{j-1}+\ell e_{j+1}\quad(j\ge1).
\]

They give (P_1(H)e_0=a e_1) and (P_2(H)e_0=a\ell e_2). For (j\ge3), applying (H) to (a\ell^{j-2}e_{j-1}) and subtracting ℓ times (a\ell^{j-3}e_{j-2}) cancels the ascending term. Hence

\[
P_j(H)e_0=a\ell^{j-1}e_j.
\]

This checks the special second polynomial as well as the later recurrence. Replacing it by a uniform recurrence at the second step would give a wrong initial correction.

### 5.3 The limit through intermediate zeros and poles is justified

An equality of weighted evaluation points alone would be insufficient if it were applied to infinite logarithms. The manuscript supplies the needed limiting argument. Every branch of a Hecke correspondence is a real fractional linear isometry of the upper half plane. Compositions remain isometries. If two branches end at equivalent lifts of the same Fricke point, a deck transformation identifies the target lifts and preserves their hyperbolic distance from the image of the perturbed source.

For a fixed small source distance (s), the modulus of the centered disk parameter at each such target is exactly ⁠(\tanh(s/2)). A meromorphic weight-zero function with local order (m) therefore has magnitude ⁠(C\tanh(s/2)^m(1+o(1))), with the same positive (C) for the equivalent target lifts. The local order is the order upstairs, so it already includes elliptic ramification. The Fricke invariant input (T_{pA}-t) has the requisite invariance; any unitary multiplier would also preserve absolute values.

The signed conductor-graph identity cancels the multiplicity at every intermediate point. It therefore cancels both the powers of the disk modulus and their leading constants. At the final conductor, the hypothesis (t_k\ne t) ensures a finite nonzero value. Taking the limit leaves exactly ⁠(|t_k-t|^{a\ell^{k-1}}). There is no missing derivative factor: ordinary coordinate derivatives can have different magnitudes, whereas the isometric disk modulus used in this argument is identical along the branches being cancelled.

This establishes the broader auxiliary lemma in the comparison copy. It is an assessment using the newly read proof and source, not a claim that my pre-freeze finite verification proved general Hecke equivariance or its limiting extension.

## 6. Exact comparison of the finite 505 formulas

The new checker uses my existing exact arithmetic functions for Hilbert symbols, representation counts, gluing residues, zero-index tests, and Hecke principal parts. It evaluates both orientations whenever both endpoints are horizontal. Every admissible orientation satisfies zero-index cancellation and produces the exact prime factorization of the corresponding integer difference.

The result is 952 orientations of 502 unordered pairs. Selecting the smaller evaluation conductor, then the smaller evaluation coordinate, gives exactly 34 pairs with a nonzero conductor correction. This agrees with the manuscript's rule and count. The frozen independent proof recorded 50 selected cases with zero-index terms under its own orientation convention. That is a different statistic: having zero-index terms is not identical to having a nonzero total conductor correction, and the orientation convention also differs. The comparison therefore resolves the apparent numerical difference without changing either record.

For the three remaining vertical level-two pairs, the supplied proof uses a level-one endpoint norm. Its class-product weights differ from the level-(p) Fricke weights because the level-one components are self-opposite and there is no further Fricke quotient. The four displayed raw coefficient rows were recomputed directly from my existing definitions with (p=1):

| (D) | (d) | Nonzero (S_q(D,d)) |
|---:|---:|---|
| 3 | 4 | (S_2=4, S_3=2) |
| 3 | 16 | (S_2=8, S_3=6, S_{11}=4) |
| 3 | 28 | (S_3=8, S_5=8, S_{17}=4) |
| 4 | 28 | (S_3=28, S_7=4, S_{19}=4) |

The weights (3/2) and 1, the indicated half-inputs, and the fiber multiplicities give (792=2^3 3^2\cdot11), (3825=3^2 5^2\cdot17), and (4617=3^5\cdot19). The last reduction removes the previously covered factor (3969=3^4 7^2). These agree with the direct exact factorizations in the frozen proof. The level-one normalization is explicitly handled in the manuscript and is not borrowed unchanged from the level-(p) quotient.

The full new output records each of the 952 orientations, the canonical 502 choices, all correction terms, and the four raw level-one rows. It is `records/p06_fresh_comparison_controls/verified_run/p06_fresh_comparison_controls.json`, 433214 bytes, SHA256 `eff16f3f2675ded2d105e5ddb8caa61aa106b35351f3ac55b10409ceab1ea159`.

## 7. Level seventeen: comparison of two complete proofs

My independent proof treats a rational point on the quartic as a quadratic-field point on an elliptic curve with a specified trace, then excludes the five rank-one cases by explicit halving and square-class certificates. The manuscript instead uses a degree-four covariant map to

\[
E_D:\quad Y^2=X^3-891D^2X-648810D^3.
\]

The map is ⁠(\delta(t,y)=(36DU(t),54D^2yU'(t))), where (U=(3F'^2-4FF'')/(48F)). The comparison checker verifies its curve identity as an exact rational-function identity. Its degree-four kernel argument is valid: after a branch point is chosen as geometric origin, the involution is negation, all four branch points form the two-torsion subgroup, and the map factors through multiplication by two followed by an isomorphism. The rational divisor-difference map yields the same factorization, so the intervening isomorphism descends. Consequently a rational quartic point would make the image a full coset of (2E_D(\mathbb Q)), as required by the obstruction argument.

The local congruences in the comparison copy were checked independently in the new program. The two excluded 2-adic square classes are already obstructed modulo 32 on the affine chart and on the even-parameter reciprocal chart. All four displayed reductions and expansions at 17 are exact coefficient congruences. These agree with the deeper finite-disk local certificates in the frozen proof. The real and remaining odd-prime arguments use the stated squarefree polynomial and its discriminant, and the local partition agrees with the independent total 1039.

The torsion argument uses the unique rational two-torsion point (T=(90D,0)), good-reduction group orders, and the explicit possible halves of (T). The two extra torsion cases are (D=1,-4). For the nontrivial twists in the main theorem, the infinite points are not rational. The finite (T)-fiber is excluded by a quadratic of discriminant 17. The (D=-4) witness maps to a nontorsion point. Thus the rational witnesses give infinite rational point sets as asserted; mere existence of a single torsion witness is not being mistaken for positive rank.

For the five rank-one empty cases, I entered the manuscript's alternative rational (X(P))-coordinates and listed primes as literal inputs. The checker reconstructs a rational ordinate, forms (P+T) by exact addition, enumerates the indicated finite elliptic groups and their doubling images, and tests the primitive quartic fiber polynomial on every projective residue. Every claimed obstruction holds:

| (D) | Manuscript (X(P)) | Doubling primes for (P,P+T) | Fiber primes for (P,P+T) |
|---:|---:|---|---|
| (-1636) | (-42536) | (5,5) | (3,3) |
| (-1412) | (36675288/289) | (5,5) | (5,11) |
| (-1124) | (-82052) | (5,5) | (3,3) |
| (901) | (2287639/25) | (7,7) | (3,3) |
| (1292) | (3383679579964/9090225) | (13,5) | (3,3) |

The derivative intervals printed in the manuscript each strictly contain the corresponding independently frozen certified interval. This new containment check does not claim to rerun the manuscript's midpoint/trapezoid routine. The independent intervals were already recomputed by the separate portable mathematical package using exact outward bounds. Together with the sign, the cited rank-zero/rank-one theorems, and the finite-field tests, both proof routes exclude the same 57 everywhere locally soluble torsors. Their nonzero cohomology classes have exact order two because the rational degree-two divisor kills the class. The main classification is consequently unchanged.

## 8. Other supplied auxiliaries and limits of this comparison

The comparison copy also includes affine and conic reductions, the repeated Fricke class invariant, and an appendix on central values, higher-genus analytic orders, rank-zero twists, and finite local classifications. These have been read as supplied manuscript material. Their role in the six main statements has been checked at the needed scope.

In particular, the level-seventeen nonvanishing needed for the main theorem is independently established in the frozen proof, so that theorem does not depend on accepting the appendix's entire larger table. The appendix's manifold enumeration—such as the 7344 nontrivial higher-genus twists, 3938 first derivatives, 55 second derivatives, and the 307-row level tables—is **not** an additional pre-freeze independent computation by this agent. I have not run the manuscript's programs or claimed an independent exhaustive reproof of those out-of-scope tables. Root's separate arithmetic and final referee review must supply any gate required for them.

The analytic mechanism described in the appendix is mathematically coherent: exact modular symbols settle central values; signed Mellin sums with explicit tails settle the first nonzero derivative; lower derivatives must vanish before the stated higher-derivative simplification is used. The rank-zero point argument also needs the ordinary-point gap sequence and the stated torsion bounds. These are legitimate mechanisms, but reading them is not equivalent to executing every numerical instance.

No mathematical repair to any of the six main statements is required by this comparison. Two presentation points deserve preservation in the final editing: state clearly that the AGHMP citation supplies a local complex calculation rather than its odd-discriminant arithmetic theorem, and keep the raw-lift theorem separate from the off-support logarithmic corollary. The supplied proof already makes the decisive analytic distinction. There is also a grammatical fragment around the Borcherds/AGHMP citation in the conductor proof; correcting it is editorial and does not change the calculation.

## 9. Computational delivery and clean re-execution

### 9.1 Previously accepted mathematical package

The frozen mathematical portable package ran nine delivered programs: one GP input generator, seven exact Python certificate programs, and the runner. Its clean rerun receipt and manifest remain unchanged. That package regenerated the class-polynomial inputs, but it did not separately execute each of the four original exploratory GP files. The distinction is now recorded explicitly rather than treating functional overlap as script-level rerun coverage.

### 9.2 Four exploratory GP programs: separate gate passed

The four original programs are `p06_fresh_polclass.gp`, `p06_fresh_rank1.gp`, `p06_fresh_rank1_cover.gp`, and `p06_fresh_rank57.gp`. They were delivered with their literal inputs and original outputs. The only portability change was replacing the absolute output path in the class-polynomial program by a package-relative path; the change is recorded. Their mathematics and literal input lists were unchanged.

Each was executed once, serially, in a newly empty folder populated only with the delivered files, using the authorized PARI/GP 2.19.1 runtime. All four exited with code zero, and each reproduced its original output, ignoring only outer whitespace. No random seed was changed. The exploratory rank bounds, point searches, and saturation at bound three remain exploratory evidence: they are not silently upgraded to rank proofs or full saturation proofs. The accepted mathematical proof uses the exact analytic and finite halving certificates for those conclusions.

The separate freeze is dated 2026-12-07T03:32:16.773419+00:00. All delivered artifacts have mode 0444:

| Artifact | Bytes | SHA256 |
|---|---:|---|
| `records/p06_fresh_exploratory_package.zip` | 11220 | `5863ea2393e7ce76ed3f834a601e9d264ec7196e85df96113d6d00e33c386234` |
| `records/p06_fresh_exploratory_rerun_receipt.json` | 4587 | `4520e89708c5278037ea070050df894d5eac4071437a374ff8827febac748932` |
| `records/p06_fresh_exploratory_manifest.json` | 4932 | `c4f5c1fe22a720f741ac334c272ecf0752a904db7b8085bfe2f7f52ed3d15a91` |

### 9.3 Post-freeze comparison checker: separate gate passed

The comparison package contains the new checker, the already delivered independent arithmetic module, the original statement-only input, and literal comparison inputs. It does not read the comparison manuscript at runtime. Both executable programs were separately run once from an initially empty delivered-files directory; all assertions passed. The full exact outputs and actual commands, exit codes, stdout, and stderr are delivered. The imported arithmetic program is byte-for-byte identical to its prior portable version.

The comparison checker verifies the exact counts and alternate certificates stated in Sections 6–7. It checks containment of previously certified derivative intervals; it does not claim to regenerate those intervals in this small additional run. The separate arithmetic-main execution again reports 121 CM rows, 505 pairs, 122 points, 1218 nontrivial fundamental twists, and zero defects.

This package was frozen at 2026-12-07T03:35:40.636666+00:00:

| Artifact | Bytes | SHA256 |
|---|---:|---|
| `records/p06_fresh_comparison_controls.zip` | 56145 | `5d33a6d0c57ebaa9223a3d29745a9ddafb0bc49ef5fbaf346e3d99e460d347c2` |
| `records/p06_fresh_comparison_controls_manifest.json` | 2462 | `85cf47ec2c400f3c1989ded5fffac09a58f4cb63210eec07427ab4f1056d573d` |
| `records/p06_fresh_comparison_controls/clean_rerun_receipt.json` | 1582 | `e87e0d16c601151cbf34fcbdffdb680b06e7a3115ffb24d6ba0726ab4836b51d` |

## 10. Primary references newly checked for this comparison

The full supplement retains every returned reference ID, URL, query, date/version metadata, and exact returned line ranges. The following are the mathematical source imports; the search results also exposed incidental titles and abstracts, separately logged. No raw external source excerpts remain in the final deliverables. Before freeze, the generic metadata parser was tightened because some temporary date-metadata fields also contained search snippets; the supplement records that correction explicitly while preserving every source exposure. The web screenshot requests returned text placeholders rather than actual image content, so they are not claimed as visual reads.

Andreatta, F., Goren, E. Z., Howard, B., & Madapusi Pera, K. (2017). Height pairings on orthogonal Shimura varieties. *Compositio Mathematica, 153*, 474–534. https://doi.org/10.1112/S0010437X1600779X. Read the author-final 59-page PDF at https://www.math.mcgill.ca/goren/PAPERSpublic/GSpin_final.pdf, especially Proposition 5.5.1 and equations (5.13)–(5.17), PDF pp. 49–50. Main retained identifiers: `turn290531681view0`, `turn658103821view0`, `turn658103821view1`, `turn658103821view2`. Import: the local regularized-tail identity and smooth finite part, not the global arithmetic theorem.

Borcherds, R. E. (1998). Automorphic forms with singularities on Grassmannians. *Inventiones Mathematicae, 132*, 491–562. https://math.berkeley.edu/~reb/papers/aut/aut.pdf. The retrieved 64-page author PDF is headed 29 September 1996, corrected 29 May 1997, and contains at least one later remark dated 23 February 2018. New returned passages include the §6 singularity proof and the §13 logarithmic normalization and divisor argument. Main retained identifiers: `turn411937312view1`, `turn458333253view1`, `turn458333253view2`. The pre-freeze inventory separately records the earlier use of this source.

Jeon, D., Kang, S.-Y., & Kim, C. H. (2023). Hecke equivariance of generalized Borcherds products of type (O(2,1)). *Journal of Mathematical Analysis and Applications, 527*, Article 127386. https://doi.org/10.1016/j.jmaa.2023.127386. Read arXiv:2208.03924v2, 8 April 2023, retrieved via https://arxiv.org/pdf/2208.03924, especially Theorem 2.1 and §3, equation (3.1), Theorem 3.1 and its product proof, PDF pp. 3–7. The explicit versioned PDF and export-domain attempts failed before the unversioned URL returned v2. Main retained identifiers: `turn855006761view0`, `turn498496600view1`, `turn532877993view0`. Import: the full weight-zero multiplicative norm and the stated prime restriction.

Schofer, J. (2009). Borcherds forms and generalizations of singular moduli. *Journal für die reine und angewandte Mathematik, 629*, 1–36. Preprint arXiv:math/0603714v1, 30 March 2006, https://arxiv.org/pdf/math/0603714. Read Theorem 3.4 and its proof, PDF pp. 25–26, and the distinct logarithmic Corollary 3.5 on p. 27. Main retained identifiers: `turn411937312view0`, `turn458333253view0`, `turn704694841view0` through `turn704694841view5`. Import: raw regularized finiteness and the average at CM support with integral nonpositive coefficients; the off-support corollary is not applied termwise to cancelled singular summands.

## 11. Final gate statement

The accepted independent six-theorem reconstruction remains immutable and complete. This authorized comparison supports the supplied six main proofs and closes the two expressly distinguished general auxiliary arguments using their actual post-freeze proofs and precisely scoped public-source imports. The four exploratory GP reruns and the additional comparison-program reruns are complete, separately packaged, and honestly distinguished from the earlier nine-program package. I made no manuscript edits. Any final editorial relocation, provenance wording, and broader appendix computation gate belong to root's subsequent review of the edited manuscript.
