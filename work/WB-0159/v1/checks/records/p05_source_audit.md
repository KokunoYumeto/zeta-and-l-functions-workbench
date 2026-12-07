# Paper 05: source, citation, and priority audit

## Scope and outcome

This record audits the original 1,821-line paper05 manuscript, SHA-256 e48669de12b47ce843d0fde97a4987b011ba364b2d64187ff5c0f2843e94f16b. It inventories **19 citation commands using eight bibliography keys**. Each cited primary statement and its nearest relevant proof was inspected. Exact source files, page lists, access limitations, and hashes are preserved in the accompanying JSON; the occurrence-level inventory is also available as TSV.

**No cited mathematical scope failure was found.** One bibliography entry needs an explicit HTML/PDF representation pin, one publication reference was out of date, and two attribution refinements are warranted. The earlier unqualified criticism of the incoming Koymans–Smith date is withdrawn in the explicit erratum below. The additive governing block and simultaneous prescriptions remain identifiable extensions of the inspected predecessors. The searches support that bounded comparison; they do not prove an absolute priority claim.

This record distinguishes personally inspected primary texts, independently reproduced source-worker checks, and root/referee workers’ separately reported computations. No manuscript or global-ledger changes were made by this worker. No isolated fresh-proof records were read.

The two autumn OpenAI sources, Elkies–Rogers, Cohen–Pazuki, and Venkat are supplementary to the original eight-key inventory. Root is integrating selected new citations. Their eventual occurrence positions must be reconciled against the revised manuscript rather than silently added to the original line map.

## Corrections and credit decisions

| ID | Location | Finding and action |
|---|---|---|
| P05-SRC-001, superseded by P05-SRC-ERRATUM-001 | KS2024 bibliography | PDF v1 displays **16 May 2024**, while the actually linked HTML v1 displays **24 August 2026**. Both identify submission on 15 May 2024. The incoming date matched its link; the earlier unqualified criticism was overbroad. Pin the outgoing URL to the inspected PDF and identify its title-page date. |
| P05-SRC-002 | FT2025 bibliography | Published online **26 November 2026**, assigned to *Mathematika*, **73**(1), e70142 (2027), DOI **10.1112/mtk.70142**. The cited statements and nearest proof match. Refresh the reference and retain the inspected arXiv v3 in a version note. |
| P05-SRC-003 | Classical matrices and diagonal torsors | Elkies–Rogers §3 already states both matrix nullspaces. Cohen–Pazuki supplies the Kummer and diagonal-cubic formulas. Add direct citations. |
| P05-SRC-004 | Rank-two introduction and \(n=0\) comparison | Wu–Zhu B gives the rational mod-3 Kummer basis and zero opposite Selmer group. The \(n=0\) completed bases follow immediately. Credit this consequence along with the prior rank, primary-group, and counting results. |
| P05-SRC-005 | Method paragraph, height-200 history | The original executable/log were not recovered. Root has independently reproduced the entire 48,925-parameter calculation in a new self-contained program. Distinguish the old evidence limit from the new successful computation. |
| P05-SRC-006 | Norm-equation algorithm | Optional precision: van Beek–Fisher bounds iterations by \(O((\log B)^2)\); factoring cost is separate. Its theorem is not a polynomial bit-complexity bound. |
| P05-SRC-007 | Cohen–Pazuki v3, proof of Theorem 3.1 | The referee identified a harmless missing square in a printed numerator on PDF p. 8. The corrected identity and the manuscript’s independently checked model are valid. This is a source typo, not a required manuscript correction. |

## Exact source locators and scope

“PDF page” means the one-based page number of the retained file. Where printed and PDF pagination differ, both are supplied.

