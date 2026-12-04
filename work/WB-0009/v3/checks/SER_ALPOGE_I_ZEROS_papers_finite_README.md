# Finite-data computations

AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 1 December 2026. CC0 1.0.

## Reproduction

The four programs are standalone Python files. The current-run environment was Python 3.12.14, python-flint 0.9.0, FLINT 3.6.0. All nonstandard numerical operations use python-flint; all other imports are from the Python standard library. No zero ordinates, previously computed matrix entries, external data tables, or downloaded certificate outputs are inputs.

From a directory containing the four programs, run:

```sh
python3 SER_ALPOGE_I_ZEROS_papers_verify_arithmetic.py 6
python3 SER_ALPOGE_I_ZEROS_papers_verify_heat_minors.py
python3 SER_ALPOGE_I_ZEROS_papers_verify_detection_constants.py
python3 SER_ALPOGE_I_ZEROS_papers_verify_forward_heat.py
```

The adjacent output files are the actual stdout of successful current-run executions. Each mathematical program has been executed in a newly created empty directory. After the last scalar addition, the translated-unitary quadratic control, the scalar program was copied alone and rerun successfully. After adding strict outward-ball comparisons at the prime-power cutoff, the arithmetic program was copied alone and all six levels were rerun successfully. The new forward-heat program was also copied alone to a fresh directory and passed. The local heat-minor program subsequently received only a correction of the model-name comment; its mathematical code did not change.

## Arithmetic certificate

The arithmetic program uses 430-bit ball arithmetic, certified analytic integration with relative and absolute tolerance 2^-420, and exact rational upper-bound comparisons. It generates prime powers independently by sieving. It obtains scalar trace moments from the ball Taylor expansion of xi at 1/2, evaluates the finite Weil entries, compares kernel formulas, and checks reflection identities.

Exact reflection separates the 766-dimensional problem at N=6 into two 383-dimensional real Gram blocks. Interval inversion and blocked inverse-residual multiplication certify the same full matrix, not a smaller approximation. Its even trace is twice the trace of the corresponding block product. Residuals are required to be below 10^-70 at every level. The N=6 run enclosed D_(6,3) below 2.309270917e-12 and the original-basis Gram lower bound above 7e-17. Six strict rational height comparisons, the operator norm bound, and the separation bound pass. A deliberately false negative trace-defect bound is rejected at each level.

Earlier full-matrix clean replays exceeded the shared environment's memory limit and were terminated. They were not counted as passes. The exact parity reduction repaired that implementation issue; all levels 1 through 6 then passed in the clean-directory run at the original 430-bit precision. No outside cache was deleted by these programs.

## Exact local heat determinants

The heat-minor program constructs exp(-t D^2) of an endpoint polynomial directly, obtains its Newton sums from coefficients, evaluates integer moment determinants, and reconstructs their time polynomials by exact finite differences. It verifies all 66 integer partitions of total degree 1 through 8, comprising 416 principal moment determinants, against the independently stated order and leading-coefficient formulas. One additional evaluation point outside each interpolation set checks the degree/recurrence computation. It verifies the first negative-minor slopes and rejects a deliberately wrong first coefficient. The final output gives the complete degree-four examples (1,3) and (2,2).

## Scalar constants and adverse controls

The scalar program uses 256-bit outward balls for the Taylor coefficient p0, the 193-prime-power logarithmic-derivative bound with integral tail, the rational small-time cone margins, and the global-detection comparisons. It also checks exact rational double-root Jensen models on both sides of aN=x^2/8, the conjugate-pair symbol threshold, the sharp selfadjoint block constant, the strict Fejér integer threshold, and the non-PF2 quadratic whose square is PF2.

The Platt–Trudgian height 3e12 and the published CGL pair-test optimization are external mathematical inputs. This run checks the scalar consequences of those inputs, not either external computation. The programs do not constitute a formalization of the manuscript in a proof assistant.

The final translated-unitary control starts from the exact heat polynomial of a double pair at ±3. It computes the angular scales of both the original and the translated quadratic alphabets at a=10^-8 and 10^-10. Their ratio tends to 2, and the translated threshold tends to 3/(4√2), including the exact endpoint factor 1−β=1/2. The control rejects the untranslated threshold for the unitary rank.

## Forward-heat algebra

The forward program needs only Python's standard library. It constructs exp(−tD²) of three endpoint polynomials directly at three rational times, including multiple endpoint zeros, and extracts logarithmic moments without solving for roots. It checks all eight displayed moment equations in each case: 72 exact identities. Each is compared with a deliberately wrong coefficient, which is rejected.

An independent two-point probability model V=1±h has exact mean one and variance h². Extraction of its h² coefficient checks 29 entire-series coefficients of the first correction and rejects replacing 1/4 by 1/2. The program also computes all 78 top-right minors in dimensions 2 through 13 as exact rational determinants, independently recomputes them after coefficient scaling by (7/3)^k, and checks q1=n(2n−1)(4n−3). A separate ordered geometric-weight model illustrates the conserved-mass obstruction and the sharp general lower bound 1/2. That model is explicitly not claimed to be a heat-zero family.

These controls check finite algebraic identities and examples. They do not numerically certify an infinite-time asymptotic remainder; the complete analytic tail and remainder estimates are in the paper.
