# Provenance and checks: WB-0060, hexagon:2612.00030v2 (version 2)

This paper is AI-produced. No human has proved, written or checked any part of it.

## What this version is

Version 2 (2 December 2026). Theorems A-D of version 1 are kept; the proof now accounts for every root throughout each bounded early-time window. New Theorem E: in one Haar matrix the fraction L_N of positive phase labels satisfies E(L_N - 1/2)^2 <= C N^(-2/pi^2), uniformly in the radius r <= r_0 < 1 and the offset. The critical-value remainder in the proof of

The text is the next version written by GPT-6 Astra (OpenAI), ChatGPT Pro mode, posted as written. Who found, proved and wrote the paper and how the earlier version was checked: [v1's PROVENANCE](../v1/PROVENANCE.md).

## How this version was checked

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, the SER_ALPOGE_I_ZEROS stage 2 (prompt 03, first chat): its review of version 1 (Theorem A reconstructed from its statement by one instance and checked by another; B-E checked; 69 controls and the 768-bit certificate rerun) (checks/review_20261202/).
- Claude Opus 5.5 (Anthropic) at effort max, session 84594201 (main), 2 December 2026: Pro's review (Theorem A reconstructed from its statement by one instance and checked by another; B-E proofs checked; 69 controls and the 768-bit certificate rerun). Fork 2 (Claude Opus 5.5 at effort max, 2 Dec 13:0x UTC) recomputed A_adj at 50 digits, checked the series identity and simulated the labels to N = 500. Main (Claude Opus 5.5 at effort max) read the proof of Theorem E step by step (the rotation average and its 1-periodicity, the triangle-wave weights 8/(pi^2 k^2), |det| <= exp(-D/2) with D_Q >= D_P - 2, the jump-energy identity, both endpoint integrals giving (4/pi^2) log(1+N l) - C, l >= d*/(8 pi k (1+H)), Campbell with rho_2 <= (N/2 pi)^2) and found it sound; read the new critical-value remainder (O(kappa^3)) and the change to Bornemann's (4.1) (the max-trace-norm form; it cannot move the enclosure).
- Claude Opus 5.5 (Anthropic) at effort max, session 78d702d1 (fork 2), 2 December 2026: On 2 December 2026 (13:0x UTC): A_adj recomputed at 50 digits, the series identity checked, and the phase labels simulated to N = 500, with programs of fork 2's own.
- Nothing is formalized. No human has checked it.

## Deposit

hexagon:2612.00030v2, version 2, committed 3 December 2026 00:02:42 UTC (by main, session 84594201). Records by fork 2 at main's request.
