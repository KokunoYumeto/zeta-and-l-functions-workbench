# Separate deterministic-local-ring code check and replay

**Reviewer:** GPT-6 Astra Pro (OpenAI), run `/root/p01_math`; a separate mode and effort setting are not exposed by the runtime. **Date:** 2 December 2026.

**Checked source:** `check_deterministic_local.py`, SHA-256 `3b6df9240e959d70524556f3fbacdbd42dae8ca59014ab12aff855142351fd95`.

I read the complete implementation and separately executed an unchanged copy in a temporary directory, using the exact copied `polynomial_oracles.json`. All36 cases passed. The original implementation author's output was not overwritten. The separate output and its hashes are recorded in `deterministic_local_replay_by_math.json` and `DETERMINISTIC_REPLAY_BY_MATH_RECEIPT.json`.

This is a targeted code-to-proof check and a separate replay of another reviewer's implementation. It is not a second independent implementation of the deterministic local-ring algorithm.

## Checked steps

1. **Small parameters and field construction.** The search returns the least prime not dividing D. The multiplicative-order computation is correct, with an explicit D=1 convention. The resulting f satisfies f<Dp and D(p−1)|(p^f−1). The small fixture polynomial is monic and passes the exact Rabin criterion: X^(p^f)=X modulo it, and the prescribed gcd tests for every prime divisor of f exclude proper irreducible factors. Enumerating these small fixture polynomials is explicitly distinguished from implementing Shoup's general construction.

2. **Polynomial and field arithmetic.** Polynomial division uses the inverse leading coefficient and strictly decreases degree; gcds are normalized monic. The field representation uses coefficient tuples reduced by the fixed monic irreducible polynomial. Its lift over Z/p^N is a valid unramified coefficient ring. High-degree reduction subtracts the appropriate multiple of the monic relation before retaining the basis coefficients. All arithmetic is exact integer arithmetic.

3. **Deterministic root splitting.** The binomial X^D−u splits completely and is squarefree in the selected residue field, since p∤D and D(p−1) divides its multiplicative-group order. For each basis element β, the program computes the polynomial trace of βX modulo that binomial. The formula uses X^(p^i)=u^floor(p^i/D) X^(p^i mod D), which is correct. Gcds with trace(βX)−a, a∈F_p, partition the roots. The trace pairing of the finite field is nondegenerate, so all basis elements together distinguish any two roots. The procedure therefore ends in D distinct linear factors; explicit checks verify their count and D-th powers. This remains true when the extension degree is divisible by p; trace(1)=0 does not make the trace pairing degenerate.

4. **Hensel lifting.** The derivative D r^(D−1) is nonzero modulo p, and its residue inverse is valid throughout the digit lifting. At precision p^(t+1), the error coefficients are checked divisible by p^t. The correction is the negative error digit times the derivative inverse, and adding p^t times that correction gives the next root. Every intermediate D-th-power equation is checked, so the resulting tuple is a correct unit root at the required precision.

5. **Ramified arithmetic.** The relation pi^D=p is applied correctly to products of basis terms: their exponents are below2D, so at most one reduction is required. The construction of pi^v times a unit reduces v by division by D and inserts the appropriate power of p. Both radicands' D-th powers are checked in the complete finite ring.

6. **Exact oracles and scaled inputs.** The first two variants evaluate the exact resultant identity at the sum of roots and add0 or2^w. The third uses the normalized representation of the input root of2^(D+1): it maps to y0^(D+1)=2y0, so its argument is2(y0+y1). Multiplying coefficient c_i by2^(degree−i) gives the polynomial2^degree P(T/2), which vanishes at that argument without requiring2 to be a unit. Thus the negative-output variant remains valid even when p=2.

7. **Integer recovery.** Each computed output is checked against the scalar ring element representing the prescribed integer. The coefficient modulus p^(w+2) exceeds twice2^w. The balanced representative therefore recovers0 or±2^w uniquely; all nonconstant coordinates are also checked zero by full tuple equality.

**Outcome:** PASS for all36 exact fixed-fixture evaluations, with a successful separate replay. The code does not establish a general deterministic polynomial-time field-construction bound empirically; that bound remains supplied by the checked primary algebraic algorithms.
