# Deposit sheet — E_SO_SELMER

## Title

Marked cubic twists realize prescribed pairs of three-primary Tate–Shafarevich groups, after Koymans–Smith and Wu–Zhu

## Abstract

The following is copied verbatim from the final source, including its LaTeX markup. It has 184 whitespace-delimited source tokens and satisfies the requested 150–200-word range.

~~~tex
Koymans and Smith developed governing Cassels--Tate pairings for cubic twists; Wu and Zhu applied them to rank-two twists with prescribed three-primary Tate--Shafarevich group. We prescribe both full three-primary groups of a pair of three-isogenous marked cubic twists. For every $m\ge n\ge0$, there are $\gg H^2/(\log H)^3$ parameters of height at most $H$ giving rank one, primary groups $(\Z/3)^{2n}$ and $(\Z/3)^{2m}$, and an exact three-adic basis from the marked point. Every nonzero primary class has an explicit genus-one model that is everywhere locally soluble and has no rational point. A rank-two construction gives the same simultaneous prescriptions, two completed basis points, and exact localization images and kernels. The rank-two rank, group prescription and completed bases at $n=0$ follow from Wu and Zhu. Explicit finite descent matrices and an exact defect formula determine when the first two Cassels--Tate pairings already settle the full primary groups. Frei and Tinkov\'a's unconditional prime-values theorem supplies both quantitative families. The text was produced and checked by GPT-6 Astra (ChatGPT Pro mode; reasoning effort not exposed), with earlier Claude Opus~5.5 and Fable~5.2 contributions at effort max; no human has checked it.
~~~

## Classification

Subject: math.NT. Cross-list: math.AG.

MSC 2020: 11G05; 11G40; 11D25; 14G25.

Keywords: elliptic curves; marked cubic twists; three-isogeny descent; Cassels–Tate pairing; Tate–Shafarevich groups; governing fields; three-adic completion; Artin conditions.

The supplied subject classifications and MSC codes are retained.

## Comments

24 pages. Complete written proofs of simultaneous prescriptions for both full three-primary Tate–Shafarevich groups in marked rank-one and rank-two families, with exact completed bases and localization statements. The rank-two n=0 rank, group prescription and completed bases are credited to Wu–Zhu. Six self-contained Python programs accompany the proof audit; their exact finite checks support the written arguments. The analytic rank, full-Sha finiteness and BSD consequences are explicitly attributed applications of two October 2026 preprints.

## Version and source files

Manuscript date: 6 December 2026.

Paper key: E_SO_SELMER.

Final source: AUDIT_WAITING_PAPERS_20261206_E_SO_SELMER.tex

Source size: 89,991 bytes. SHA-256: 211671d591fca84300b49c830256787c70e286dec3ce272ac6c291aed1dab1a1.

Final PDF: AUDIT_WAITING_PAPERS_20261206_E_SO_SELMER.pdf

PDF size: 518,523 bytes; 24 pages. SHA-256: 65eef357895636c40f9c54b079ffd6ae52cb4a623ca1714d979af0b6af9639bc.

The statement and citation audits refer to these exact files. The separate nonediting whole-paper referee approved the exact source SHA-256 211671d591fca84300b49c830256787c70e286dec3ce272ac6c291aed1dab1a1 and PDF SHA-256 65eef357895636c40f9c54b079ffd6ae52cb4a623ca1714d979af0b6af9639bc on 7 December 2026 at 00:48:20.432692 UTC, as recorded in p05_referee_final_release.json. Administrative promotion completed on 7 December 2026 after root accepted the full frozen comparison and all six clean runs. The exact approved files and BUILD.md are assembled in posting_ready. Scheduled checkpoint and final whole-task archive checks follow separately. No deposit or publication action has been performed.

## Works incorporated and scope of the contribution

Koymans–Smith supply the cubic governing-pairing method. Wu–Zhu supply the inert-prime product comparison and the rank-two n=0 family, including the primary groups and completed bases that follow from their rational Kummer classes. The present construction adds fixed split primes, an independent additive block, simultaneous prescriptions on both three-isogenous curves, and exact marked local images. The descent matrices and torsor equations have direct classical credit to Elkies–Rogers and Cohen–Pazuki. Frei–Tinková supplies the unconditional Artin-constrained prime-values theorem.

The outgoing Koymans–Smith reference is pinned to the PDF v1 whose title page is dated 16 May 2024. The current HTML v1 displays 24 August 2026. The incoming HTML-based date was supported; the audit records its earlier overbroad date criticism as withdrawn. The cited mathematical loci agree across those two representations.

The low-corank analytic consequences use OpenAI's two public preprints of 7 October 2026 as explicitly cited external background. Their exact theorem statements, hypotheses and applications were checked; their complete upstream proofs and dependencies were not independently re-proved in this audit. They are not inputs to the simultaneous-prescription proofs of Theorems A–C.

## Provenance

The mathematics and text were produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode. The runtime does not expose its reasoning-effort setting. Historical targeted reading and computation were attributed to Claude Opus 5.5 (Anthropic), effort max; introductory exposition was also revised by Claude Fable 5.2 (Anthropic), effort max.

The complete audit on 6–7 December 2026 UTC was performed by GPT-6 Astra in the same mode. Separate instances carried out a whole-paper referee review, a primary-source and credit audit, and a reconstruction from the main statements that was frozen before comparison with the target proof. The final reconciliation is recorded separately from that independent reconstruction.

The four primary programs named in the Method note are check_from_definitions.py, check_height200.py, rerun_attached_example.py, and referee_cochain_controls.py. The fifth, independent_statement_checks.py, is the unchanged program from the frozen statement-led reconstruction. The sixth, p05_comparison_checks.py, was written after the freeze for convention reconciliation and ancillary algebraic checks; it is not part of the independent reconstruction. All six were rerun with only the program present initially in an otherwise empty directory and exited successfully. The first five matched their saved standard output. The sixth writes p05_comparison_checks.json beside its program; that generated JSON matched p05_comparison_checks.expected.json in the clean run on 7 December 2026 at 00:50:24 UTC. Its standard output reports the result path and success message. The original historical height-200 executable was not recovered; the audit supplies a new reproduction of all 48,925 parameters.

These are ordinary written proofs and exact finite computations. No local formalization or proof-assistant verification was performed. No human has checked the mathematics or text.

## Publication fields

Authors:

License: CC0 1.0.

Workbench: https://github.com/KokunoYumeto/zeta-and-l-functions-workbench

Permanent records: https://github.com/KokunoYumeto/mathematics-workbenches

## Authors and contributors whose work the paper carries

Peter Koymans and Alexander Smith; Hongfeng Wu and Li Zhu; Christopher Frei and Magdaléna Tinková, with appendix contributions by Joachim König; Noam D. Elkies and Nicholas F. Rogers; Henri Cohen and Fabien Pazuki; Monique van Beek and Tom Fisher; Mirela Çiperiani and Jakob Stix; James S. Milne; C. L. Stewart and J. Top; and OpenAI for the explicitly cited low-corank preprints. These are attribution names, not an assignment of authorship of this manuscript. No correspondence has been sent.
