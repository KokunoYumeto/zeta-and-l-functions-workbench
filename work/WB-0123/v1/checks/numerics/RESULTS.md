# Numerical check of the cutoff theorem (CONNES_AFTER_RH, Theorem 1.1), 1 December 2026, 10:16-10:30 UTC

Claude Opus 5.5 at effort max (main). Programs: cutoff_numeric.py (the theta images, Gram matrix, orthogonal projection; no zero enters) and packet_model.py (the projection onto
the span of the zero exponentials exp(-i gamma t) on the window [-L, L], |gamma| <= 2 pi Lam^2/q; no prolate function enters). Test h(t) = exp(-t^2/(2 s^2)), s = 0.25, 0.2, 0.15, 0.1.
"defect" = 2 log(Lam) h(0) - Tr(Q V(h)); "model" = Tr(P_zeros V(h)). Limit of both by the theorem: the sum over all zeros of H(i gamma).

| character | Lam | rank | defect (s = 0.25, 0.2, 0.15, 0.1) | model | difference |
|---|---|---|---|---|---|
| zeta | 3 | 19 (17 after the two constraints) | 0.0391 0.0581 0.1241 0.3003 | 0.0367 0.0557 0.1217 0.2978 | 0.0024 |
| zeta | 4 | 33 | 0.0387 0.0572 0.1236 0.3007 | 0.0354 0.0539 0.1202 0.2973 | 0.0033 |
| zeta | 5 | 51 | 0.0342 0.0523 0.1186 0.2967 | 0.0319 0.0499 0.1162 0.2944 | 0.0024 |
| zeta | limit | | 0.0024 0.0186 0.0853 0.2693 | | |
| mod 4 | 4 | 8 | 0.5528 0.7223 0.9549 1.3014 | 0.5320 0.7020 0.9344 1.2425 | 0.02 |
| mod 4 | 6 | 18 | 0.5364 0.7143 0.9548 1.3108 | 0.5276 0.7053 0.9458 1.3017 | 0.009 |
| mod 4 | 8 | 32 | 0.5333 0.7103 0.9509 1.3112 | 0.5251 0.7021 0.9429 1.3035 | 0.008 |
| mod 4 | 10 | 50 | 0.5194 0.7002 0.9454 1.3086 | 0.5150 0.6958 0.9409 1.3039 | 0.0044 |
| mod 4 | limit | | 0.4577 0.6490 0.9050 1.2788 | | |

Reading: at these cutoffs the distance to the limit is the width of the window (of order 1/log Lam); against the finite-window projection onto the zeros the theta images agree to 2 to 9
parts in a thousand, for both characters, in the normalization of the paper (the factor 2 log Lam, the two constraints of the principal sector, the parity and the index threshold 4 Lam^2/q).
The mass of the images below -L - 4 is not in the Gram matrix (about one per cent of a transition vector).

Corrected at the final reading (1 December, after 11:00 UTC): the limit for the character mod 4 at s = 0.1 is 1.2788 (it was summed over the zeros below 35 only; now over the 96 zeros to 165, whose count agrees with the argument of the gamma factor at six heights, least gap 0.29). At Lam = 4, s = 0.1 the model value lacks the zeros above 8 pi, which carry 0.0387.
