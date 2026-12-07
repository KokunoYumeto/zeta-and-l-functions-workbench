# Referee report: E_SO_SELMER

## Status and scope

**Final nonediting referee verdict: PASS. The exact final source and 24-page PDF identified in the final release section are approved. Unresolved mathematics: 0; credit/citation: 0; presentation: 0; computational-scope issues: 0. Earlier provisional stages below are retained as audit history.**

The nonediting referee is GPT-6 Astra (OpenAI), ChatGPT Pro mode. The runtime does not expose a separate reasoning-effort setting; none is invented here. This is a separate worker of the same model, not an independent human referee or a formal verifier. The review began on 7 December 2026 UTC. The source reviewed is the complete 1,821-line, 82,619-byte `05_E_SO_SELMER/source/paper.tex`, SHA-256 `e48669de12b47ce843d0fde97a4987b011ba364b2d64187ff5c0f2843e94f16b`.

I read the entire source, including all 19 theorem-style statements, all 16 proof environments, the two worked examples, all displayed calculations, front matter, and bibliography. I independently checked the closest primary arguments of Koymans–Smith and Wu–Zhu, and the precise positive-algebraic-rank result of Çiperiani–Stix. I also searched current literature from the target claims. I did not edit the manuscript or the global ledgers. Before its immutable freeze and root authorization, I did not read the isolated statement-only re-proof or send its worker any target-proof information. Subsequent authorized comparison is recorded separately below.

The root worker separately reproduces the manuscript's arithmetic calculations and controls; the source worker opens every citation and checks its exact locator. Those checks must not be attributed to this referee as if I had executed them myself. My own finite cochain test is described below, with its clean-directory receipt.

The principal conclusion of the proof review is that the simultaneous prescription is supported by the argument as written. In particular, I found no missing finiteness assumption in the full-primary conclusion, no improper use of a merely abelian Frobenius prescription, and no lost local correction term in the product-twist comparison. The Koymans–Smith bibliography needs an exact representation pin: the accessed v1 PDF and v1 HTML display different internal dates. My initial unqualified characterization as a false date was overbroad and is corrected in the audit erratum below. The credit and exposition need the revisions listed next.

## Findings and responses

All locators in this section refer to the initial source hash above. A final delta review will record the revised locators and whether the response is complete.

| ID | Kind | Place | Finding and required response | Response at this stage |
|---|---|---|---|---|
| R05-01 | credit and citation; audit erratum | Koymans–Smith bibliography entry, lines 1775–1780 | The v1 PDF title page is dated **16 May 2024**, with arXiv submission **15 May 2024**. The originally linked v1 HTML instead displays **24 August 2026** internally, as independently observed by the frozen re-proof worker and confirmed by the source worker. Pin the cited PDF and its date. The original HTML-linked date was not an unsupported invention; the earlier audit description of a definite false date was overbroad. | Complete: the final source pins the PDF representation and its two May dates; the conflicting HTML date and the overbroad initial audit criticism are preserved in the audit erratum. |
| R05-02 | credit and citation | Abstract; introduction lines 63–77; rank-two lead-in lines 1443–1454 | The rank-two construction at n=0 substantially overlaps Wu–Zhu, not only in the abstract group isomorphism: the six forms, rational Kummer rows, fixed-prime basis, pairing prescription, and counting exponent occur there. Their basis and vanishing opposite Selmer group also imply the completed bases at n=0. Distinguish the simultaneous nonzero second block and the explicit localization/torsor conclusions from these inherited results. | Corrected in title, abstract, introduction, comparison outline and §8. A first abstract phrasing risked over-attributing localization; the revision observed at SHA e9f62fdf… resolves it. |
| R05-03 | presentation | Abstract, lines 54–56 | The first sentence does not name the work from which the argument starts, as required by the requested paper format. Open with the Koymans–Smith pairing method and the Wu–Zhu direct product comparison, then state the new simultaneous prescription. Keep the final provenance sentence exact about the checks and the unavailable effort setting. | Complete: revised first and final sentences meet these requirements; the immutable statement-only reconstruction was completed, read in full after authorization, and reconciled before final release. |
| R05-04 | presentation | Lines 384 and 1742–1754 | The internal series name and the history of the longer draft are inappropriate in the public paper. Replace the first paragraph by a mathematical scope statement. Recast the Method note around actual production, proof checks, computations, source checks, and their limits; preserve the two supplied repository addresses and CC0 dedication. | Complete: replaced by a mathematical Scope paragraph and an accurate Method note. The two addresses and CC0 dedication are preserved, and all stated present-audit completion claims were verified before release. |
| R05-05 | presentation | Proofs beginning at lines 506, 669, 869, 969, 1107, 1266, 1346, 1457 and 1710; review other proofs around half a page | Add a short motivating outline before each long proof, or a sentence pointing to an immediately preceding outline and identifying the additional issue addressed there. The global overview is useful but does not explain the local purpose of each long proof. The comparison outline should explicitly credit both nearest sources. | All 16 proof environments now have outlines; each was read and checked for mathematical accuracy and credit. |
| R05-06 | credit and citation | Rank-one scope paragraph following Theorem A | Current public OpenAI preprints state a low-corank converse and an exact BSD formula that apply to this family. Their precise hypotheses and the formal application were checked. Root elected to carry them as explicitly identified external background, not as inputs to A–C. Add a short application with exact Theorem 1.1/page 3 citations and retain the distinction between the full integral Mordell–Weil regulator and the height of the marked three-adic generator. | Inserted application passes: it displays the Kummer sequence, uses corank one, separates outside inputs from A–C, and states both the integral-regulator and prime-to-three-Sha limitations. |
| R05-07 | credit and citation | Theorem B interpretation and §3 | The paper correctly says that the finite matrices are classical isogeny descent. A precise reference for that classical descent, for example Cohen–Pazuki §§3–6 or Elkies–Rogers §3, would make the credit more useful. The full cube-free, both-direction matrix is proved here, so this is not a missing mathematical justification. | Added ER §3, PDF p.5, and CP v3 Definition 1.3, PDF p.4, and Theorem 3.1, pp.7–8. I independently opened each and verified the specialization. |
| R05-08 | mathematics (external source; typographical) | Cohen–Pazuki v3, proof of Theorem 3.1, PDF p.8 | One displayed equality drops the square from `(uX^3−u^(−1)Y^3)^2/(4Z^6)` while identifying it with y^2. The preceding difference-of-squares expression determines the missing square. This is a false printed equality, not a false source theorem or a gap in the target argument. | Visually confirmed and exact counterexample checked: a=0, b=2, u=4, X=−1, Y=0, Z=1 gives y^2=4 while the printed unsquared expression gives −1. This fits the source's positive-b normalization and nonexceptional cube-class case. The target's independently verified cubic identity is correct; source worker informed for its locator record. Root elected to add a concise citation footnote recording the correction. |

