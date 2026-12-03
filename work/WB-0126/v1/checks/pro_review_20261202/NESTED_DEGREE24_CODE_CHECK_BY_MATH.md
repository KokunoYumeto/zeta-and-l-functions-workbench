# Separate code check and replay: nested roots and degree 24

**Reviewer:** GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime.  
**Date:** 2 December 2026.  
**Code author:** the separately assigned recursion/computation reviewer.  
**Method:** full targeted source-code check followed by execution of an unchanged copy in a temporary directory. This is a separate replay, not an independently written implementation or a formal certificate.

## Receipt and outcome

**PASS.** I read the complete `check_nested_and_degree24.py`, including every circuit fixture, exact oracle, finite-field operation, root extraction, prime selection and result assertion.

- Script SHA-256: `40e34ca7ed5aef1067a6a5b6c63031f174dfc564b3fcdb1dafcd41a56096903e`.
- Exact resultant-oracle file SHA-256: `3890cf3f82fbd5be02e2843d805703f4a8c66aff58609b9187084752a95aadc5`.
- The complete replay result is `nested_degree24_replay_by_math.json`.
- The receipt is `NESTED_DEGREE24_REPLAY_BY_MATH_RECEIPT.json`.
- Every field in the replay result agrees with the author's result after removing only `elapsed_seconds`. The original script, oracle file and author result were hashed before and after the replay and were unchanged.

The replay verified twelve fixtures at forty distinct proven 200-bit primes, giving 480 nested evaluations. It also verified twenty-five proven 160-bit primes with eight chosen-root configurations per prime, giving 200 configurations, 600 root equations, 400 resultant identities and 400 nonzero `+1` perturbations.

## Nested fixtures and exact oracles

The main identity uses `t = cube_root(2)` and `s = t^2-t+1`. The independent exact quotient arithmetic in `Z[t]/(t^3-2)` computes `s^3-9(t-1)=0`. The real cube root of the latter radicand is therefore `s`; odd roots have a unique real value, so no additional sign assumption is needed. The script tests the identity, its `+1` perturbation, and its negative-radicand version.

The other fixtures have exact algebraic justifications: the real fifth root of `-32` is `-2`, leaving a zero outer radicand; taking the odd root of an existing corresponding odd power returns the same real value; two nested cube roots of two equal its real ninth root; the fifth root of `-243` is `-3`; and `(t-1)(t^2+t+1)=1`. The latter unit relation is also independently verified in the integral cubic quotient and is checked modulo every sampled prime.

The binary-degree fixture sets `d=2^90+1`, a 91-bit odd integer. The integer `7^d` is represented by a shared repeated-squaring DAG, not expanded as an integer, and the fixture checks `root_d(7^d)-7=0`. Two further fixtures add the promised integers `+2^190` and `-2^190` to an exact zero identity. All chosen primes exceed `2^191`, so balanced reconstruction is unique and the script verifies the recovered integer exactly.

The division fixture is

`cube_root(2/(-3)) + cube_root(18)/3 = 0`.

Its denominator is negative in the first term but nonzero. The fraction-pair translator preserves sharing and implements the exact addition, product and quotient formulas from the proposed corollary. At an odd-root gate it uses `(root_d(A B^(d-1)), B)`. The real quotient of that pair is the unique odd root of `A/B`, even when `B < 0`. The script evaluates both the original divided circuit and this division-free translation, verifies the reduced denominator is nonzero, and compares their values at every prime.

## Admissible primes and nested evaluation

The sampler uses a fixed recorded seed, distinct 200-bit candidates congruent to `527 mod 840`, and explicitly rejects every candidate that fails `gcd(m,p(p-1))=1`, where `m` is the lcm of all written root degrees. The congruence already enforces convenient conditions for the small degrees, while the gcd test also handles the 91-bit degree without factorization. It invokes FLINT's proven `fmpz.is_prime` predicate, not its probable-prime predicate. No exported formal primality certificate is claimed.

For each root gate of degree `d`, the code computes `x^(d^(-1) mod (p-1))`, asserts the required gcd condition, and verifies that the result has `d`-th power equal to the gate input. The formula sends zero to zero. Every other operation uses exact integer modular arithmetic, and each actual division has its nonzero modular denominator checked. Output residues, integer reconstruction and the unit inverse relation are all asserted explicitly.

## Quadratic-field arithmetic and degree-24 roots

The quadratic field is represented by pairs `(a,b)` for `a+bi`, with `i^2=-1` and `p congruent to 3 mod 4`. Addition, multiplication and binary exponentiation use exact residues modulo `p`.

The square-root routine is distinct from the flat reviewer's Tonelli-Shanks implementation. If the imaginary part is zero, it takes a root either on the real axis or on the imaginary axis according as the real coordinate is a quadratic residue. For a nonzero imaginary part it uses the norm `a^2+b^2`. A square in this quadratic field has a square norm. After choosing a norm root `r`, exactly one of `(a+r)/2` and `(a-r)/2` is a nonzero square in the base field: their product is `-b^2/4`, a nonsquare because `-1` is a nonsquare and `b` is nonzero. The code selects that square, obtains `c`, and puts the other coordinate equal to `b/(2c)`. It then optionally negates the root and directly verifies its square. Thus the sign parameter permits either square root without an unverified formula assumption.

The 160-bit primes satisfy `p congruent to 47 mod 48`. Consequently the cube map of `F_p` is invertible, `p congruent to 3 mod 4`, and `v_2(p+1) >= 4`. The degree-24 routine first takes the unique cube root in `F_p`, then extracts three successive square roots in `F_(p^2)`, with a recorded sign at each stage. The two-adic order argument checked in the flat theorem guarantees existence for every prior sign choice. The routine verifies every square-root equation and finally verifies the 24th-power equation. This is done for bases two, three and five at each configuration.

For each triple of roots it evaluates the exact degree-576 resultants for `(D,a,b)=(24,2,3)` and `(24,3,5)` at the corresponding sum. The integral binomial-quotient verification of those resultants was performed by the separate oracle generator and replayed by another reviewer. Hence both resultants vanish at every chosen pair of roots, without a positivity or compatible-complex-embedding restriction. The script asserts the zero value and that adding one gives exactly `(1,0)`. Eight randomly chosen sign configurations are used per prime; no exhaustive enumeration of all sign triples is claimed.

## Limits and manuscript wording

These are explicit new replacement suites with complete serialized fixtures. They are not a replay of unavailable historical workbench fixtures. They test the exact modular core, arbitrary root choices, the division translation and promised integer reconstruction. They do not execute the prime proposition's asymptotic sampler with unspecified absolute constants or empirically establish a global complexity bound.

I also checked `root_checks/proposed_computation_paragraph.tex` against the finalized receipts for all suites. Its counts, bit lengths, exact quotient-oracle claim, normalization negative control and separate-replay statement are accurate. Its qualification that finite-field presentation enumeration is only a method for the small deterministic fixtures, with general polynomial complexity supplied by the cited algorithm, correctly separates the test implementation from the theoretical construction.
