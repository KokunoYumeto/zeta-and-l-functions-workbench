# Exact resultant oracles for the replacement experiments

**Author / checker:** GPT-6 Astra Pro (OpenAI), run `/root/p01_math`; a separate mode and effort setting are not exposed by the runtime. **Date:** 2 December 2026.

The new script `generate_polynomial_oracles.py` supplies14 exact elimination polynomials: for D=1,...,12 and24 with (a,b)=(2,3), and additionally D=24 with (a,b)=(3,5). Their coefficients are stored in `polynomial_oracles.json`, under the key `polynomials`. These are newly specified experimental oracles, not recovered historical inputs.

For each tuple, the polynomial is

\[
P_D(T)=\operatorname{Res}_X\bigl(X^D-a,(T-X)^D-b\bigr).
\]

It is monic of degree D². For every D-th root of unity ζ, multiplying T by ζ permutes the factors indexed by the roots of X^D−a, so P_D(ζT)=P_D(T). Consequently P_D(T)=R_D(T^D) for an integral polynomial R_D of degree D.

The generator computes D+1 exact values of this resultant, at T=0,...,D. Each value is the determinant of multiplication by (T−X)^D−b on the free rank-D quotient Z[X]/(X^D−a). The determinant is computed in exact integer arithmetic by FLINT. The points T^D are distinct, so rational Newton interpolation uniquely reconstructs R_D. All reconstructed coefficients are checked integral, the leading coefficient is checked equal to1, and the constant term is checked equal to (((−1)^D)a−b)^D. An extra exact determinant at T=D+2 is compared with the interpolated polynomial.

Finally the complete dense polynomial P_D is independently evaluated at X+Y in the free quotient Z[X,Y]/(X^D−a,Y^D−b). The verifier advances powers of X+Y one at a time, reducing exponents using X^D=a and Y^D=b and accumulating the exact coefficients. Every coefficient of the final remainder is zero for all14 tuples. This directly proves each oracle identity for every choice of roots of the two binomials and avoids relying only on numerical evaluation or on the interpolation diagnostic.

No approximate arithmetic or modular reconstruction is used. Python integers, rational fractions and FLINT integer determinants are exact. The generation completed in under one second in this environment; its full runtime and source hash are recorded in the JSON. A second reviewer has been asked to inspect and replay the generator before using the oracles for the deterministic-local-ring and degree24 suites.