There is **no identified mathematical error** among the 19 numbered statements in the initial source. The response to R05-06 is an additional consequence of explicitly cited external results, not a repair of A–C. Absence of a discovered error is not a claim that the external preprints or the manuscript have been formally verified.

Suggested Wu–Zhu credit, in substance: for n=0 the rank-two rank and primary-group prescription, six linear forms, fixed-prime Selmer basis, and X^(1/3)/(log X)^6 count are due to Wu and Zhu, Theorems A–B, Propositions 5.1 and 5.3, Lemma 6.2 and Corollary 6.3. Their basis modulo the isogeny already implies the completed bases because their opposite Selmer group vanishes. The present extension permits nonzero prescribed primary groups on both curves through an additional supported constant-character block, and gives the marked localization maps and both identified torsor models.

## Complete statement and proof inventory

| Statement | Initial source locator | Check and conclusion |
|---|---|---|
| Theorem A | 107–177; proof 1107–1257; local and torsor supplements below | Checked existence of the fixed primes, full governing groups, disjointness, exact Selmer dimensions, two independent rational Kummer classes, both nondegenerate pairing blocks, rank and exponent conclusions, completed bases, Frobenius compatibility, prime-tuple unweighting, and bounded multiplicities. No extra generic-rank or Sha-finiteness assumption is used. |
| Definition 1.1 | 194–225; justification 854–924 and 1120–1148 | The supported primitives exist; the image groups are the full displayed groups. The two fields are disjoint, and the chosen central perturbations are legitimate rational conjugacy classes. A symplectic form on the radical exists because both fixed dimensions are even. |
| Theorem B | 247–293; matrix proof 572–612; termination 669–726; defect 728–760 | Checked every local row, including exponent two at a prime and the conductor-nine sign at three. The two full-three dimension formulas account for the different rational kernel terms. The exact paired defect and the equivalence with the full killed-isogeny condition follow without assuming finiteness. D=1 is treated separately and correctly. |
| Theorem C | 302–382; proof 1457–1691; localization 1710–1740 | Checked the two added Kummer coordinates, full semidirect product, both descents, rational point identities, marked Kummer independence, two pairing blocks, completed bases, six-form prime count, height bound and multiplicity, and the two localization kernels. The n=0 construction must receive the fuller credit above. |
| Lemma 3.1 | 443–475 | The division polynomials exclude extra rational three-torsion using valuations modulo three. The D=1 exceptions are correct. A rational nine-torsion point on A would produce a rational root of the displayed monic cubic; its five nonzero residues modulo five exclude that root. Higher three-power torsion reduces to order nine. |
| Lemma 3.2 | 499–570 | Checked the valuation argument at primes other than three, the separate p=2 case, the integral good-reduction model, and the complete local-three normalization and strict Hensel criterion. The finite mod-27 table is a genuine exhaustive criterion, not merely a necessary congruence. Its enumeration is assigned to the root arithmetic controls. |
| Example 3.3 | 614–624 | D=6 gives s_phi=0 and s_psi=2. The point (24,120) has Kummer class 96, equivalent to 12, independent of the torsion class 6. The no-pairing bound forces rank one and trivial full three-primary groups. Exact arithmetic reproduction is assigned to root. |
| Lemma 4.1 | 633–660 | The isogeny point quotients sum to r+1 because the rational phi-kernel has order three and the rational psi-kernel is zero. This statement remains true at D=1: the rational three-torsion of C_1 is not its psi-kernel. Alternating pairing ranks give the stated bound. Equality without pairings kills both isogeny kernels and hence all three-primary Sha. |
| Proposition 4.2 | 662–726 | The global obstruction to a full-torsion lift is locally zero. For mu_3, use the Brauer injection; for F_3, restrict to Q(zeta_3), use the same injection, and corestrict, multiplying by two. The norm searches terminate once solvability is established; finite local evaluations can be found by smoothness and strict Hensel searches. The opposite full-Selmer images are the radicals, giving the two dimension formulas. |
| Corollary 4.3 | 762–783 | With a known nontorsion point, U=1 forces rank one and the killed-isogeny condition. Repeated exact division of P+jT by three terminates because the valuation of its nonzero free coefficient drops. Prime-to-three torsion does not affect the completed basis. The corollary does not claim that every rank-one specialization satisfies U=1. |
| Proposition 4.4 | 785–809 | Çiperiani–Stix Theorem A(3), not its analytic-rank-one part, applies. A compatible Tate sequence in the Weil–Châtelet group lies in its maximal divisible subgroup, which is the maximal divisible subgroup of Sha at positive algebraic rank. The inverse-limit Kummer sequence has no residual lim-one term from the finite rational torsion groups. |
| Lemma 5.1 | 818–852 | Checked the inflation argument on the normal subgroup generated by inertia outside S. The restricted primitive is a conjugation-invariant character; tame Frobenius forces nonzero inertia only at primes congruent to one modulo three. Global cubic Dirichlet characters remove each such inertia component, finitely many in number, without changing its coboundary. |
| Lemma 5.2 | 854–924 | Both sorts of pairwise cups vanish locally and globally. At split bad primes the local condition is a line, hence isotropic; at places without mu_3 the relevant H^2 with trivial F_3 coefficients is zero. Supported inflation supplies primitives. Independent first coordinates plus commutators give every central coordinate and therefore the full groups. Complex conjugation has the required action. |
| Proposition 6.1 | 938–1098 | Read and checked line by line against KS and Wu–Zhu. The change of torsion extension is 2 chi_t in both directions. The primitive difference is supported, while the common primitive itself need not be. Old local terms cancel, fixed cocycles vanish at new primes after coherent embeddings, and all other differences are unramified. The inert half-square normalization and primitive independence are correct. Detailed review follows below. |
| Proposition 7.1 | 1261–1326 | The minimal local models, formal logarithm, component calculation, and valuation of P−T give a generator of A's formal subgroup. The differential factors are 1 for phi and 3 for psi. The local psi-map is an isomorphism, and C/C_1 is A/3A_1, hence (Z/3)^2. This yields exactly the claimed localization maps. |
| Proposition 7.2 | 1330–1407 | Checked the diagonal cover, the trace-zero norm cubic, the projective coordinate change, the translation matrices, and the sign reversal between conjugated coordinate maps and the point cocycle. Both models have the asserted Jacobian action and Kummer class. Local and rational solubility follow with the stated action, not merely from an unidentified Jacobian. |
| Remark 7.3 | 1409–1422 | The diagonal cubic change of variables yields coefficient −432(abc)^2. A rational sixth power cannot change its sign to the positive coefficient of A_D. Consequently diagonal cubics cannot substitute for the opposite torsor classes. |
| Example 7.4 | 1424–1439 | The empty-block specialization has D=1 but k>1. The governing prescriptions reduce to inertness. Point and parameter formulas agree with the general construction; the reported primality and large-coordinate substitution are assigned to root's exact checks. |
| Proposition 8.1 | 1695–1740 | Checked all valuations of u_P,v_P,u_Q,v_Q and their sums. P−T is a formal generator and Q+T lies in the formal group. The logarithm ratio eta is integral, and the displayed kernel vector is primitive. Applying phi preserves the ratio and removes the rational torsion. Both kernels are free rank-one Z_3-modules and the companion cokernel remains (Z/3)^2. |

