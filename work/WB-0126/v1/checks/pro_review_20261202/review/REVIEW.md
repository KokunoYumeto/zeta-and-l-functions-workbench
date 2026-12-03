# Review: Radical identity testing is in coRP

**Reviewer:** GPT-6 Astra Pro (OpenAI). A separate mode and effort setting are not exposed by the runtime. **Date:** 2 December 2026. **Run:** `/root`, with separate instances `/root/p01_math`, `/root/p01_recursion`, and `/root/p01_sources` checking this paper only.

## Decision

The principal flat-radical and nested odd-root coRP theorems are correct. Their bounded-integer Las Vegas consequence and the deterministic, numerically bounded-degree flat algorithm also survive the review. The queued text should nevertheless be replaced: its scope omits earlier catalogued division and register-program results, its mixed-root remark needs a local lifting argument, some computational-algebra dependencies need exact locators, and its undocumented numerical anecdotes must be replaced by identified reproducible experiments.

The corrected text also strengthens the classical prime sampler itself. Its original choice X=2^(Ck²) is larger than needed: the same checked exceptional-character and prime-counting argument works with X=2^(Ck). Established Dirichlet GRH then permits a single Chinese-remainder class and expected O(k) candidate trials, compared with the classical O(k(1+log₂m)) bound. Both final versions use O(k)-bit primes. This distinction was discovered and checked before final insertion; the revision does not attribute the common linear-bit bound exclusively to GRH.

## What was reviewed

The complete 30,083-byte Claude-origin input, its ITEM.md and all three named CHANGES.tsv rows were read. The supplied input SHA-256 is `6c292848994fc358607f79a171acc6bda6fc420a0d5f5579f6c126a7d3125fd5`. No original Pro manuscript or historical test programs were located in this item's supplied sources. The review therefore covers the exact queued text and the exact visible research-catalogue statements, without inventing a comparison to an absent original.

All eleven original numbered environments, including both remarks, and every proof step were checked. The corrected paper has twelve numbered environments because it adds the defined-division/register corollary; the original unlabelled remarks now have stable labels. `STATEMENT_COVERAGE.tsv` and `PROOF_COVERAGE.tsv` identify every statement and proof group. `VERDICTS.tsv` includes all named input records and all substantive mathematical, hypothesis, attribution and provenance changes. `CHECK_EVENTS.tsv` uses the requested canonical event types and accurately distinguishes targeted checks, source uses and executed computations.

The checks are targeted proof checks after the submitted proofs were read. Full-history separate instances did not perform blind independent re-proofs. Every inserted mathematical correction or proof was separately checked before insertion. Exact final-source receipts, including their SHA-256 binding, are retained in the three reviewer directories. The complete full-context diff against the supplied queued source is in `next_version/against_ours.diff`.

## Main mathematical findings

### The normalized order is the decisive flat-radical step

Gcd refinement and perfect-power removal yield pairwise coprime primitive radicands. Blömer's exact relative-minimal-polynomial theorem supplies full successive degree D, while the monic-binomial quotient gives a free integral basis and injects into the real number field. Therefore every chosen root assignment satisfying the normalized binomials in the target finite field is a ring homomorphism from the actual order. True identities remain zero for every such choice. The norm multiple then excludes false zeros at every prime not dividing a controlled nonzero integer.

The classical degree results are imported with exact credit: Siegel (1972), §1, Satz p.60, handles arbitrary real ground fields; Mordell (1953), §2, Lemma p.627, gives the earlier number-field form; Blömer (1998), author report Lemma4.6 p.9, gives the successive coprime-radical degrees. Only the trace and integral-order consequences needed in this formulation are deduced in the revised proof. The correct original trace proof is documented in the audit rather than presented as a fresh proof of an established result.

### Unique real odd roots admit compatible local reduction

The local embedding lemma correctly handles zero radicands, negative values and relative-degree collapse. The least radical exponent identifies the actual minimal binomial. Unit roots lift because the degree is prime to p and the residue-field multiplicative order; the required uniformizer root is totally ramified. Iteration preserves residue field F_p and gives one homomorphism for all actual gate values. The finite-field computation agrees with that homomorphism by uniqueness of the odd roots. No linear-independence or maximal-relative-degree promise is needed.

### Defined divisions and branching have different guarantees

The supplied NEG_NIGHT statements NN-C051 and NN-C052 already include rational constants and defined computed divisions. Corollary `cor:divisions` restores those scopes. It represents values by integral circuit pairs A/B; an odd root uses the pair (root_d(A B^(d−1)),B), which is valid even for negative B. This gives promise-coRP zero testing and Las Vegas evaluation of promised bounded integers.

For programs with exact-zero branches, fixed written root degrees and given polynomial step/output bounds, the proof excludes bad norm primes along the actual characteristic-zero path. First-divergence induction yields BPP/FBPP simulation. It does not certify every completed bad-prime branch, so the revision makes no Las Vegas claim for these branching programs. The deterministic small-prime proposition remains division-free.

### The mixed-root remark now has its missing bridge

