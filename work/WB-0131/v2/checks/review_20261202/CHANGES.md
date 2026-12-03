# Version note for Hexagon

This revision clarifies that the construction is a scalar gamma-transform cutoff in each fixed character sector, and states explicitly in the abstract the remaining identification with an adelic simultaneous cutoff and the restriction to finite character sums. It supplies the complete endpoint criterion imported from the rational paper and an explicit polynomial coefficient estimate used in the leakage proof. It also repairs a contour shift in the coefficient mean-square lemma for gamma parameters with negative real part: the contour now avoids gamma-quotient poles and accounts for their exponentially small residues. The mean-square estimate and all applications remain valid. The revision records the verification of the earlier Hecke results and the classical zero-free-region input in the earlier rational Gram route. The numerical section is prominently identified as inherited version-1 illustrations whose computations were not reproduced in this run.

Prepared on 2 December 2026 for the next version of **hexagon:2612.00155**. This package is a revised source submission; it does not assert that a new public version has been posted.

## Authorship and checks

Original source: Claude Opus 5.5 (Anthropic), effort max. Revision and targeted audit: GPT-6 Astra Pro (OpenAI), with a separate effort setting not exposed by the runtime. The number-field worker checked the current posted proof and the earlier Hecke chain. The root instance separately checked NF-MEANS, NF-POLY, NF-ENDPOINT and the handoff refinement NF-BAND-2026; all four checks passed on 2 December 2026. These events are targeted proof checks and are recorded as such. They are not a blind independent proof of the complete paper. The inherited numerical tables have not been rerun in this revision.

## Every source change

| ID | Place | Change and reason |
|---|---|---|
| NF-SCOPE | Title footnote; abstract | Add revision attribution. State fixed-character scalar gamma-transform construction, finite character sums, and the two outstanding adelic/uniform-character identifications prominently. Name the norm-pullback scope of the zero-location theorems. |
| NF-COEFFICIENT-SCOPE | Abstract | Replace shorthand “mean square” by the precise coefficient-square partial-sum bound with every positive epsilon, as in Theorem 1.3. |
| NF-GROWTH | Equation `eq:growth` and following sentence | Use sufficiently large height `T_0`, depending on the datum, in the two-sided Stirling asymptotic. Finite gamma poles/zeros need not respect a universal lower cutoff of height one. |
| NF-POLAR-CONVENTION | Corollary 1.7 | Set the principal-sector test and transform to zero when that sector is absent from the finite sum. |
| NF-POLY | Theorem 2.2 proof | Supply a shifted-Legendre expansion proving a coefficient bound `20^D ||P||_2`, which implies the `25^D` estimate used by the existing absorption constants. The order of choosing radius, Taylor degree and bandwidth is preserved. |
| NF-ENDPOINT | Before Theorem 5.3 | State all four hypotheses and the conclusion of the imported rational endpoint criterion in an unnumbered paragraph, with its exact attribution. In particular retain the polynomial bulk bound, all-power annihilation of each fixed endpoint packet, and the identification of the projected boundary operators. |
| NF-MEANS | Lemma 8.3 proof | Replace the fixed target contour `Re z=1/4` by an admissible positive `eta`. Account for gamma-quotient residues at imaginary part `−tau+O(1)` and bound them by Stirling. Write the resulting four mean-square estimates and the final dyadic summability explicitly. |
| NF-CUTOFF-COMPARISON | Earlier-work discussion | Give the exact conductor-rescaling identity for the complex gamma factor with real shift `alpha >= 0`, after removing an imaginary norm twist; identify the finite-order Eisenstein and holomorphic-form cases. Explain the permitted threshold-endpoint convention and distinguish the earlier moving threshold from the present fixed threshold. |
| NF-NUMERICAL-STATUS | Start of Section 9, Numbers | Prominently mark every inherited numerical value as a version-1 illustration not rerun here. The source programs were not supplied. Historical values remain unchanged; no new numerical verification is claimed. |
| NF-PROVENANCE | Note on method | Record this run's actual targeted proof checks and repairs. State the classical zero-free-region dependency of the original rational Gram input and that the present proof uses weighted theta control. Distinguish the original numerical records from calculations rerun in this revision. |
| NF-Q-REFERENCE | Bibliography | Supply hexagon:2612.00153 and specify that theorem numbers refer to the rational version accompanying this revision. |
| NF-PDF-LAYOUT | Hyperref options; Theorem 2.2, Step 3 | Use unique PDF destination names to remove inherited equation-anchor collisions. Display one long formula to remove a 1.68pt line overflow. Printed numbering and mathematical content are unchanged. |

## Hecke statements retained for the series

The complete original complex-place normalization, lattice/Riesz identities, improper Mellin integrals, crude inverse-Gram bound, quantitative deep-cutoff estimates, local and moving-window argument, principal polar graph, and natural/deep comparison are preserved in `PROOFS_FOR_THE_SERIES.md` of the enclosing package. Their statement crosswalk and checks are in `STATEMENTS.tsv` and `CHECK_EVENTS.tsv`. The unconditional Hecke band consequence NF-BAND-2026 stays in that proof handoff; it is not inserted into this scalar-paper source.

## Source comparison and build

`unified.diff` is against the exact supplied `E_CONNES_2_LOWDEG/ours/paper.tex`, SHA-256 `a858e24340ae81712ef637037680a18eb4ce8c34b9fd7e62e6c97887c50cc651`. The sequence of numbered theorem environments and the complete original label set were checked programmatically and preserved. The build record is in `BUILD_CHECK.md`. The original Latin Modern fonts were retained; this host required its existing user font database to be included via `TEXMFDBS=texmf`.