## The decisive cochain comparison

### Underlying torsion modules and the common coefficient

The relevant full-torsion sequence for S_psi is `0 → F_3 → A_n[3] → mu_3 → 0`; that for S_phi is `0 → mu_3 → C_n[3] → F_3 → 0`. In Koymans–Smith's notation these are the cases d=16 and d=−432. Their extension parameter is `d n^2/16`; its cube class is n^2 in either case because −27 is a rational cube. Thus replacing D by Dt changes the extension cocycle by 2 chi_t in both cases. This is not an analogy between unrelated modules: it is the same explicit module computation with the two quadratic coefficient lines interchanged.

The elliptic twist isomorphism preserves the Weil pairing and induces the fixed identifications on the kernel and quotient. Once these one-dimensional coefficient identifications are fixed, the induced map `mu_3 tensor V tensor V → mu_3` is a single nonzero scalar. It cannot depend on the pair of basis indices or on a place. A separate scalar for the two directions is allowed and is exactly what the proposition states.

### Global primitives and their support

A global full-torsion lift F of f exists by Proposition 4.2. The difference between the abelian section lift s_n f and F is a W-valued one-cochain. Its cup with g supplies a primitive for `d(s_n f) cup g`. Hence the global two-cochain used in the Cassels–Tate formula exists without an unproved H^3 vanishing assertion.

Writing z=−h gives `dz=−f cup g`, and the ordinary cup differential gives

`d(chi_t cup z)=chi_t cup f cup g`.

Accordingly, under the fixed comparison of the two sequences, the two primitives can differ by `2 kappa chi_t cup z`. Only this difference needs controlled ramification. The arbitrary common primitive e_D cancels algebraically in the difference of the two local Cassels–Tate expressions. This directly addresses the possible auxiliary-ramification problem; asserting that e_D itself was supported would have required an additional argument that the manuscript correctly avoids.

### Local embeddings and coherent changes

At an old place t is a local cube. Choosing the embedding of its fixed radical so that it belongs to the local ground field makes chi_t identically zero as a cocycle. The twist isomorphism is then locally Galois equivariant and carries the point-Kummer lift on one curve to that on the other. Both the section term and the Weil pairing are compared in the same underlying sequence, so the complete local expressions agree.

At a new split prime all fixed radicals lie in the local ground field, so every multiplicative fixed cocycle is zero. At an inert new prime the extension is unramified and all these cocycles are locally trivial. A single conjugation by an element with a suitable vector coordinate removes their entire Frobenius vector at once. The image over K surjects onto that vector group, so such a conjugation exists. Constant F_3-characters are invariant under conjugation and are already zero by hypothesis. Thus the local full lifts may all be chosen zero. Embeddings at different places are independent choices in the invariant-sum formula; no global modification of the chosen supported primitive is being concealed.

Outside the old and new sets, the two modules and all relevant classes are unramified. Good reduction permits unramified point-Kummer lifts. After cancellation of e_D the difference is an unramified Brauer class and has zero invariant. This concerns the difference of the expressions, not either individual primitive.

### Inert normalization and reciprocity

