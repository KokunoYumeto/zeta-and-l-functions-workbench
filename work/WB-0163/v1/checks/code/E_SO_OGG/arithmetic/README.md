# Arithmetic reconstruction for paper 06, E_SO_OGG

This directory reconstructs the numerical and exact arithmetic used in the conic, level-17, modular-symbol, higher-genus rank, and local-solubility sections of the submitted manuscript. The input is the explicit polynomial and witness data in `input_data.json`; no historical certificate, network request, or manuscript parser is needed to run it. Its manuscript SHA-256 is recorded in that input.

## Run

Requirements are Python 3, SymPy, mpmath, and PARI/GP with the modular-form and modular-symbol functions. The checked runtime was Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0, and PARI/GP 2.19.1. The interval precision is 125 bits. A PARI executable need not be on `PATH`:

```bash
GP_EXEC=/absolute/path/to/gp python reproduce.py --out /absolute/path/to/empty-output-directory
```

The destination must not exist or must be empty. `reproduce.py` records the runtime versions, executes each stage, checks its exit status and GP error output, then runs the inventory and adverse-control checks. The higher-derivative stage is the longest part and processes one level at a time to limit memory use. Each stage has its own output log. A successful run ends with `ALL ARITHMETIC CERTIFICATES REPRODUCED` and produces `checks_summary.json` with `status: PASS`.

## Programs and evidence

| File | Work performed | Principal output |
|---|---|---|
| `input_data.json` | Explicit 15 branch polynomials, 122 level-17 abscissas, 52 rank-zero empty parameters, and five rank-one finite certificates | Immutable input |
| `exact_arithmetic.py` | Fundamental discriminants; Hilbert tests; all rational witnesses; quartic invariants and covariant identity; finite doubling and projective-fiber tests; torsion bounds; independent local disc trees | `exact_arithmetic.json`, `local17.txt`, `discriminants500.txt` |
| `modular_symbols.gp` | Exact central modular symbols, winding spans, conic points and parametrizations, higher-genus Jacobian torsion bounds | `central_symbols.tsv`, `symbol_spaces.txt`, `winding.tsv`, `conic_parametrizations.tsv`, `conic_obstructions.tsv`, `higher_torsion.tsv` |
| `fourier_coefficients.gp` | Exact elliptic and newform Fourier coefficients and defining number fields | `coefficients17.json`, `newform_fields.tsv`, `coefficients_P_J.txt` |
| `finite_crosschecks.gp` | Independent curve zeta factors versus Hecke determinants; wrong-sign and zero-symbol controls | `curve_euler_crosschecks.tsv`, `gp_adverse_controls.tsv` |
| `rigorous_derivatives.py` | Directed interval bounds for five elliptic derivatives, 3,938 higher-genus first derivatives, and 55 second leading coefficients | `derivatives17.json`, `higher_derivatives.json`, `real_embedding_isolations.json` |
| `check_results.py` | Complete inventories, exact endpoint positivity, strict printed bounds, partitions, torsion gcd steps, and deliberately corrupted controls | `checks_summary.json`, `output_hashes.json` |
| `reproduce.py` | Runs all stages in the empty destination | Runtime receipt and logs |

The expected/ directory contains the actual output of the completed final isolated run, including all exact Fourier coefficients: 35 files totaling 5,608,542 bytes. Every hash in its output_hashes.json was checked after all stage logs closed. The final process returned zero. Its non-log data/metadata outputs are byte-identical to the earlier successful isolated run. Logs contain elapsed times and are not intended to be byte-identical across machines.

## Conventions needed to read the certificates

* The counts of 307 discriminants at bound 500 and 1,219 at bound 2,000 include `D=1`. There are 1,218 nontrivial discriminants at bound 2,000. For even fundamental discriminants the squarefree representative is `d=D/4`; otherwise it is `d=D`.
* Polynomial coefficient vectors are ordered from highest degree to constant term. Fourier coefficient vectors in a number field are ordered from constant term upwards in the field generator. The file names identify the level and the newform orbit.
* A central-symbol row is `p|D|nonzero_component_dimension|root_sign|exact_symbol_vector|projection_A_rank|projection_B_rank`. The last two columns are used only at level 71. `symbol_spaces.txt` records the exact matrices and characteristic polynomials that fix these coordinates.
* A winding row is `p|genus|generated_dimension|forced_complement_dimension`.
* A conic point row is `p|D|point_vector|parametrization_matrix`. Its matrix sends `[s^2,s*t,t^2]` to a point of `X^2-dY^2=4*p^(12/(p-1))*Z^2`. It has rank three. A conic obstruction row gives `p|D|obstructing_prime`.
* A torsion row is `p|D|final_gcd|[[q,Jacobian_order,running_gcd],...]`. Only odd good primes are used; full rational torsion injects at these primes.
* Every analytic enclosure records both human-readable decimal approximations and **exact binary endpoints**. A tuple `[sign,mantissa,exponent,bitcount]` denotes `(-1)^sign * mantissa * 2^exponent`; the bit count is informational. The exact endpoints are the authoritative certificate.
* `derivative_order=2` encloses `L''(1)/2`, not `L''(1)`. It is used only after exact modular symbols and the functional equation establish the lower vanishings.

## Expected totals

The conic tests give 1,081 parametrized curves and 454 local obstructions. At level 17 there are 180 locally soluble parameters, partitioned into the trivial parameter, 122 nontrivial rational witnesses, 52 empty rank-zero torsors, and five empty rank-one torsors; 1,039 other parameters have a local obstruction. The seven higher-genus levels have 7,344 nontrivial real-embedding/twist pairs: 3,351 of analytic order zero, 3,938 of order one, and 55 of order two. All 979 nontrivial rank-zero higher-genus point sets are excluded by torsion/gap certificates, with the final prime at most 43. The positive-genus local classification has 1,839 obstructed and 1,231 everywhere locally soluble rows. All 25 primes through 97 satisfy the asserted winding-dimension comparison. Sixty independent comparisons of Jacobian orders from curve zeta factors and Hecke determinants agree.

The mathematical interpretation, exact hypotheses of the rank theorems, limits of the order-two conclusions, source versions/pages read, and the final clean-run receipt are in `records/p06_arithmetic_review.md` and `records/p06_arithmetic_sources.md`. This package establishes neither a strong BSD formula nor the order of a Tate–Shafarevich group. An empty locally soluble level-17 curve gives a class of exact order two in that group.
