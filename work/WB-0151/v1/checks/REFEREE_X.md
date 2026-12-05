# Paper X: referee findings and responses

A lower bound for the Weil form on the conditioned space of Andrews, Connes and La Gatta

## Current edition and disposition

This reader-facing report assembles the original referee findings, the recorded responses and the accepted finite revisions. Its citations preserve the original checking phase and source-access limits. It is an editorial consolidation, not a new mathematical reproof. The numbered R references below identify the complete original reports and responses. The items include both actual corrections and sensitive points that the referee checked successfully; their dispositions distinguish the two.

| Field | Current value |
|---|---|
| Edition | reference/result edition 4 December 2026 |
| Main source | `SER_CONNES_semilocal_weil.tex` |
| PDF | `SER_CONNES_semilocal_weil.pdf`; 12 pages |
| PDF SHA-256 | `8172163c72a98b3bc51e733b78d3230c8ee13c91462557404867be3079c21a8a` |
| Compiled TeX inputs | 1 |
| Source-closure SHA-256 | `178ccd31644b503e566959ae8e8e2da0c2446622f0fba0ecc5a9f94a907c8823` |

The current proofs are accepted in the cited review and finite-response records at their declared hypotheses. The open extensions listed below are outside those proved conclusions. Frozen independent-attempt verdicts remain unchanged. No human verification is claimed.

## What was checked

**Frozen reconstruction.** 8 targets: 7 COMPLETE and X04 PARTIAL, with the exact trial-family input missing in the original reconstruction. The later comparison does not rewrite that verdict.

**Whole-source review.** The whole X/XI source comparison checks X’s actual finite-factor expansion, conditioning, trial input, full Gram geometry and zero certificate at exact primary/companion interfaces.

**Final response.** The accepted small-paper delta supplies full front statements and exact current IV references. A separate erratum corrects only the frozen reviewer’s displayed Euler coefficient bound; the canonical source never contained that wrong bound.

**Newcomer reading.** R3 found no additional required clarity issue after the finite-factor definition repair. Optional early navigation remains optional.

**PDF inspection provenance.** The final twelve-page PDF matches the later crossref44 actual visual receipt, as independently checked in R4.

## Findings and responses

### 1. X-NR01: finite Euler phase

**Finding.** The original ratio wording left its direction ambiguous.

**Response.** The positive-phase multiplier is explicitly (1−p^(−1/2−is))/(1−p^(−1/2+is)); the negative-phase version is its conjugate. The independent comparison checks that orientation. [R1,R3–R4]

**Disposition.** Addressed.

### 2. Frozen report §3, lines 99–104

**Finding.** The reviewer multiplied two local contributions that should be added.

**Response.** With a_q=p^(−1/2+1/q), the correct local sum is a_q+(1−p^(−1))/(1−a_q). For one prime its excess over the erroneous product is a_q+1−p^(−1)>0. The canonical definition is the weighted absolute sum and was already correct. [R2,R4]

**Disposition.** Report-only erratum; canonical mathematics unchanged.

### 3. Conditioned dimension and q range

**Finding.** A finite-prime constant cannot be silently uniform, nor q=2 inserted.

**Response.** The geometric sum converges precisely for q>2; the printed dimension estimate retains its conditioning and finite-S constant. [R1–R2]

**Disposition.** Supported at stated range.

### 4. X04 and current IV trial imports

**Finding.** A Rayleigh estimate alone does not supply the required normalized trial convergence.

**Response.** The final check reads current IV statements and aux: Lemma 3.2, Proposition 3.7, Theorems 12.1/13.1/23.2 and Proposition 23.5. The old 23.3/23.6 references are corrected, with all certificate premises retained. [R4]

**Disposition.** Source-aware gap closed; frozen X04 remains PARTIAL.

### 5. Prolate/Galerkin comparison and low eigenfunction

**Finding.** Different source spaces and image metrics cannot be identified by dimension.

**Response.** The proof keeps full-Gram compression, postwindow image, and actual two-row constraints distinct; it makes no ground-state identification. [R1,R3]

**Disposition.** Supported.

### 6. Rouché/root certificate

**Finding.** A small sampled value alone does not certify a nearby zero.

**Response.** The strict derivative/second-derivative and contour premises remain explicit. Multiplicity recovery keeps IV’s stated certificate assumptions. [R1,R4]

**Disposition.** Conditional finite certificate retained.

### 7. Final front matter and scope

**Finding.** Relocated coefficient definitions could leave forward pointers stale.

**Response.** The only formal difference is its definition pointer; the only proof difference is exact companion citation text. The accepted delta preserves every estimate and hypothesis. [R4–R5]

**Disposition.** Accepted.

## Scope retained

Schatten summability requires q>2 and a fixed finite prime set. The nearby-zero eigenfunction may depend on the ordinate and is not proved to be the physical ground. Compact entire-transform convergence is not weighted L1 or unbounded-strip convergence.

The numerical checks have only the finite input and output scope stated in their original receipts. A successful replay is not an independent proof of an asymptotic assertion. The separate BUILD and DEPOSIT sheets give the current publication metadata and exact reproduction route. Historical PDFs or report hashes cited inside an original R report refer to that report’s own snapshot; the table above fixes the current edition.

## Original reports and response records

- **R1** — [SER_CONNES_X_XI_source_comparison.md](../../records/continuation_34/SER_CONNES_X_XI_source_comparison.md). SHA-256 `447938089f4a713859d956a3bf2ff673ce01a5503ee8261d83a260b59c8e1344`.
- **R2** — [SER_CONNES_X_report_coefficient_erratum44.md](../../records/continuation_34/SER_CONNES_X_report_coefficient_erratum44.md). SHA-256 `9ebc0ee64d3db4620c801ff71bf52642666cc05ffcbbdcd179f12d15f3eccbea`.
- **R3** — [SER_CONNES_X_current_newcomer_read.md](../../records/continuation_34/SER_CONNES_X_current_newcomer_read.md). SHA-256 `d09e490eaa8d8b8c0e626ac79a58c6019ee09662c521f5e0f7429335f4ee1429`.
- **R4** — [SER_CONNES_small_final_editorial46_acceptance.md](../../records/continuation_34/SER_CONNES_small_final_editorial46_acceptance.md). SHA-256 `303ce7a2cd7d9ca4338d48cd61110f2a83385fba5197ea9f87ab516cc00e987e`.
- **R5** — [SER_CONNES_small_final_delta47_root_acceptance.json](../../records/continuation_34/SER_CONNES_small_final_delta47_root_acceptance.json). SHA-256 `79585bea65e29e274ba7ef6e9989c077b36fb5c148e9b3aa261ed03940b9137d`.

## Compilation provenance

The first sixteen adapter drafts and the 57-report reading ledger were prepared by `/root/v_remaining_statement_fresh44`. Their saved bytes were recovered after that worker was no longer available. The recovery compiler `/root/final_referee_adapters_recovery` read those drafts in full, verified every recorded report hash, checked the substantive later interfaces for the final four papers and the published-source corrections, and read every completed adapter before installation. The recovery does not relabel the predecessor’s complete report readings as its own. Exact scopes and preserved draft identities are recorded in `records/continuation_34/SER_CONNES_referee_adapters47/READING_RECEIPT.json`.

Compiler model: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; the separate effort setting is not exposed. All historical reports and mathematical source files are preserved.