For `F=((v,z),iota)`, direct multiplication in the defined group gives `F^2=(0,2z−B(v,v))`. Its square lies in the central coordinate group fixed by all conjugations. Removing the vector coordinate therefore produces a unique representative `(0,z_p)iota`, where

`z_p=(2z−B(v,v))/2`.

This is the value of the now-character central cochain on rational arithmetic Frobenius. The local cup invariant is `±v_p(t) z_p/3`. The same sign works at split and inert primes: after unramified quadratic restriction both the invariant and the Frobenius evaluation acquire a factor two. There is no additional factor two in the rational local formula. In H^+ the fixed constant characters are zero at the new prime, so Frobenius itself is central and no half-square is taken.

Changing a supported primitive adds a global F_3-character eta. The change in the sum is the sum of local invariants of `chi_t cup eta`. It vanishes at old places because t is a local cube and elsewhere outside the new places because it is unramified. Global reciprocity makes the new-place sum zero. This works even when split fixed primes allow more characters than the conductor-nine character appearing in the n=0 source.

### Independent finite control

The program `code/E_SO_SELMER/referee_cochain_controls.py` constructs the order-54 group directly from its multiplication law. It checks all 2,916 ordered pairs for the central coboundary and all 157,464 ordered triples for associativity and the cup-differential identity. It checks all 27 inert elements for the unique zero-vector conjugate and its half-square coordinate.

Two false controls are rejected: using the displayed central coordinate before conjugation fails for 12 inert elements, and using the unhalved square coordinate fails for 18. An explicit counterexample is `F=(1,1,0,−1)`, whose square is `(0,0,2,+1)` and whose intrinsic coordinate is 1, neither 0 nor 2.

The program was run normally and then rerun from an otherwise empty directory containing only the delivered script. Both runs passed; stderr was empty. The receipt is `records/p05_referee_cochain_controls.json`; script SHA-256 is `8ad651949f4f1f7a6d626d68461ac3711d5e225ce094dc8dbf23bccfec99d135`. This certifies the finite group/cochain algebra tested, not the arithmetic existence of the fields or the global pairing formula.

## The paired defect and the full-primary conclusion

Let a and b be the two isogeny-Sha kernel dimensions. The rational point quotient dimensions sum to r+1; hence `a+b=s_phi+s_psi−r−1`. The radical interpretation of the pairings gives

`dim Sha(A)[3]=a+b−t_psi`, and `dim Sha(C)[3]=a+b−t_phi`.

The restricted map phi on Sha(A)[3] has kernel of dimension a, so its image has dimension b−t_psi. Similarly the restricted psi-image has dimension a−t_phi. Their sum is exactly U−r. These are dimensions of finite three-torsion groups, which are finite from Selmer theory; no finiteness of the full Tate–Shafarevich group is inserted.

If the defect is zero, a=t_phi and b=t_psi, and both full three-torsion groups equal their corresponding isogeny kernels with nondegenerate restricted Cassels–Tate pairings. An element x of order nine would have 3x nonzero in three-torsion and would satisfy `<3x,y>=<x,3y>=0` for every three-torsion y. This contradicts nondegeneracy. Every higher order reduces to order nine, and a divisible three-primary summand would contain such elements. Therefore the entire primary groups are finite and killed by the corresponding isogenies. Conversely that killed-isogeny condition makes both restricted images zero and gives U=r. The rational Kummer images are then exactly the pullback radicals.

The argument checks the whole primary group rather than identifying a Selmer quotient and silently treating it as the whole group. It also explains why positivity of the paired rank bound alone, without equality and the rational point lower bound, would not suffice.

## Marked bases, local images, torsors, and counts

In rank one the three moving Kummer coordinates of the torsion class and marked point are independent. In rank two the three rational rows have an invertible three-column minor, while all fixed-prime classes have zero moving coordinates. These facts show both rational independence and disjointness from the fixed Sha blocks. The opposite rational isogeny quotient is zero, so `C(Q)=phi A(Q)` and `psi C(Q)=3A(Q)`. The Kummer rows therefore form a basis modulo three; Nakayama gives the claimed completed bases. This only controls the index at three and does not assert an integral basis of the whole free Mordell–Weil group.

For k congruent to plus or minus one modulo nine, k is a three-adic cube unit. On the minimal A_1 model the only singular residue class has no lift because it would force a square congruent to six modulo nine. Thus the component group is trivial, the smooth reduction has order three, and rational three-torsion splits that quotient. The formal logarithm identifies the formal subgroup with 3Z_3. The marked point minus T has formal parameter valuation one, which proves it is a generator rather than merely a nonzero local point. On the companion curve the differential calculation and local Kummer table give the formal image and the two-dimensional finite quotient. The rank-two logarithm ratio gives the exact primitive kernel vector, including the torsion correction in A's completed basis.

For the norm model, the two trace-zero linear forms are independent over L: a zero determinant would put a nontrivial cube root of unity in the cyclic cubic field. The given projective transformation takes the defining cubic to A_D. Applying sigma to the coordinate map gives translation by −T, while applying sigma to the inverse image of the origin gives the point cocycle +T. These signs are consistent. The diagonal model is the multiplicative cover with Kummer class t; its map to A_D fixes the isogeny direction. Opposite classes have inverse Jacobian actions on isomorphic underlying genus-one curves. No claim is made that the displayed plane coefficients are literally identical for opposite exponent vectors.

For the three-form count, all determinants outside 90D are nonzero and the forbidden lines leave `(ell−1)(ell−2)>0` residue pairs. For six forms they leave `(ell−1)(ell−5)>0`; ell is at least seven. At primes dividing 90D the prescribed congruences make every value a unit. The maximal abelian subextension is precisely K times the fixed cyclic cubic fields, so the Artin restrictions agree with the congruence classes at every coordinate. Enlarging by cube roots of two and three adds no abelian quotient over Q. Positive rectangles can be chosen inside the cone of positivity. Removing proper prime powers and coincident values costs lower-order terms; ordering the prime factors bounds twist multiplicity by 3! or 6!. In rank two a reduced marked fraction has at most four assignments to the denominator/numerator factor pairs. These facts give the stated exponents without equating parameter pairs to distinct curves.