| Source | Inspected locator and nearest proof | Exact scope relevant here |
|---|---|---|
| [Koymans & Smith, 2024, v1](https://arxiv.org/pdf/2405.09311v1) | Definition 2.2, p. 7; §4.1, pp. 28–29; Proposition 4.1 and full proof, pp. 30–31. | The printed proposition compares single-prime replacements \(mp^e,mq^e\), \(e=1,2\), subject to \(p/q\) being an old-place local cube. Its cochain method supports the separately proved product comparison. Section 4.1 supplies the full-torsion extension character; both coefficient choices \(16,-432\) apply. |
| [Frei & Tinková, arXiv v3](https://arxiv.org/pdf/2408.17441v3); [published article](https://doi.org/10.1112/mtk.70142) | arXiv: Theorem 1.4, pp. 4–5; Corollary 1.6, p. 5; §10.1–10.3, p. 49. Journal PDF: statements pp. 6–7; nearest proof pp. 66–67. | The Artin theorem is unconditional. It concerns fixed Galois fields/classes, finite-complexity affine forms, and convex regions. Positivity requires local avoidance and compatible actions on maximal abelian subextensions, without requiring disjointness of all fields. |
| [Wu & Zhu, 2026, v1](https://arxiv.org/pdf/2611.29541v1) | A/B, pp. 1–2; Proposition 3.1 and proof, pp. 4–5; Lemma 6.1, pp. 8–9; Lemma 6.2 and proof, pp. 9–11; Corollary 6.3 and proof, p. 11; proofs B/A, pp. 11–12. | The inert fixed-prime block, direct product comparison, normalized inert Frobenius coordinate, rank-two family, and one nonzero primary group are prior. The proof of A gives zero companion primary group. The target adds fixed split primes and the additive block. |
| [Çiperiani & Stix, author preprint](https://www.math.uni-frankfurt.de/~stix/research/preprints/CIPERIANI_STIX-bashmakoDivSha20120905.pdf) | Theorem A(3), p. 2; actual proof, Proposition 21, p. 18. | Positive **algebraic** rank over \(\mathbb Q\) suffices for equality of maximal divisible subgroups of absolute \(H^1\) and \(\Sha\). No analytic-rank, residual-representation, reduction, or finiteness hypothesis is imposed in this part. The Tate-module equality follows from the divisible subgroup containing a compatible division chain. |
| [Milne, *Arithmetic Duality Theorems*, 2nd ed.](https://www.jmilne.org/math/Books/ADTnot.pdf) | I.2.3 is **Corollary 2.3**, printed p. 28/PDF 36, with proof. I.3.4 is **Corollary 3.4**, printed p. 43/PDF 51; proof printed p. 44/PDF 52. I.3.5 is **Remark 3.5**, on the latter page. Underlying Theorem 3.2 and proof: printed pp. 41–43/PDF 49–51. | Finite-module local duality and its compatibility with abelian-variety duality give exact-annihilator Kummer images for dual isogenies. The characteristic-zero result applies at \(\mathbb Q_3\). |
| [Milne, *Class Field Theory*, v4.03](https://www.jmilne.org/math/CourseNotes/CFT.pdf) | VIII.4.2, printed p. 241/PDF 250, with proof; cyclic-norm Example 4.4 on the same page. | The Brauer injection kills a locally trivial obstruction after restriction to \(\mathbb Q(\zeta_3)\). Corestriction multiplies by 2, injective on the relevant 3-torsion. Version and date match: 6 August 2020. |
| [Stewart & Top, 1995](https://www.math.rug.nl/~top/StewartTop.pdf) | All six scanned pages in §9, printed pp. 960–965/PDF 18–23, visually inspected. Sextic and maps: printed pp. 961–962. Theorem 7 and proof: printed p. 965. | The classical sextic gives generic rank two and a quantitative family of rank **at least** two. It does not prescribe exact rank, primary groups, or marked completions. |
| [van Beek & Fisher, author preprint v1](https://arxiv.org/pdf/1711.02432v1) | Introduction p. 2/Eq. (2); Lemma 1.1 and proof p. 5; Definition 1.2 p. 6; local-symbol proof p. 7; Theorem 2.8 and proof p. 14; Theorem 2.11 and proof pp. 16–17; Algorithm 3.6/Theorem 3.7 and proof p. 20; Remark 3.8 p. 21. | Both non-split module cases apply for cube-free \(D>1\). Full-Selmer image equals the appropriate pairing radical without assuming finite \(\Sha\). The introductory radical identity and Definition 1.2 cite general pairing theory rather than providing a complete new proof at those introductory loci. |

All eight downloaded files were reopened and their page counts and SHA-256 values checked after the shared disk became full. None was truncated. Stewart–Top’s temporary images were removed only after inspection; its PDF remains intact.

### Frei–Tinková application checks

The rank-one application uses three fixed nonproportional forms; the rank-two application uses six. Both CRT changes fix a lattice independently of the size parameter. The positive region has the required two-dimensional volume. Local avoidance and the specified residues meet the corollary’s hypotheses. At the auxiliary split conductors, the specified signs have trivial cubic Artin action where required. The target checks the remaining maximal-abelian actions explicitly. These conditions give a positive singular series. Removing prime powers and logarithmic weights yields \(B^2/(\log B)^3\) and \(B^2/(\log B)^6\).

The separate primitive-root theorem assumes Hooley RH. That is not the Artin theorem used here; autumn RH inputs are unnecessary for these applications.

The raw publisher PDF download returned HTTP 403. The publisher PDF/text retrieval nevertheless exposed the actual statements and nearest proof, which were read and matched against arXiv v3. A byte hash of the arXiv file is retained; no byte hash is claimed for the unavailable raw publisher file.

## Novelty and neighboring work

| Claimed component | Evidence-based classification |
|---|---|
| Both embedded descent matrices and local condition at three | Classical explicit descent. Elkies–Rogers §3, PDF p. 5, gives both nullspaces; Cohen–Pazuki v3 supplies the Kummer/cubic formulas. Explicit conventions are useful but do not constitute a new general descent theorem. |
| Paired defect and full-primary exponent criterion | An explicit two-sided use of standard Selmer/radical exactness and Cassels–Tate bilinearity. Wu–Zhu already uses the one-block nondegenerate argument. Avoid claiming a new duality theorem. |
| Rank-one simultaneous prescriptions and marked basis | No inspected prior primary statement matches the entire combination. The governing machinery and prime-values input must be credited separately. This is a bounded comparison. |
| Rank-two \(n=0\) prescription | Prior Wu–Zhu A/B, including both primary groups and the quantitative order. The completed bases follow from B’s rational Kummer classes. |
| Rank-two fixed split primes, additive block, both primary groups nonzero | Not present in the inspected Wu–Zhu statements. This is the substantive additional construction, together with the exact marked local images. |
| Absolute \(T_3H^1\) and rational completion | An application of Çiperiani–Stix A(3) plus the inverse-limit Kummer sequence, correctly credited. |
| Identified diagonal and norm torsors | Classical equations now identifying the classes in the newly prescribed families. Cohen–Pazuki Theorem 3.1 directly precedes the diagonal model. |

### Supplementary classical sources

[Elkies and Rogers (2004)](https://arxiv.org/pdf/math/0403116), *Elliptic curves \(x^3+y^3=k\) of high rank*, §3, PDF p. 5, states the cubic-residue matrix, both nullspaces, and the rank bound. It explicitly attributes the descent to Selmer. Models and isogenies in preceding pages were also inspected.

[Cohen and Pazuki (2015, arXiv v3)](https://arxiv.org/pdf/0903.4963v3), *Elementary 3-descent with a 3-isogeny*, Definition 1.3, p. 4, and Theorem 3.1 with proof, pp. 7–9, give the Kummer map and diagonal cubic. Theorem 4.1 and proof, pp. 9–11, cover the other cubic models. Lemma 5.9, pp. 20–21, contains mod-9 tests but has no separately displayed proof at that locus. The target supplies its own local argument. The **inspected version is dated 30 June 2015**; its original 2009 publication date is a separate bibliographic fact.

The referee identified, and this source worker also visually confirmed, a missing square in the proof of Cohen–Pazuki Theorem 3.1 on p. 8: the numerator following
\[
(uX^3+u^{-1}Y^3)^2-4X^3Y^3
\]
must be \((uX^3-u^{-1}Y^3)^2\), not the unsquared expression printed there. This is a typographical defect in that displayed equality. The theorem and the target model remain correct; the target's independent polynomial identity uses the square.

### Current neighboring work

[Venkat (2026, December 5)](https://hexagonmath.org/pdf/2612.00600v1), *Primitive Divisors and Multiple Representations on Fermat Cubic Twists*, concerns primitive divisors, integral cube representations, and high-rank square-free families. The abstract is on p. 1; Theorem 2.1, p. 2, gives the numerator statement. Section 6, especially p. 10, expressly distinguishes Wu–Zhu’s rational rank and primary-group construction from integral points with a specified denominator. This supports a scope comparison only; its unrelated full proofs were not re-audited here.

Hexagon 2611.01209, *Exact Selmer dimensions and signed averages in two elliptic families*, was also screened. Its two-Selmer/parity and trace-zero subjects do not supply a competing simultaneous marked three-primary prescription. Search terms included variant spellings of Tate–Shafarevich, cubic twists, Fermat cubic, prescribed primary groups, governing pairings, rank one, rank two, simultaneous prescriptions, and marked completions. Official author pages, journal metadata, arXiv, and Hexagon were considered. The exact query log is retained in the JSON record.

## Autumn external-background addendum

Root authorized these as **unnumbered applications after Theorem A**, not inputs to A–C. Both primary title pages name **OpenAI** and are dated **7 October 2026**.

| Source | Exact inspection | Scope and application |
|---|---|---|
| [*The Selmer converse for elliptic curves at every prime*](https://raw.githubusercontent.com/openai/math/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/main.pdf) | Theorem 1.1, p. 3; final contradiction and completion in §9.5, pp. 67–68. | Full \(p^\infty\)-Selmer corank zero or one, for any curve over \(\mathbb Q\) and any prime, gives the corresponding algebraic and analytic ranks and finiteness of the entire \(\Sha\). No extra CM, reduction, torsion, isogeny, or residual-representation restrictions. |
| [*Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank*](https://raw.githubusercontent.com/openai/math/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf) | Theorem 1.1 and normalizations, p. 3; final proof, p. 92. | The same low-corank hypothesis gives the full leading-term formula with every prime factor. Its period uses a minimal Néron differential and all real components. Its regulator belongs to the **full integral Mordell–Weil lattice**. |

For the rank-one families, finite three-primary \(\Sha\) and rank one imply full \(3^\infty\)-Selmer corank one by Kummer exactness. Thus the stated hypotheses apply. A marked \(\mathbb Z_3\)-basis proves that its integral subgroup index is prime to 3, not that the index is one. A marked point's height therefore cannot replace the full regulator without a separate index calculation.

This worker and the referee checked the exact statements and application. The final proof-completion passages were read. **The complete upstream proofs and their dependencies were not freshly re-audited in this source task.** The references remain external preprints, with that audit scope preserved. Neither source asserts the new simultaneous prescription or marked local-image construction.

## Historical computation provenance

The count is correct: there are **48,925** pairs \((a,b)\) with \(1\leq b\leq200\), \(-200\leq a\leq200\), \(\gcd(a,b)=1\), \(a\ne0\), and \(a\ne b\). This worker independently recomputed that cardinality.

The attached notes supplied the 98-tuple program, but no original program or full log for the height-200 matrix enumeration. The public workbench tree was inspected through the GitHub API: tree SHA e7dc49b844dc33437534d7e49a4c581c6657a75d, 762 entries, not truncated. The Selmer-named files under work/WB-0018/v0.1, together with NOTE.md and CHECK_EVENTS.tsv, concern selected cases and a lambda-30 calculation. They did not recover the old exhaustive run. The separate permanent-index tree contained 116 entries and no current E_SO_SELMER record. Raw evidence is retained in tmp/p05_sources/workbench_history_search.json.

**Subsequent independent reproduction by root:** a newly written check_height200.py evaluates both matrices on all 48,925 reduced parameters, producing 11,538 distinct cube-free \(D\) and checking 97,850 rational Kummer classes. Root reports that the known \(D=1\) and \(D=6\) cases match, the exact 81 local cube-class pairs and all 98 attached tuples pass, and the negative controls reject. These calculations are owned by the computation records, not re-executed by this source worker.

The remaining limit is historical provenance. It is no longer accurate to describe the full mathematical computation as unreproduced. It is also inaccurate to say that the original executable was recovered.

## Ready-to-use bibliography and credit text

These are proposed text replacements for root review; this worker did not edit the manuscript.

### Pin the Koymans–Smith PDF representation

~~~tex
\newblock URL \url{https://arxiv.org/pdf/2405.09311v1}.
\newblock arXiv version 1, submitted 15 May 2024; the cited PDF
  title page is dated 16 May 2024. Definition 2.2,
  Sections 4.1 and 4.3, Proposition 4.1.
~~~

### Refresh Frei–Tinková

The internal key can remain FT2025; the displayed year should reflect the chosen published reference, with the early-online date explicit.

~~~tex
\bibitem[Frei and Tinkov\'a(2027)]{FT2025}
Christopher Frei and Magdal\'ena Tinkov\'a.
\newblock Linear constellations in primes with arithmetic restrictions.
\newblock \emph{Mathematika}, 73\penalty0(1):\penalty0 e70142, 2027.
\newblock \doi{10.1112/mtk.70142}.
\newblock Published online 26 November 2026. With an appendix by
  Christopher Frei, Joachim K\"onig, and Magdal\'ena Tinkov\'a.
\newblock Theorem 1.4 and Corollary 1.6 agree with
  arXiv:2408.17441v3, 5 November 2025.
~~~

### Add direct classical descent references

~~~tex
\bibitem[Elkies and Rogers(2004)]{ER2004}
Noam~D. Elkies and Nicholas~F. Rogers.
\newblock Elliptic curves {$x^3+y^3=k$} of high rank.
\newblock In Duncan Buell, editor, \emph{Algorithmic Number Theory},
  volume 3076 of \emph{Lecture Notes in Computer Science},
  pages 184--193. Springer, 2004.
\newblock \doi{10.1007/978-3-540-24847-7_13}.
\newblock URL \url{https://arxiv.org/pdf/math/0403116}.
\newblock The matrix formulas are in Section 3, p. 5 of the preprint.

\bibitem[Cohen and Pazuki(2015)]{CP2015}
Henri Cohen and Fabien Pazuki.
\newblock Elementary {$3$}-descent with a {$3$}-isogeny.
\newblock arXiv:0903.4963v3, 30 June 2015.
\newblock URL \url{https://arxiv.org/pdf/0903.4963v3}.
\newblock Originally published in \emph{Acta Arithmetica},
  140(4):369--404, 2009; \doi{10.4064/aa140-4-6}.
\newblock All locators refer to the inspected 2015 version:
  Definition 1.3 and Theorem 3.1.
~~~

Suggested accompanying credit:

~~~tex
The matrix description is the classical cubic-isogeny descent of Selmer
in the explicit form of \citet[Section~3]{ER2004}; the Kummer and
diagonal-cubic formulas also appear in
\citet[Definition~1.3 and Theorem~3.1]{CP2015}.
Here the embeddings, the local condition at three and the two-sided
paired defect are kept explicit.
~~~

### Sharpen the Wu–Zhu boundary

~~~tex
For $n=0$, the rank-two family, its full three-primary groups and its
quantitative count are those of \citet[Theorems~A and~B]{WuZhu2026}.
Their rational Kummer basis also gives the completed bases in this case.
We add fixed split primes, prescribe both primary groups simultaneously,
and determine the exact marked local images.
~~~

### Cite the autumn background accurately

~~~tex
\bibitem[OpenAI(2026a)]{OpenAIConverse2026}
OpenAI.
\newblock The Selmer converse for elliptic curves at every prime.
\newblock Preprint, 7 October 2026.
\newblock URL
  \url{https://raw.githubusercontent.com/openai/math/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/main.pdf}.
\newblock Theorem 1.1, p. 3.

\bibitem[OpenAI(2026b)]{OpenAIBSD2026}
OpenAI.
\newblock Exact Birch--Swinnerton-Dyer Formula from Low Selmer Corank.
\newblock Preprint, 7 October 2026.
\newblock URL
  \url{https://raw.githubusercontent.com/openai/math/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf}.
\newblock Theorem 1.1 and normalization conventions, p. 3.
~~~

For van Beek–Fisher, adding DOI 10.4064/aa171108-11-4 and pinning the URL to 1711.02432v1 would make the existing locators more durable.


## All original citation occurrences

These line numbers refer only to the original hash stated above.

| ID | Original line | Key | Claim and checked locator | Result |
|---|---:|---|---|---|
| C01 | 72 | WuZhu2026 | Prior n=0 rank-two prescription; A/B, pp. 1–2, proofs pp. 11–12. | Pass; credit the completion consequence. |
| C02 | 75 | KS2024 | Governing method; §4.1, pp. 28–29; Proposition 4.1, pp. 30–31. | Pass. |
| C03 | 77 | FT2025 | Unconditional Artin-constrained primes; Theorem 1.4/Corollary 1.6 and §10. | Pass; publication update. |
| C04 | 589 | Milne2006 | Exact local annihilators; I.2.3, I.3.4–3.5 and underlying Theorem 3.2. | Pass, including residue characteristic 3. |
| C05 | 650 | VBF2018 | Isogeny index formula; introduction, p. 2. | Pass. |
| C06 | 671 | VBF2018 | Full-three lifts/local symbols; Lemma 1.1, Definition 1.2, Theorems 2.8/2.11. | Pass; module hypotheses match. |
| C07 | 681 | MilneCFT2020 | Locally trivial obstruction vanishes; VIII.4.2, printed p. 241. | Pass. |
| C08 | 716 | VBF2018 | Norm algorithm; Algorithm 3.6 and Theorem 3.7, p. 20. | Pass; factoring cost is separate. |
| C09 | 721 | VBF2018 | Full-three image is radical; introductory Eq. (2), p. 2. | Pass; no finiteness assumption. |
| C10 | 796 | CS2013 | Absolute cohomology Tate module; A(3), p. 2; Proposition 21, p. 18. | Pass; algebraic rank is the hypothesis. |
| C11 | 931 | KS2024 | Cochain method for product comparison; Proposition 4.1, pp. 30–31. | Pass as method attribution; original is single-prime replacement. |
| C12 | 933 | WuZhu2026 | Direct multiplicative product block; Lemma 6.2/Corollary 6.3, pp. 9–11. | Pass. |
| C13 | 996 | KS2024 | Both full-torsion characters; §4.1, pp. 28–29. | Pass with d=16 and −432. |
| C14 | 1027 | VBF2018 | Independence of choices; Definition 1.2, p. 6. | Pass; target supplies explicit Brauer argument. |
| C15 | 1028 | KS2024 | Cochain cancellation; Proposition 4.1 proof, pp. 30–31. | Pass. |
| C16 | 1244 | FT2025 | Three-prime count; Theorem 1.4/Corollary 1.6. | Pass, including abelian compatibility. |
| C17 | 1445 | StewartTop1995 | Sextic rank family; §9/Theorem 7, printed pp. 960–965. | Pass; scans visually inspected. |
| C18 | 1448 | WuZhu2026 | Prior rank-two n=0 family; A/B and final proof, p. 12. | Pass; completed bases also follow. |
| C19 | 1674 | FT2025 | Six-prime count; Theorem 1.4/Corollary 1.6. | Pass, including local avoidance. |

## Retained source integrity manifest

These are temporary external-source files. The first eleven are in tmp/p05_sources; the two autumn files are in tmp/p05_referee_sources. Complete URLs, byte sizes, access records, and read-page lists are in the JSON record. No external PDF is embedded in the audit deliverable.

| File | Pages | SHA-256 |
|---|---:|---|
| koymans_smith_v1.pdf | 52 | daff4e64033ad83023a1071d3be034b8ee8d1b7c1ce201af39c4fcbed2c0aec0 |
| frei_tinkova_v3.pdf | 59 | afde08dfdba4d41bdb0f344a47f01009159cb64a61ccb2777f95b05a3e9e1561 |
| wu_zhu_v1.pdf | 18 | 56368d94dca587cc37b7cf709a218c8db55b4722928653c8dc8126719a006771 |
| ciperiani_stix.pdf | 22 | 54bd3013a7219f2f4303847dc5990a1ba9b96c9381a8f832e0a16331aa792099 |
| milne_adt.pdf | 347 | 2c6195ec76a974f3f336c77cb71cc3845b018aad2d43136716b3477a3bc5fb31 |
| milne_cft.pdf | 296 | 50d79af78250a9f1117ad9d337e0b231704a533fc707966ed1bfa52e13d498f5 |
| stewart_top.pdf | 31 | f02cc070db09e8ee7b172f5a4324e64de2b955546362bc2f1f10d0b2fb01a821 |
| van_beek_fisher_v1.pdf | 31 | 35b7158dfccb1f01d1955b807325cd793ea650c70dcacfb9cc97b48eaa7ba767 |
| elkies_rogers.pdf | 10 | 7bec1b52e43f0aaed1bee34e777438d663c6835d426b8e0dd155a7233172a57f |
| cohen_pazuki_v3.pdf | 38 | 133950c3b80f1a591018383369fca75d67a7fb675923742419bdca2788eba12e |
| hexagon_2612_00600.pdf | 12 | 5521a554b4bb7e8aefaa49e7feba9df2f2a552ae84e0f64a3832af4098b98d7a |
| openai_selmer_converse_20261007.pdf | 82 | bdb2f21b345a4f0fc9943a4e39bee27fedae5cf1e6842c40b3a77bd528ddea01 |
| openai_exact_bsd_20261007.pdf | 94 | 64b46603e174462e5bb32d242852eb7f0afe6e519f26534e42fd3f178a16b885 |


## Authorized global integration and revised-source addendum

Root subsequently authorized the global literature append. It is complete in LITERATURE.md, LITERATURE.tsv, and AUDIT_WAITING_PAPERS_20261206_references.bib. The prior bytes were verified as exact prefixes. The consolidation manifest records all before/after hashes and changes.

The revised 1,967-line draft at SHA-256 6367e37903e773aa7556af3ba3c6aaf88fc6ebd0c6196105b8e1d62725708c19 has **25 citation commands and 12 distinct keys**. Its occurrence map is p05_source_audit_revised.tsv. The original 19-row inventory remains intact. The newly cited Wu–Zhu Propositions 5.1 and 5.3, their complete proofs on PDF pp. 7–8, and their hypothesis setup on pp. 6–7 were personally read. They support the rational Kummer classes, independence, fixed-prime basis, and zero opposite Selmer group credited in the revised text.

There are **17 new globally unique selmer-* bibliography keys**: 12 manuscript-used and five audit-only. Milne ADT is an alias of the already recorded work brauer-milne-finite-duality. Global totals are 146 bibliography entries, 145 TSV rows, and 135 normalized works; 121 manuscript-used keys and 25 audit-only keys correspond to 110 cited works and 25 audit-only works.

The five audit-only neighboring records are:

| Primary work | Verified scope |
|---|---|
| Venkat, S. (2026, December 5). *Primitive Divisors and Multiple Representations on Fermat Cubic Twists*. [Hexagon 2612.00600v1](https://hexagonmath.org/pdf/2612.00600v1). | PDF abstract, Theorem 2.1, and §6 scope comparison, as recorded above. |
| Pouly, B. (2026). *Exact Selmer dimensions and signed averages in two elliptic families*. [Hexagon 2611.01209v1](https://hexagonmath.org/2611.01209v1). | Primary abstract and metadata. Header shows 28 November; version history and underlying Zenodo edition show 27 November. Both dates retained. Raw PDF request returned 403. |
| Koymans, P., & Smith, A. (2026, June 30). *Tamagawa ratios and unbounded Selmer moments*. [arXiv 2606.31649v1](https://arxiv.org/abs/2606.31649v1). | Primary abstract and metadata; Selmer averages via Greenberg–Wiles, including a constant-module case. No main-proof audit. |
| Dąbrowski, A., & Szymaszkiewicz, L. (2019). *Orders of Tate–Shafarevich groups for the cubic twists of \(X_0(27)\)*. *Banach Center Publications, 118*, 125–135. [DOI 10.4064/bc118-8](https://doi.org/10.4064/bc118-8). | Primary publisher abstract and metadata; analytic-order computation and distribution observations. No full-paper audit. |
| Graham, P. (contributor). (2026, December 1). *Arbitrarily many independent order-25 classes in Tate–Shafarevich groups of elliptic curves over the rationals*. [Hexagon 2612.00036v1](https://hexagonmath.org/2612.00036v1). | Primary abstract, metadata, and contributor/provenance record; order-25 subgroups in varying curves and quadratic twists. No proof audit or formalization rerun. |

None of these five neighboring full proofs was re-audited, and none supplies a target proof premise. The three neighbors sent by the referee were independently opened by this source worker before integration. The exact metadata and audit roles are retained in p05_literature_consolidation.json.


## Audit erratum P05-SRC-ERRATUM-001: Koymans–Smith representations

The initial source audit called the incoming date “incorrect” and recommended replacing it. **That unqualified criticism was overbroad and is withdrawn.** The incoming bibliography linked the HTML representation, which currently displays **24 August 2026**. The PDF representation displays **16 May 2024**. Both identify arXiv v1 submission on **15 May 2024**.

The earlier finding is preserved here and in the machine-readable erratum: “The linked v1 title page is dated 16 May 2024, with arXiv submission on 15 May 2024. The asserted manuscript date of 24 August 2026 is incorrect for that source. Correct it.” This wording failed to distinguish the HTML link actually cited from the PDF inspected.

| Representation | Observed internal date | Evidence |
|---|---|---|
| [HTML v1](https://arxiv.org/html/2405.09311v1) | 24 August 2026 | Read directly; raw response 1,565,890 bytes, SHA-256 cac3877593b4497692f5dfa828186f92b6e8da10bde81dfa31fbf48ed981b08c. |
| [PDF v1](https://arxiv.org/pdf/2405.09311v1) | 16 May 2024 | Fresh refetch is byte-identical to retained PDF: 581,202 bytes, 52 pages, SHA-256 daff4e64033ad83023a1071d3be034b8ee8d1b7c1ce201af39c4fcbed2c0aec0. |

The full current HTML Section 4.1 and Proposition 4.1 with its complete proof were read and compared with the inspected PDF loci. Numbering, hypotheses, intersected Selmer groups, single-prime replacement formula, old-place cube conditions, cochain construction, and final differential identity agree. No changed theorem scope was found at these loci. This is not a claim of whole-document byte identity.

The remedy is to pin the outgoing citation to the inspected PDF URL and explicitly call 16 May 2024 its PDF title-page date. The incoming HTML-based date was supported. The reason for the representation mismatch, and whether the August display corresponds to any author revision, is not established by this check.

The full prior finding, source metadata, before/after hashes and affected global record are preserved in p05_ks_representation_erratum.json. The mathematical source-scope PASS remains unchanged. This worker has not edited the manuscript.

## Final source receipt

The final source is pinned at SHA-256 211671d591fca84300b49c830256787c70e286dec3ce272ac6c291aed1dab1a1 (89991 bytes); the final PDF is pinned at SHA-256 65eef357895636c40f9c54b079ffd6ae52cb4a623ca1714d979af0b6af9639bc (518523 bytes, 24 pages). All 25 citation commands and 12 keys are inventoried in p05_final_citation_audit.tsv. The Koymans–Smith URL points to the inspected PDF; the representation erratum remains explicit and the incoming HTML date is not characterized as false. Older 19-command and 25-command draft inventories remain historical snapshots.

The deposit sheet copies the final abstract verbatim (184 whitespace-delimited source tokens), preserves math.NT with math.AG and MSC 11G05/11G40/11D25/14G25, leaves publication authors empty, and records the exposed historical Claude effort settings and unexposed current GPT setting. The code README distinguishes the four Method programs from the frozen-reconstruction supplement. All five program/output hashes match clean_reruns.json. These metadata and integrity checks do not claim a new execution or formal proof audit. The final separate-referee release gate was pending when this receipt was prepared.
