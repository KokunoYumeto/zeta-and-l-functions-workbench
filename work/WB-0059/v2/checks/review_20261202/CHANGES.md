# Hexagon version note

Version 2 of hexagon:2612.00029, reviewed on 2 December 2026. The main theorem statements are unchanged. This version retains the exact derivative-state law, rank-three quotient, all-order integer trace descent and unequal-length determinant correction, with full proofs and fresh exact checks. It adds a short correction of an ordinary–Euler derivative factor in Akemann–Angermann–Kieburg–Padellaro, refines the primary-source locators and recent comparisons, restores the publication-review credit and shortens the abstract. Mathematics and text: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The closing section specifies the historical Claude checks and the present review; no human has checked the paper.

## Version chain and files

The posted baseline is `REVIEW_LETTERS/ALP_A/E_ALPA_06_CUEMELLIN/ours/paper.tex` in the supplied supplement, SHA-256 `2530bd7856e6b14dd361b1d7f4de61d56f77ed8033483e71bb77183ca3b4a26c`. The working baseline was the preceding final's restored `papers/cue_derivatives/` manuscript, SHA-256 `a25085581c07cb8f04878007e1168fbe32efbaf07ad41db701163f0ccb051e8c`. This stage's revised manuscript is in that same destination. `against_posted.diff` gives the complete diff against the posted text; `against_restored_final.diff` isolates this stage's edits. Each has eight hunks. No duplicate next-version paper is included in this review folder.

## Changes carried from the restored final and rechecked here

1. The introductory comparison with Snape's Theorems A–B and 1–2 credits the established general integer joint-moment formulas.
2. The Akemann–Vernizzi locator identifies Section 2's main theorem and confluence paragraph. The Bump–Gamburd product application is correctly located in Section 3.1, “Products”, first proposition, in both the introduction and Section 7.
3. Akemann–Angermann–Kieburg–Padellaro's Sections 2.1, 2.3 and 3.2 receive explicit credit for the more general derivative and confluence framework.
4. The Najnudel–Wei comparison specifies the fixed-sigma limit followed by sigma decreasing to one half, and incorporates the supplied unconditional RH theorem at its exact scope. This is credit to existing results, with no added CUE theorem.
5. The complete producing proofs, all original theorem statements and the separate contents-page layout remain. The reported earlier independent reconstructions are preserved with their distinct scopes. The present proof review verifies the complete arguments again.

## Changes made by this stage

1. Restored the title AI/CC0 footnote and historical Claude credit from the posted text. Updated the date to 2 December 2026 and all live model descriptions to “GPT-6 Astra (OpenAI), ChatGPT Pro mode”. Retained the series lines, dedication, workbench link and records link.
2. Replaced the abstract by a main-theorem-first abstract of 159 words under the whitespace word count used in `VALIDATION.json`. It states the exact state law, rank-three quotient, polynomial degree and corrected microscopic determinant, followed by concise provenance. The source-bound count is authoritative if wording later changes.
3. Added the explicit version-2 note and a bibliography entry for hexagon:2612.00029v1, Theorems A–E.
4. Added Proposition 2.2 alongside Theorem 3.2 in the Bourgade–Hughes–Nikeghbali–Yor citation. Both locators were reopened; the original theorem citation was not an error.
5. Replaced the loose comparison of conditional and unconditional objects by the exact relation: integrating the conditional law recovers the unconditional moments. Described Rodgers' scalar-phase and special-unitary-trace coordinates explicitly.
6. Added Remark 1.1, label `rem-cue-mellin-euler-factor`. It gives the correct ordinary–Euler factor, proves it pointwise and supplies the rank-one counterexample to the reversed formula in arXiv:2603.29510v2, Section 3.2. The parent worker checked the proof and source before insertion. This correction was already identified in the preceding final's records and is not presented as a fresh discovery.
7. Retained removal of the methodological OpenAI paragraph and bibliography item. The article was opened for the removal review; no proof depends on it. Restored “index of the records” for the second repository link.
8. Added the dated closing review sentence and separated the historical 30 November Claude reading, the supplementary 2 December sampling/sign reading, the previous independent reconstructions and the current complete proof review. The supplementary sampling/sign reading does not cover Theorems C or D.
9. Added verification-date/locator comments to all thirteen bibliography entries. The dossier lists all opened primary sources, hashes and scopes, including the removed methodological entry.
10. Expanded the exact review program from 355 to 371 checks with the correct additive-one invariant, its false control, the printed cubic residues and discriminant, and the ordinary–Euler identity and false control. Corrected the reviewer's initial scratch derivation of the invariant; the manuscript's invariant was already right.
11. Replayed both the canonical and enhanced exact programs from source-only temporary folders. Rebuilt the final standalone TeX from another source-only temporary folder and compared the extracted text page by page. Three passes, 21 pages, zero reference warnings and zero overfull boxes. All final pages were visually inspected.

## Coverage of the final diff

The eight hunks in `against_posted.diff` cover, in order: front matter and version note; Bourgade et al. locator; recent comparisons, corrected classical locators and the new scalar remark; the arithmetic scope paragraph; Section 7's classical locators; the full method/review record; bibliography verification comments and added entries; Snape's entry and Simm–Wei verification comment. The corresponding verdict rows are `final-h01` through `final-h08`, with the new scalar proof also isolated in `stage2-euler-factor`.

## Validation and provenance

`PROOF_REVIEW.md` gives the full current proof-check reasoning. `STATEMENT_ONLY_RECONSTRUCTION.md` preserves the earlier, overview-exposed reconstruction and its limits. `CHECK_EVENTS.tsv` is a fragment for integration into the parent ledger. `STATEMENTS.tsv` and `CROSSWALK.tsv` add the new remark. `CLEAN_REPLAY.json`, `DRIVER_CLEAN_REPLAY.json`, `VALIDATION.json` and `VISUAL_REVIEW.tsv` bind the computational and layout checks to the delivered files. Current checks are separate from inherited reports; no attached source or other author's full text is redistributed.