## Small, exceptional, and limiting cases

| Case | Check |
|---|---|
| m=n=0 | Both fixed blocks are zero-dimensional; H^−=K and H^+=Q. The unique empty alternating form is nondegenerate in the required sense. The moving-prime equations still give the rational rank and bases. The twist parameter k is larger than one, so the D=1 exceptional torsion in the reference curve is not mistakenly used for the final twist. |
| n=0<m | The constant block is absent; the rank-two prescription and its implicit completed bases reduce to Wu–Zhu. The rank-one construction remains valid with its three inert moving primes. |
| n=m>0 | All fixed primes split. The mutual cubic conditions ensure that every local fixed cup still vanishes; no argument requires an inert fixed prime. Both radicals have even dimension. |
| Singular or zero reference pairing | The construction modifies only its radical by a nondegenerate alternating form. Either nonzero common scalar leaves the radical block nondegenerate and leaves the original nondegenerate complement unchanged. It is unnecessary to guess the reference matrix or the global reciprocity sign. |
| D=1 in Theorem B | S_psi=0 and S_phi is the conductor-nine line. C_1 has rational three-torsion, but C_1[psi](Q)=0; the latter is the kernel relevant to the point quotient formula. The separate argument correctly gives rank zero and trivial three-primary Sha. The D>1 full-three formulas are not asserted at this exceptional value. |
| Prime exponent two | The factor e_p in the split-prime row is necessary. It comes from matching valuations in the local line generated by D. The 3-adic table distinguishes a=1 from a=2 and does not silently assume squarefreeness. |
| Non-cube-free rational parameter | The curves are reduced by the explicitly stated rational-cube scaling before applying the cube-free matrix. A sign is itself a rational cube. The formulas for marked parameters include the cube scaling and do not claim the same unscaled point coordinates for all representatives. |
| Primes two and three | Two is handled by the integral model and its separate cube-class argument. Three is handled by the full nine-class local table and strict mod-27 lifting. No good-reduction shortcut is used at three. |
| Prime-to-three torsion or index | Both disappear or become units in three-adic completion. They cannot be omitted from a full BSD regulator or torsion factor; the added background application must use the external theorem's full normalizations. |
| Alleged higher/divisible Sha | Excluded by the nondegenerate full-three pairing argument above, rather than by an assumed global finiteness theorem. |

## Nearest primary proofs and exact comparison

### Koymans and Smith

Primary file: `tmp/p05_sources/koymans_smith_v1.pdf`, 52 pages, SHA-256 `daff4e64033ad83023a1071d3be034b8ee8d1b7c1ce201af39c4fcbed2c0aec0`; URL https://arxiv.org/pdf/2405.09311v1. The title page is dated 16 May 2024. I read §4.1, pp.28–29, and the full statement and proof of Proposition 4.1, pp.30–31.

| Source step | Target use and check |
|---|---|
| Equations (4.1)–(4.4), pp.28–29 | They identify the twist, the two coefficient lines, the extension cocycle, and the comparison preserving the underlying abelian sequence. Both target directions are obtained by d=16 and d=−432. |
| Coefficient isomorphism (4.8), p.30 | It is fixed using the Weil pairing, independently of n. This supports one common scalar per direction, not an entry-dependent or place-dependent sign. |
| Local embeddings and paired point lifts, p.31 | The target uses the same mechanism at old primes and a simultaneous vanishing condition at all new primes. It does not claim that the stated one-prime replacement proposition directly covers a product of six primes. |
| Difference of the two primitive terms, p.31 | The target proves its own product comparison and explains cancellation of a possibly ramified common primitive. This is a legitimate adaptation with the hypotheses needed for it written into Proposition 6.1. |

I found no fault in the nearest source proof as used. In particular, the target strengthens the usable comparison from one replaced prime to an arbitrary supported product under simultaneous local-triviality hypotheses; it supplies the comparison instead of citing the narrower source statement as if it already said this.

### Wu and Zhu

Primary file: `tmp/p05_sources/wu_zhu_v1.pdf`, 18 pages, SHA-256 `56368d94dca587cc37b7cf709a218c8db55b4722928653c8dc8126719a006771`; URL https://arxiv.org/pdf/2611.29541v1. I read Theorems A–B, pp.1–2; the descent and primary-group argument, §§3–4, pp.4–6; the sextic, rational rows, and fixed Selmer basis, §5, pp.6–8; and the full governing-field/comparison/realization proofs, §§6–7, pp.8–12.

The source already performs the direct product-twist comparison in the multiplicative direction and normalizes inert Frobenius by the unique central square root in Corollary 6.3. Its removal of auxiliary ramification uses the same tame-inertia character mechanism. The target's supported-inflation lemma formulates that mechanism abstractly and applies it to both coefficient types; its constant-character field and disjointness argument are the material needed for the simultaneous extension. The source's n=0 fixed primes are all inert; the target's reciprocity argument for changes of primitive correctly handles the additional conductor-q characters when fixed split primes occur.

The exact sextic rational rows and the three-by-six matrix are already in the source. The target recomputes them under additional fixed split-prime conditions, which is necessary for the new block but does not make the rows new. The source's full-primary proof also explicitly excludes order nine by nondegeneracy. The target's exact two-sided defect is a broader formulation with both pairings present. I found no invalid step in the nearest source arguments used for these comparisons.

### Çiperiani and Stix