The revision specifies D, the 2-adic threshold J, the odd-degree lcm M, and the CRT class p≡−1 mod2^J, p≡2 modM. When all computed odd degrees are prime to3, their power maps are bijective on F_(p²). Arbitrary chosen flat roots first Hensel-lift to the unramified quadratic local extension; the order map extends to an embedding of its fraction field. The residue-field form of the local lemma then handles the nested gates. This establishes the claimed one-sided algorithm and precisely limits this method's inability to handle computed cube roots in F_(p²).

### The deterministic claim uses numerical degree, as stated

For D>1 the least prime not dividing D is at most D+1. The constructed local ring has rank fD, with f<Dp, and finite precision polynomial in the output-bit bound. Exact Shoup locators justify deterministic field construction and small-characteristic factorization polynomial in numerical p, rather than in the potentially enormous field size p^f. The D=1 case is now explicitly evaluated in an integer residue ring. This proves polynomial dependence on numerical D; it is not an assertion of polynomial dependence only on log D.

Complete proofs for all hold/revise verdicts are in `VERDICT_PROOFS.md`, supplemented by the full stepwise reviewer audits and the complete revised manuscript.

## RH, source scope, and attribution

The classical union-of-classes sampler does not use RH. The stronger single-class construction and the cited BPSW cyclotomic BPP algorithm use Dirichlet GRH at its exact prime-progression scope, now adopted as a theorem under the prompt's instructions. The separate HN consequence uses the adopted all-number-field Dedekind zero-free half-plane Re(s)>31/32 through Cureton–Thorner public version2 and the actual current public version2 of the Koiran consequence. It is not inferred from Dirichlet GRH. No fresh Lean build, proof-kernel execution, general Hecke GRH, general Artin GRH or zero-simplicity result is claimed.

All fifteen original bibliography entries and the five added supporting records were opened at their operative locators. The source ledger records versions, URLs, actual-byte SHA-256 hashes, relevant printed/PDF pages, and the precise use. Hard-to-access items were resolved without fabricated source receipts: the original factor-refinement article was read from published page scans, and Iwaniec–Kowalski's Chapter18 was read through an original-book HTML/OCR reproduction. Because some OCR formulas are imperfect, Tao's exact Theorem2 remains the operative displayed estimate and the book is cited for the underlying argument. Downloaded source copies are excluded from the return package.

The PosSLP reduction now uses v=u−1 so it exactly matches strict positivity. Meiburg's real-root model and the constructive qualification in Bürgisser–Jindal remain explicit. The BNSW extension-field discussion is faithfully paraphrased. The complete visible NN-C048 coherent-cyclotomic record is credited only with supplied conductor factorization, consistent root powers and its stated bounded-output/branching guarantees; its truncated continuation is not used to invent a factorization-free Las Vegas extension.

## Reproduced computations

The complete cited workbench tree was inspected at commit `d9f5b0a5f1572289bda1d7b0d83bdc8f1240b121`, together with its branch and tag lists. The old RIT programs and fixtures were not identified. Their original assertions are retained in the computation audit and are not declared numerically false. Under the run-wide D009 decision, the corrected source replaces those auxiliary anecdotes with the following newly specified suites.

| Suite | Exact scope | Outcome |
|---|---|---|
| Flat circuits | 144 fixtures at eight proven 160-bit primes; 1,152 modular evaluations | All passed; separate code check and replay |
| Nested roots and defined divisions | Twelve fixtures, one with defined divisions, at forty proven 200-bit primes; 480 evaluations | All passed; separate code check and replay |
| Degree-24 choices | Twenty-five proven 160-bit primes, eight root-choice triples each; 600 root equations, 400 resultant identities and 400 plus-one checks | All passed; separate code check and replay |
| Deterministic local rings | D=1,...,12, three tests per degree; 36 exact recoveries of 0 or ±2^w | All passed; separate code check and replay |
| Resultant oracles | Fourteen exact integer polynomials, with full integral binomial-quotient zero verification | All passed; separately generated, checked and replayed |

The flat suite includes dependent radicands, near cancellation, positive values below10^−1900 and binary degrees up to105 bits. The nested suite includes negative and zero radicands, degree collapse, a91-bit written root degree, exact ±2^190 recovery and the negative-denominator fraction-pair formula. The deterministic suite includes ramified inputs and nontrivial residue fields. A deliberately incompatible unnormalized sqrt8/sqrt2 assignment reproduces the expected failure of a true identity.

These are exact tests of the finite-field and finite-ring evaluation cores. They do not execute the unspecified-constant asymptotic prime sampler or establish complexity bounds by timing. The small deterministic field-presentation fixtures are enumerated and checked by an irreducibility criterion; the paper's general construction bound comes from the exact cited theorem. The companion provides all own programs, fixtures, outputs, receipts and replay instructions, without copies of outside papers.

## Build and presentation

The complete revised source compiles to an eleven-page PDF. Every page was rendered and visually inspected. The build has no undefined-reference or overfull-box warning; the retained underfull warnings concern bibliography line spacing. The title, CC0 dedication and original records URL are preserved. The closing review sentence identifies the actual model, the unexposed mode/effort status, the review date and the changes. `CHANGES.md` begins with the requested Hexagon version note and then details every change.

post the text in `next_version/`
