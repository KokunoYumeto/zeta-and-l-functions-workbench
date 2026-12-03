# Review of E_ALPA_06_CUEMELLIN

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 2 December 2026. Public record: hexagon:2612.00029v1. The next version is the restored and revised standalone paper in `papers/cue_derivatives/`; there is no duplicate manuscript in this review folder.

## Decision and extent of the review

Theorems A–E and all the existing lemmas, propositions, examples and the corollary pass the present complete proof reading. Their statements are unchanged. The review accepts the letter's credit and provenance corrections, refines the abstract and citation locators, and adds a proved ordinary–Euler derivative correction as Remark 1.1. That source error was already recorded in the preceding final's literature review; this stage places its correction in the paper. It is not claimed as a new discovery.

`VERDICTS.tsv` covers all six hunks of the supplied `changes.diff`, both named substantive records in `CHANGES.tsv`, and every substantive addition or alteration in the eight hunks of the new diff against the posted text. Each verdict has its source locator, reason and place in the manuscript or proof review. `CHANGES.md` starts with the proposed Hexagon version note and distinguishes work inherited from the restored final from changes made in this stage. Neither file requests publication.

Before opening the producing proof sections, this reviewer attempted the main derivations from the statements. The proof overview had already been visible. The exact record is `STATEMENT_ONLY_RECONSTRUCTION.md`: it reconstructs the state argument, quotient, trace descent and finite determinant; its initial rank-three terminal algebra and microscopic limit were left for a later check. This is not recorded as a fully blind re-proof of all five theorems. The subsequent complete reading is recorded separately in `PROOF_REVIEW.md` and in one current-stage proof-check event per statement. The earlier independent re-proofs in the attached final remain historical evidence.

## The letter, tested against the text

The title footnote correctly identifies AI production, the producing model and the historical Claude check, and retains the CC0 dedication and the statement that no human has checked the paper. The current text preserves that information while distinguishing the dates and scopes of the original work, the preceding revision and the present review. It uses exactly “GPT-6 Astra (OpenAI), ChatGPT Pro mode”. The closing paragraph also retains the two records links and the series identification.

The shortened abstract starts with the recursive derivative law. Its mathematical assertions are precisely Theorem A's state kernel and arcsine terminal measure, Theorems B–C's rank-three law and quotient, Theorem D's degree and square expression, and Theorem E's corrected determinant and microscopic limit. It does not claim that a finite computation proves any all-order assertion. A short provenance sentence remains, with the full accounting in the closing section. The revised standalone layout retains the restored final's separate contents page; this is a pagination choice, with every rendered page inspected.

The removed OpenAI article was opened and its function checked: the supplied original described it as methodological context and explicitly excluded it from the mathematical inputs. No proof cites that entry, and the mathematical inputs are the named primary sources in Section 1.6 and Sections 3 and 7. Removing its paragraph and bibliography entry leaves each proof's dependency unchanged. The paper instead states its actual checks and their limits directly. Calling the second repository an index of records matches its specified role and does not change any mathematical assertion.

The historical Claude credit is accepted as a supplied record, with its precise scope. The posted version reports a full reading and finite exact checks by Claude Opus 5.5 (Anthropic), effort max, on 30 November 2026. The supplementary reading dated 2 December 2026 reports sampling checks of A and B against Haar matrices and sign checks for E; it explicitly did not check C or D. These reports are not counted as new executions by this stage. The present fresh proof readings and replays are separate events.

## Proof conclusions

The complete arguments are in the manuscript; `PROOF_REVIEW.md` writes out the decisive verification for each one. The state proof differentiates the two Szegő recurrences, uses conditional rotation invariance to obtain independent beta variables, proves the admissible half-plane invariant and telescopes the derivative. The rank-three proof verifies the last modulus algebraically before passing to the arcsine pushforward. The quotient proof verifies both directions of the inverse and the real fixed locus. The trace proof pairs every off-diagonal index, proves exact degree at every order and handles every zero-coordinate case in the square expression. The determinant proof counts the column transpositions, establishes locally uniform scaling and proves continuous holomorphic division through every coincidence before differentiating.

One error occurred in this reviewer's first scratch derivation: it omitted the additive one in the admissible-state recurrence. The paper already contains the correct identity