I opened Theorem A(3) on PDF p.2 and read its proof as Proposition 21 on PDF p.18 of the 5 September 2012 author preprint, cited in the paper as the 2013 Compositio article. It assumes positive **algebraic** rank and has no residual irreducibility, good-reduction, or analytic-rank hypothesis. Its duality argument bounds the relaxed-Selmer quotient by the finite index of the closure of a nonzero rational point in E(Q_p). This is the exact background required by Proposition 4.4; using Theorem A(2) instead would have been wrong for these rational-three-torsion curves.

## Independent novelty and current-context search

Searches were performed on 7 December 2026 UTC from the theorem claims rather than copied from the supplied literature notes. The date corresponds to the active audit session. Searches included the following phrases and domain restrictions:

- prescribed / simultaneous Tate–Shafarevich groups in cubic twists;
- marked cubic twists and Koymans–Smith;
- rank-one and rank-two Fermat cubics with prescribed three-primary groups;
- three-isogenies, full primary Sha, and isogenous simultaneous prescriptions;
- arXiv searches for the target title and for the nearest constructions;
- Hexagon searches for cubic twists, Selmer, prescribed groups, and three-primary Sha;
- journal searches for elementary three-descent and cubic-twist Tate–Shafarevich orders;
- current Koymans–Smith work and the OpenAI low-corank converse/BSD sources.

The directly relevant nearest result remains Wu–Zhu (2026). It prevents any claim that the n=0 rank-two prescription or its six-prime count is new. No retrieved work supplied the target's simultaneous prescribed nonzero groups with the same marked constructions. This is a bounded search conclusion, not an absolute priority certificate.

The publisher record for Dąbrowski and Szymaszkiewicz, *Orders of Tate–Shafarevich groups for the cubic twists of X_0(27)*, Banach Center Publications 118 (2019), 125–135, DOI 10.4064/bc118-8, concerns computations and proposed distributions of analytic orders rather than the present exact prescribed positive-rank families. The opened Hexagon 2611.01209v1, *Exact Selmer dimensions and signed averages in two elliptic families* (28 November 2026), concerns full two-Selmer dimensions and parity averages and does not duplicate this prescription. Koymans–Smith's current *Tamagawa ratios and unbounded Selmer moments*, arXiv:2606.31649, studies boundedness/unboundedness of Selmer moments and does not state the target's exact marked-family theorem.

Primary metadata and source URLs were opened for the nearest works. Search mirrors and aggregate pages were used only to discover primary links; no technical conclusion in this report rests on their paraphrases.

### Autumn low-corank results: application and audit limit

Two exact primary files were retrieved and opened:

| Work | Primary URL and identity | Pages read for this decision |
|---|---|---|
| OpenAI, *The Selmer converse for elliptic curves at every prime*, 7 October 2026 | https://raw.githubusercontent.com/openai/math/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/main.pdf ; 869,458 bytes; 82 pages; SHA-256 `bdb2f21b345a4f0fc9943a4e39bee27fedae5cf1e6842c40b3a77bd528ddea01` | Statement p.3, architecture and arithmetic reduction pp.4–8, final extraction/assembly pp.67–69. |
| OpenAI, *Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank*, 7 October 2026 | https://raw.githubusercontent.com/openai/math/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf ; 874,353 bytes; 94 pages; SHA-256 `64b46603e174462e5bb32d242852eb7f0afe6e519f26534e42fd3f178a16b885` | Statement and normalizations p.3; inputs pp.7–8; arithmetic assembly and CM scope pp.90–92. |

The first Theorem 1.1 gives analytic rank and finiteness of the whole Sha from full p-power Selmer corank zero or one, with no restriction excluding additive reduction, complex multiplication, or rational isogenies. The second Theorem 1.1 gives the full leading-term formula under the same low-corank condition at any one prime. For either curve in Theorem A, the full Kummer sequence and the finite three-primary Sha already proved here give Selmer corank one. Thus both formal applications are valid. They add no hypothesis to A–C and are not needed to prove them.

The source proofs themselves are **not independently re-proved in this audit**. The converse uses separate unrestricted two-converse and analytic twist-density inputs, then its internal cohomological length bound, cusp congruence over the full Artin ring, and extension extraction. The exact BSD paper also uses a separate two-primary formula and its own integral comparisons. No invalid step was found in the portions read. The current public formalization catalogue was checked for Selmer/BSD/Goldfeld entries and had none; this is not a claim that no formalization can exist elsewhere. The catalogue SHA-256 was `bcea6b61864a0baccc12f38421a0ea61746c7041c0142a6414e0e382e72caaf6`.

The attachment `RH_AND_AFTER/consequences/2611.00998/selmer.tex` was also inspected at root's request. It treats strict cohomology of Q_l/Z_l(−e), cyclotomic class groups and K_{2e}(Z), and does not certify either elliptic-curve theorem. The new background application must therefore cite the two primary preprints directly. It is not an implication of the RH material in the attachment. Root's decision to carry the stated external results with this exact audit limit is recorded here; the formal deduction from their hypotheses was separately checked.

## Release conditions

The nonediting initial review is complete. Before final release I must inspect the revised source or exact diff, verify every response above, and confirm that no mathematical strengthening has been silently inserted. The root's arithmetic output and false controls, the citation worker's complete locator record, the isolated re-proof reconciliation, the clean three-pass build, and the all-page visual inspection must also be present. The final source hash, PDF hash, and release verdict will be appended after that review.

## First revised-source review, 00:29 UTC

I read the complete initial revision diff requested by root at SHA-256 `45121574db937e6a9aee0fd77a5992c35795d3b355efaf1d54b25176a6e21961`, then the refined abstract and opening observed at source SHA-256 `e9f62fdf5dbbd129f83d256934a76e49e6a7545aca8f19705d832394414bb5bb`. A direct extraction comparison confirms that **all 16 proof environments and all three main-theorem environments are byte-for-byte identical to the initially checked source**. There are exactly 16 added proof-idea paragraphs. The new external theorem application was checked separately as recorded above. The receipt is `records/p05_referee_delta1.json`.

