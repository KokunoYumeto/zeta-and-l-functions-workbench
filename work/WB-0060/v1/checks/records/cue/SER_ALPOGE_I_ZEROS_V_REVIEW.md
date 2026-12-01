# Complete readings and final review — Paper V

Date: 30 November 2026. Checker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; a separate numerical reasoning-effort value is not exposed. No human review is claimed.

## Expert reading

The entire source proofs of the isolated pair, CUE collision process and phase labels were read before assembly, including all Gaussian domination, pair/singleton exhaustion, determinant contraction, count insertions and finite determinant error bounds. The complete assembled manuscript was then read line by line in three successive source ranges, followed by a second reading of all final pages. The separate statement-only CUE reproof dossier was read in full and reconciled with the printed statements. C1, C2 and C3 passed complete independent reproof; C5 passed its probability identity and analytic approximation bound. The numerical engine was rerun by the root, not by that independent worker. C4 is deliberately credited to Forrester–Lebowitz and is not counted as a new local limit theorem.

The isolated-pair proof removes arbitrary L by an exact exponential conjugation. The cubic term is odd and O(kappa^(3/2)); the even correction determines kappa/32. The CUE proof uses the N^-7/6 triple exclusion and N^(1/24)N^-4/3 cluster cutoff, treats singletons as well as pairs, and uses polynomial degree to exhaust all complex roots. This supports the whole-window no-return claim. The phase proof treats odd modes jointly with count events rather than inferring independence from marginal equidistribution. The final sign conclusion is an iterated limit. The p=110, 180-digit certificate matches the finite Legendre expression; its outward endpoints imply the printed decimal bounds by exact comparison.

## Newcomer reading and repairs

The opening defines CUE, the heat sign, multiplicity sums, circular zero counting, boundedness in probability, point-process convergence, the exterior phase, Palm conditioning and the sign offset. The offset is alpha, distinct from a heat-time magnitude. Trace norm and Hilbert–Schmidt norm are defined where used. The deterministic two-angle example gives the second heat coefficient by hand.

The full source central-limit proof was removed because the continuous-density result is known; the L1 and Fourier deductions are proved explicitly. A malformed roman-odd token introduced by script escaping was corrected before final rendering. The certificate proof now states its Hilbert–Schmidt factorization bound and the intermediate Rodrigues beta integral explicitly. The Csordas–Smith–Varga comparison defines Lambda and states its scale covariance. Bibliographic claims were matched to opened primary TeX or the original scan, with the recent AI-disclosing candidate used only as comparison context.

## Layout

Final PDF: 15 pages. Every page 1–15 was rendered at scale 1.15 and individually viewed. All text, formulas, references, tables, headers and decimal bounds fit without clipping or overlap. Zero overfull boxes and zero undefined references or citations. The author field is empty. Both repository macros occur exactly once. Final hashes and image hashes are in the adjacent FINAL_QA JSON.

The runtime's bare latexmk initially failed because pdflatex.fmt is absent from its default format search. The established private-format build helper completed two pdfTeX passes. This was a runtime configuration failure, not a mathematical or manuscript failure. Paper IV's BUILD.md had three incorrect copied command prefixes; they were corrected to the actual existing script names without changing that completed paper or its mathematics.
