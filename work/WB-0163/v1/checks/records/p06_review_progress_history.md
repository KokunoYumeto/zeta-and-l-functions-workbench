# Paper 06 review — in progress

State: **in review**. Four earlier papers are posting-ready; this paper began only after paper22 release. No later paper has begun. Reviewer and reconstructor model: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime).

## Intake and reading

The intake source has 84,422 bytes, SHA-256 `0da0bc62eabb832f208e40a9bc250e24f2e4534a58601cca62674a5763438b71`, 1,240 lines, 22 formal statements and 19 proof environments. Root and the nonediting referee each read the whole source. Root reread the entire rational-witness table after a truncated output. The original source is not copied into a deliverable. The existing draft is a work in progress, not approved for posting.

The six detailed main statements, definitions and two numerical theorem tables were isolated for a separate reconstruction. Their exact scope and hash are in `records/p06_intake.json`; the immutable input exposes no manuscript proof, overview, program, bibliography or audit note. The reconstructor is still working. Root has not opened that worker's files and has not authorized comparison with the manuscript. Progress messages are not represented as a complete independent proof.

## Current mathematical gates

| Gate | Evidence reached | Remaining obligation |
|---|---|---|
| Fifteen models | Exact modular-form/eta reconstruction reproduces every coefficient, integral endpoint polynomials and square discriminant quotient. Referee independently matches all ten positive-genus coordinate translations and rejects shifted controls. | Complete primary-source and frozen-reconstruction comparison; final manuscript proof review. |
| Rational CM completeness | All 1,800 exact elimination cases reproduce precisely 121 values, endpoint discriminants and squareclasses. All42 class polynomials independently reconstructed with outward intervals at110digits,90terms; wrong coefficient control rejected. | Referee code review and isolated final rerun; primary completeness-list/source receipt. |
| All505 CM differences | Root independently implements Hilbert symbols, ideal counts, zero terms and Hecke recurrences: all952 admissible orientations of502pairs agree; remaining3 follow from exact level-one norm identities and local coefficients.65orientations and34pairs under the specified least-conductor selection have nonzero conductor terms. Controls reject the extra square, missing conductor term and wrong ramified valuation. | Finish primary proof/source chain, targeted review and frozen independent comparison; clean rerun. |
| Level17 classification | Arithmetic worker reports exact122witnesses,179nontrivial locally soluble twists,1039local obstructions,52rank-zero central symbols and five rigorously nonzero derivative intervals. | Root has not yet read/accepted the worker's full code/evidence; finish analytic-to-algebraic/Sha source scope and independent reconstruction. |
| Secondary finite classifications | Arithmetic worker reports exactconic,local,winding,central-value and torsion counts. | Higher derivatives, source chain and root/referee code/proof review remain open. |
| Editorial and production | Stabilizer correction and level-one normalization addition were checked independently before insertion. Scope contradiction identified. | Result title, source-first abstract, full opening, proof outlines, provenance, all corrections, final referee, three-pass build and every-page visual inspection. |

## Confirmed corrections and source issues

M01: In the all-orders Kim product, the stabilizer must preserve the cyclic level subgroup: it is in the image of Γ0(p), not in all PSL2(Z). The form [2,0,2] at p2 has full stabilizer2 and level stabilizer1. Root found the discrepancy in Kim's equation15; the nonediting referee independently proved the correction and checked every vertical subgroup orbit. The four displayed vertical products remain valid.

M02: The level-one specialization needs its own normalization stated explicitly. With the prescribed vector principal part, both components coincide at p1; the j-class-product weights are twice the usual coarse weights. This gives Ψ_F4=j−1728, Ψ_F16=(j−287496)^2(j−1728), Ψ_F28=(j+3375)^2(j−16581375)^2. The printed half-inputs then give precisely the needed norm polynomials. Root proposed this addition and the referee independently checked Borcherds13.3 and the full local-order argument before insertion.

The intake already corrects three claims in Ye2019v2: an extra square in Theorem2.5/Proposition4.3; v_q(m) instead of v_q(mD) in the ramified term; and a class product asserted always minimal despite the ramified class-number-two repetition. Root has now read the exact primary passages and recreated adverse numerical controls. Independent source checks remain to be recorded before these are closed as findings.

An independent literature search has located Ye2023 (Fricke groups), its GKZ1987 antecedent, and Huber–Schultz–Ye2023. Exact novelty/credit comparison is ongoing. The title and introduction will not imply unverified priority.

## Audit-program failures, distinguished from manuscript errors

The first root elimination driver did not JSON-normalize a GP column vector and then rejected a harmless GP stack-growth warning. Both were corrected; the complete run now succeeds. An initial assertion in the difference driver mistakenly compared the65orientation correction count with the manuscript's34selected-pair count. Implementing the manuscript's stated least-conductor/least-coordinate selection gives34 exactly; this was a driver assertion error, not a manuscript error. These events do not count as findings against the mathematics.

## Release status

No final referee approval, no approved posting files, and no production build or visual inspection yet. The paper remains in review until every gate above closes. Existing historical review notes are evidence only, not current checks.

## Checkpoint09 update

2026-12-07T02:56:19.940412+00:00: root CM clean rerun PASS; arithmetic code and source journal read in full. Final arithmetic rerun, independent-proof freeze/comparison and production remain. The three checked manuscript mathematical changes have been inserted: level stabilizer, explicit levelone normalization and removal of the redundant zero-index hypothesis. Global findings now distinguish10mathematics,5credit and5presentation entries, including exact-version external-source errors. Fifteen proof outlines and complete secondary appendices are inserted; abstract and method remain pending final evidence.

## Restoration and03:10 progress review

The working files survived the02:58–03:08UTC execution outage; checkpoint09 hash was verified after return. Arithmetic session31554 is interrupted/unknown, with no trustworthy exit code. The earlier complete successful clean run remains evidence. Root has now read the entire22-statement referee proof assessment and reportR1–R8. The independent main proof is being assembled/frozen; its content has not yet been opened by root. The root independently read AGHMP2017§5.5 Proposition5.5.1 and its full proof, which supplies direct prior credit for the singular-tail mechanism; Nekovář2007§§3.1–3.5 was also independently opened. No new telegram beyond010 was present at03:08:52UTC.