The expanded classical credits were independently checked in the newly added primary PDFs: Elkies–Rogers v1, SHA-256 `7bec1b52e43f0aaed1bee34e777438d663c6835d426b8e0dd155a7233172a57f`, §3 p.5; Cohen–Pazuki v3, SHA-256 `133950c3b80f1a591018383369fca75d67a7fb675923742419bdca2788eba12e`, Definition 1.3 p.4 and Theorem 3.1 with proof pp.7–8. For the latter the target is obtained with the source parameters a=0, b=4D, u=t, replacing Y by −V and multiplying by −t. This yields exactly `V^3−t^2 U^3−8DtW^3`, with the same rational map and Kummer class. The harmless source typo R05-08 is recorded above rather than silently treating that displayed equality as correct.

I inspected `code/E_SO_SELMER/clean_reruns.json` and all four expected-output files. Each delivered program ran in a separate initially one-file directory with exit code zero, empty stderr, and exact agreement with its first run. The records cover the 81 local cube-class pairs, 48,925 reduced parameters, 97,850 rational Kummer membership checks, 98 admissible empty-block tuples, symbolic isogeny/torsor identities, the rank-two row calculations, and finite governing-group controls. The Method note should describe the height-200 classes as the **torsion and marked Kummer classes**, not two distinct marked points. Root was notified of this wording precision.

**Delta conclusion:** the substantive editorial and credit findings are met. The algebraic results A–C remain unchanged and checked. Final approval awaits the isolated reconstruction's completion/reconciliation, final citation receipt, and the final build and page inspection. Provisional completion language in the title footnote and Method note must only remain if those checks actually finish.

## Final-candidate visual and targeted delta review, 00:39–00:40 UTC

I verified candidate source SHA-256 `6367e37903e773aa7556af3ba3c6aaf88fc6ebd0c6196105b8e1d62725708c19` and its 24-page PDF SHA-256 `163a869f5e1d7f9df8d55602208a7a728b4865411f8949e2515775aac2e89c74`. I actually viewed each PDF page 13–24 individually. No clipped or overlapping content, missing mathematical glyphs, or unreadable formula/reference breaks were found. Page-specific observations and rendered-page hashes are in `records/p05_referee_visual_review.json`. Root separately viewed pages 1–12; I do not attribute those visual checks to myself.

The added Cohen–Pazuki footnote accurately identifies the missing outer square and preserves the source theorem. The Method note correctly distinguishes finite controls from global arguments and identifies the October consequences as external theorem applications whose complete proofs were not re-proved in this audit. I read the revised clean rerun receipt: `check_from_definitions.py` SHA-256 `d91c3f9d982cf15c58e88ea14f54bbb2f1856d9a26e47c5db7ab530b398d54b0` reran at 00:35 UTC in an initially one-file directory with zero exit, empty stderr, and exact output match, now including the positive-b, nonexceptional CP control (incorrect expression −1; corrected y²=4). The other three delivered clean reruns remain unchanged and passing.

Root found one overview wording error during its page review: a rank-one local matrix **imposes exactly one relation on** the three moving coordinates; it does not “remove exactly one relation from” them. I checked and endorsed this correction. It changes no mathematical assertion or proof.

### Audit erratum: Koymans–Smith representation dates

The initial referee characterization “definite version-date error” was too broad. My inspected v1 PDF has the 16 May 2024 title-page date, but the original manuscript linked the v1 HTML representation. The frozen independent worker observed that HTML displaying 24 August 2026, and the source worker independently confirmed it after root reported the discrepancy. The defensible resolution is to pin the actually checked PDF and state its date while recording the conflicting representation. It is not defensible to accuse the original HTML-linked bibliography of inventing a date. R05-01 and the opening conclusion have been corrected accordingly; this erratum preserves the history of the audit correction.

**Scoped conclusion at this stage:** mathematics, editorial revisions, and visual pages 13–24 pass. Final release is still contingent on the targeted final diff, root’s complete build/pages receipt, and authorized comparison with the frozen independent reconstruction.

## Authorized comparison with the frozen independent reconstruction

After the root explicitly authorized comparison, I read the entire frozen `records/p05_fresh_independent.md`: 55,553 bytes, 577 lines, SHA-256 `9951a2beaf8e6c5a31d738be24899b43725186ca1d6f98620c472920f56d34e3`, frozen at 00:36:01 UTC. This includes all proof sections, the complete source-exposure disclosure, the computational scope, and the limitations. Before authorization I neither opened this file nor sent its worker target-proof information. The frozen file was not modified.

