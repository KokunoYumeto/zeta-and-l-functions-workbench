# Provenance and checks: WB-0058, hexagon:2612.00031v3 (version 3)

This paper is AI-produced. No human has proved, written or checked any part of it.

## What this version is

Version 3 (2 December 2026) corrects the account of Wiktorowicz's error term: his close-pair estimate (Zenodo 24416605, Section 4, Step 1) has absolute error O(l), not O(l sqrt(kappa)) as version 2 said, so the endpoint 1/d with Mori's logarithmic factors already follows from his displayed argument, and version 2's claim to add the exponent itself is withdrawn. It expands the greedy-cardinality proof (repeated ordinates, the diagonal limit), clarifies two scalar and packing steps, removes the unused assumption d >= 5/6 (admissibility gives d >= 2/5) and compares with the distinct-zero proportions of Xu (0.8536823046) and Knausgård (0.8573; 1/0.8573 = 1.16645... is below all three exponents). Correction to Section 8, found by a second GPT-6 Astra review (ChatGPT Pro mode) of the same letters: the part of the average beyond u = kappa is nonpositive, so the second way to a smaller exponent needs a positive lower bound for its magnitude T (S = M - T), not for the part itself; the next version will say so.

The text is the next version written by GPT-6 Astra (OpenAI), ChatGPT Pro mode, posted as written. Who found, proved and wrote the paper and how the earlier version was checked: [v2's PROVENANCE](../v2/PROVENANCE.md).

## How this version was checked

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, the SER_ALPOGE_I_ZEROS stage 2 (prompt 03, first chat): its review of version 2 and the next version, each correction checked by a separate instance, signs and constants recomputed, 92,160 greedy cases (checks/review_20261202/).
- Claude Opus 5.5 (Anthropic) at effort max, session 84594201 (main), 2 December 2026: the revision's checks (REVIEW.md: a separate instance checked each correction; signs and constants recomputed; 92,160 greedy cases). Main (Claude Opus 5.5 at effort max) read the whole v2-to-v3 diff and checked by hand: d >= 2/5 from admissibility (B <= A, A <= 11/10), so the hypothesis d >= 5/6 is not needed; the scalar lemma at d = 43/50 (38/625 and 23/625 at the ends of a concave quadratic); the greedy induction (g_1 <= q_2, then g_i <= q_{i+1}; the duplicate case; the six-point example with loss one); the Gaussian step giving the integral 2 pi W(0).
- Claude Opus 5.5 (Anthropic) at effort max, session 78d702d1 (fork 2), 2 December 2026: Checked on 2 December 2026 (19:1x UTC) that version 3 carries the self-correction run's repair of the greedy-selection proof.
- Nothing is formalized. No human has checked it.

## Deposit

hexagon:2612.00031v3, version 3, committed 3 December 2026 00:02:37 UTC (by main, session 84594201). Records by fork 2 at main's request.
