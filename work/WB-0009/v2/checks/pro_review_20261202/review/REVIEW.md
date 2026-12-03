# Review: A finite arithmetic test for simplicity of the Riemann zeros, after Suzuki

GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime. Date: 2 December 2026. Item: E_00996_v2_AUDIT.

## Decision

The mathematical criteria, general Gram-invertibility argument and heat/Jensen limit withstand targeted checking. The queued version needs a correction to its account of Alpöge–Furman's use of trace moments, a local indexing repair, explicit unconditional statements, updated credit and a stronger available heat-limit consequence. These changes are implemented and separately checked. The corrected source builds to 13 pages; every page was rendered and inspected. No unresolved proof or build defect remains in the reviewed assertions.

This is a review of a paper made from an earlier GPT text. The supplied diff has four editorial hunks, while the named change record points to earlier mathematical corrections already present in both supplied versions. Both kinds of concern were examined. The truncated named credit “Grenie-Molt” was resolved from the bibliography as Grenié–Molteni. Seventeen explicit verdict rows cover those concerns and the further corrections found here. Complete reasons for each revised verdict are in `VERDICT_PROOFS.md`, with the full statement-by-statement analysis in `math_audit.md`.

## Main mathematical findings

The trace defect compares multiplicity-counted Taylor moments with traces of a compact inverse operator having one coordinate for each distinct ordinate. Its limit is exactly the excess-multiplicity moment. Finite-rank singular-value bounds, convergence in Hilbert–Schmidt norm, the trace-ideal estimate and the large-moment limit establish the exact criterion. The separate integer criterion follows from inertia of the finite Hermitian pencil and spectral convergence across a nonzero endpoint. Its endpoint restriction is preserved. These arguments prove a complete finite-height criterion, not a bound forcing successful certificates at arbitrarily large heights.

The correction to Suzuki's convergence direction is accepted: original positive eigenvalues decrease to ordinates, so reciprocal eigenvalues increase. The added all-N Gram argument is also accepted. Suzuki's fixed-interval coercivity passes through H1 approximation using the paper's sampling estimate. The hat-difference basis is independent by nodal evaluation, so the resulting Gram matrix is strictly positive. This argument was checked independently by two separate instances after they read it; the event classification is targeted proof check, not independent re-proof.

The heat/Jensen proof was checked through its growth and product estimates, thin-cone argument, interpolation, finite head, infinite tail and extended-real limit. Its local leading-coefficient hypothesis used (m−2r)! without restricting r. The corrected 0≤2r≤m range makes the statement well-defined. Holomorphic terms with larger r automatically start above order q^m after scaling, so the correction leaves the limit intact. The proof uses Obreschkoff's sector theorem through Chasse's exact Theorem 3.3; its degree-angle condition and differential-operator form were checked at the archived primary manuscript.

Alpöge's established zero-location theorem supplies the RH premise of the two criteria and the heat limit. Their statements are now unconditional. No assumption of simplicity, general Hecke GRH or arbitrary number-field GRH is introduced. Existing catalogue results were compared: the same heat identity and its stronger numerical consequence are used, and the same defect's norm/separation refinements are given an exact companion cross-reference.

## Attribution and stronger existing consequence

The submitted statement that no trace powers enter Alpöge–Furman's work is incorrect. Their second moment equals tr(G²), and their later discussion explicitly considers higher moments. The revised comparison names their modulated-window construction and asymptotic proportion bounds, then states the precise inverse-compression defect and exact-height distinction. The credit does not make an unsupported broad novelty claim.

Suzuki's subsequent local explicit formula recovers multiplicities through reciprocal kernel-diagonal weights. The exact fixed-index, phase-pi limit is now credited at Theorem 1.1 and Proposition 2.3 of arXiv:2611.33001v1. Both the editor and a separate mathematical reviewer opened the source at the cited pages after the source reviewer proposed the wording.

The certified Platt–Trudgian height is 3,000,175,332,800, strictly beyond 3·10^12. Their exhausted sign-change count implies simplicity throughout the latter range. Consequently the proved heat identity gives a strict limit bound >4.5·10^24. The smaller number 4766.003712 remains explicitly associated with this paper's own certificate. The external Platt–Trudgian computation was source-checked, not reproduced.

## Actual computations

All six published Arb enclosure rows were executed anew at 150 decimal digits using python-flint 0.9.0. They pass their strict defect inequalities, and their substantive numerical outputs agree with the inspected published outputs. In the largest row, N=6, the matrix dimension is 766, 15,040 prime powers enter and the certified height is 97.632. The defect/threshold margin is approximately 1.06025916·10^−17, safely exceeding the observed enclosure radii. All six defect radii satisfy the printed bound <10^−26.

The exact inspected CC0 program is included with its original credit and a hash-guarded replay wrapper. This was an execution of an existing implementation, not an independent implementation or a proof-assistant verification. Separate code reproduced dimensions, prime-power counts, maximum prime powers, exponential cutoffs, table thresholds, the elementary multiplicity constant and the Gaussian corner estimate. Auxiliary zero counts were checked separately and were not inputs to the trace-defect computation. Generated logs and provenance distinguish these operations precisely.

## Evidence and publication scope

`source_audit/SOURCES.tsv` records actual bytes, versions, hashes and locators for the opened primary documents; source copies are excluded. `CHECK_EVENTS.tsv` records the ten numbered statements and additional proof/source/computation events. `FINAL_DIFF_CHECK.md` checks the final source and preservation of records, title and CC0. Build receipts and visual verification are under `build/`.

The historical Claude and earlier GPT checks remain attributed as historical records. This review does not certify their execution, claim a fresh Lean-kernel check, or resolve all-height simplicity. It decides the actual criteria and corrections requested here. No external posting has been performed.

post the text in `next_version/`