| Frozen section | Claim compared | Result |
|---|---|---|
| 1–2 | Local models, both embedded Selmer matrices, D=1 | Equivalent. The frozen reconstruction uses delta=[y+4D], inverse to the target delta=[y−4D]; the global and local kernels are unchanged. Its direct local-three valuation proof independently recovers the same four cases. |
| 3 | Paired defect and full-primary conclusion | Equivalent. Its adjoint-annihilator proof retains divisible summands explicitly; its order-nine contradiction follows from both restricted isogeny images being zero. The target instead uses nondegeneracy on full three-torsion. Both exclude all higher and divisible primary parts without assuming finiteness. |
| 4 | Supported primitives, full groups, disjointness, extra radicals | Equivalent. The frozen proof cancels finitely many auxiliary inertia characters directly; the target first proves supported inflation. Both establish the actual full groups and abelianizations, including the empty blocks. |
| 5 | Product-twist comparison and fixed common scalar | Equivalent with one exposition clarification: the arbitrary common primitive need not be unramified. The target explicitly cancels it, leaving the supported primitive difference. The frozen phrase “all data are unramified” must be understood for that difference. Both use a single scalar per direction and the same zero-vector inert conjugacy representative. |
| 6 | Rank-one rows, point, rank, full groups | Equivalent after the global Kummer inversion. Frozen rational rows (1,1,1),(1,0,2) span the same moving kernel as the target torsion and point rows. |
| 7 | Rank-two rows, points, pairing ranks | Equivalent. Frozen first local row (0,2,1,1,2,0) plus twice the all-one row is target (2,1,0,0,1,2). The second row and sum row agree. Frozen point rows invert to the target raw point classes; subtracting the torsion row gives exactly the target normalized rows. |
| 8 | Completed bases and full local images | Equivalent. The explicit local formal parameter proves three-adic saturation. Target Proposition 8.1 additionally displays the precise logarithm-ratio kernel generators beyond the main input assertion of free rank one. |
| 9 | Diagonal and norm torsors | Equivalent underlying curves and complete primary enumeration. The frozen discussion allows one global inverse convention; the target fixes sigma and computes both the conjugated coordinate-map sign and the opposite point-cocycle sign, resolving the exact label. |
| 10 | Absolute continuous cohomology | Valid alternative proof. The frozen argument localizes compatible division chains and annihilates the finite local groups using open rational-point closure at three. The target invokes the precisely applicable positive-algebraic-rank Ciperiani–Stix theorem. |
| 11 | Frobenius compatibility and counts | Equivalent hypotheses and exponents. The frozen degree-two rational-function argument gives fiber bound two for the rank-two parameter; the target uses the valid weaker bound four. Either bound proves the same asymptotic lower bound. |
| 12–14 | Computations, imports, exposure disclosure | Frozen scope and isolation are explicit. Its checks are independently generated and do not claim a computed nontrivial governing field or numeric Cassels–Tate matrix. Imported duality/prime theorems are identified. The discrepancy in KS HTML/PDF dates properly surfaced here and has led to an audit erratum. |

Two precise normalizations explain the apparent row differences. The frozen first rank-two local row `(0,2,1,1,2,0)`, plus twice the all-one row, is `(2,1,0,0,1,2)`, exactly the target row. Its raw point rows are `(1,2,1,0,2,0)` and `(2,0,0,1,1,2)` for the inverse Kummer convention. Negating each and subtracting the all-one torsion row gives `(1,0,1,2,0,2)` and `(0,2,2,1,1,0)`, exactly the target normalized rows. Thus there is no sign, residue-character, or own-conductor discrepancy.

The frozen local norm-cubic argument and target coordinate map differ by the allowed global inverse convention, but the target goes further and pins the point-cocycle sign for the stipulated sigma. The frozen phrase about unramified data outside the moving and fixed places is terse: the correct comparison only requires the **difference** of primitives to be supported, since the common arbitrary primitive cancels. I have independently checked that cancellation in the target; no change to the target proof is needed. These are explicit reconciliation points, not post hoc alterations of the frozen reconstruction.

**Reconstruction comparison: PASS.** The independently reconstructed A–C and their consequences agree with the checked target after the stated elementary normalizations. No missing hypothesis or mathematical contradiction was found. The detailed machine-readable receipt is `records/p05_referee_reconciliation.json`.

## Exact final release review

**Verdict: PASS — the final source and PDF are approved by this nonediting whole-paper referee.**

| Artifact | Exact identity |
|---|---|
| Final TeX | 89,991 bytes; SHA-256 `211671d591fca84300b49c830256787c70e286dec3ce272ac6c291aed1dab1a1` |
| Final PDF | 518,523 bytes; 24 pages; SHA-256 `65eef357895636c40f9c54b079ffd6ae52cb4a623ca1714d979af0b6af9639bc` |
| Immutable independent reconstruction | 55,553 bytes; SHA-256 `9951a2beaf8e6c5a31d738be24899b43725186ca1d6f98620c472920f56d34e3`; full authorized comparison passed |

I rechecked all 19 theorem-style statement environments and all 16 proof environments against the initially fully reviewed source: **every one remains byte-for-byte identical**. The final targeted edits correctly say that the local row imposes one relation, pin the Koymans–Smith citation to the inspected PDF, and describe that action accurately in the Method note. The code controls, full reconstruction, source audit and external-consequence scope now support the completion claims.

I actually viewed final pages **6, 23 and 24**. They have no clipping, overlap, missing mathematical glyphs, or unreadable breaks. For every assigned page **13–22**, I independently rendered the final PDF at the same scale as my previously viewed candidate and compared raw RGB pixels against that candidate image: all ten pages are exactly identical. The root's final render manifest independently identifies only pages 6, 23 and 24 as changed; I verified every listed image hash. Thus every final page 13–24 is covered by either actual final viewing or an exact pixel match to the actually viewed page. Root separately owns the complete combined 1–24-page visual signoff.

The final build receipt matches these exact source/PDF hashes, reports three successful passes, no undefined/rerun warnings, and zero overfull boxes. I read the final source-worker addendum and its explicit Koymans–Smith representation erratum: the relevant HTML and PDF proof loci agree in mathematical scope, and the incoming HTML date was supported. The revised bibliography now consistently cites the inspected PDF.

| Remaining issue category | Unresolved count |
|---|---:|
| Target mathematics | 0 |
| Credit and citations | 0 |
| Presentation | 0 |
| Computational-scope claims | 0 |
| Referee release conditions | 0 |

The external Cohen–Pazuki printed equality remains an external typo, explicitly corrected in the target footnote and tested by a concrete control; it is not an unresolved target error. The two October preprints remain explicitly cited outside inputs for additional analytic consequences, not inputs to A–C; their complete proofs were not independently re-proved here. Nothing in this approval asserts human review or machine-checked formal verification. Root retains responsibility for administrative promotion and the final deliverable archive.

The machine-readable exact release receipt is `records/p05_referee_final_release.json`.