\[
E_{j+1}=1+\frac{1-|\beta_j|^2}{|1-\beta_j|^2}E_j.
\]

The case \(j=0,\omega=\beta=0\) gives \(E_1=2\) and rejects the omission. The scratch record now explicitly preserves this correction, and the enhanced exact program verifies both the true identity and that adverse control. No manuscript repair was needed for it.

The newly printed ordinary–Euler correction has a complete pointwise proof. For nonzero \(\chi\) and the nonnegative integer orders stated in Remark 1.1, the cited definitions give

\[
\widetilde{\mathcal Z}_1
=\mathbb E\{|D_N(\chi)|^{2h_0}|\chi D'_N(\chi)|^{2h_1}\}
=|\chi|^{2h_1}\mathcal Z_1.
\]

For \(N=1,h_0=0,h_1=1,\chi=1/2\), the two moments are \(1/4\) and \(1\). The reversed identity printed immediately after the definition of \(\widehat{\mathcal Z}_d\) in Akemann–Angermann–Kieburg–Padellaro, arXiv:2603.29510v2, Section 3.2, would give \(1=1/16\). The parent worker independently reopened the definitions and checked this proof and counterexample before insertion. The correction concerns this explicit scalar relation and carries no broader claim about that paper's derivative framework. On the unit circle its scalar factor is one.

The additional Bourgade–Hughes–Nikeghbali–Yor locator is a refinement: both Proposition 2.2 and Theorem 3.2 were opened, and both support the probabilistic comparison. The restored corrections to Bump–Gamburd's product locator (Section 3.1) and to Akemann–Vernizzi's unnumbered main theorem (Section 2) are retained and independently verified. Recent comparisons with Snape, Akemann et al., Rodgers and Najnudel–Wei are opened at their exact locators; the conditional kernel recovers the unconditional moments by integration. The fixed-sigma arithmetic comparison keeps the order of its limits. The supplied RH statement and announcement were read for scope; this review did not rerun the complete Lean development.

## Computation, sources and typesetting

The delivered enhanced script replays the preceding implementation's 355 exact checks and adds 16 controls, for **371 passing exact checks**. The unchanged defining constructions include literal Szegő polynomials in ranks two through seven, rank-two Weyl constant-term integrals for five unequal/equal parameter sizes, independent disk monomial integration at physical rank-three points, Schur-coefficient moment evaluation, and explicit false state-free and unsigned-determinant controls. The new checks cover the admissibility identity, all eleven printed cubic residues, its discriminant factorization and the ordinary–Euler scalar control. These are finite exact algebra checks; no general theorem is inferred by extrapolation from their count.

The canonical 355-check program and the enhanced 371-check program were each run in a newly created directory initially containing only that delivered program. The enhanced replay agrees with its delivered JSON in every field except elapsed time. The standalone TeX and the delivered build program were then copied into another new directory, where three LaTeX passes produced the same 21 pages of extracted text, no unresolved references or citations and no overfull boxes. `CLEAN_REPLAY.json` binds those checks to source hashes, including the driver hash. `DRIVER_CLEAN_REPLAY.json` additionally records execution of the final replay driver itself from a fresh directory containing only its seven delivered file dependencies/reference outputs. The temporary folders are removed by the replay program.

Every final PDF page, 1–21, was rendered and visually inspected. After the last provenance-wording edit, all pages were rendered again; twenty page images matched the already inspected images byte for byte, and page 19 was displayed and inspected again. `PAGE_RENDER_HASHES.json` records that comparison. `VISUAL_REVIEW.tsv` records each page and its checked features, and the corresponding source/PDF hashes are in `VALIDATION.json`. The title footnote, new remark on page 7, credit table, all proof displays and the bibliography are legible, with no clipping or overlap. Current primary-source retrievals, supplied-source hashes, precise locators and their roles are in `CITATIONS.tsv` and `SOURCE_RECEIPTS.json`; other authors' source files are not included in this dossier.

Next version in `papers/cue_derivatives/`: preserves Theorems A–E, restores publication and review credit, shortens the abstract, refines citation locators and adds the proved ordinary–Euler derivative correction.
