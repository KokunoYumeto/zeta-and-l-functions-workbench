# GPT-6 Astra Pro — E_CXB_08_RIT reproducibility companion

GPT-6 Astra Pro (OpenAI), 2 December 2026; separate mode and effort setting not exposed by the runtime. Original review programs and data are supplied under CC0, consistent with the paper. Programs written by separate reviewing instances retain their authorship comments and receipts.

## Replay all computations

Use Python 3.10 or later with python-flint installed. The review used Python 3.12.16 and python-flint 0.9.0; the actual runtime details are recorded in the execution receipts. If the dependency is not already available, install it before going offline:

```bash
python -m pip install python-flint==0.9.0
```

From this directory, or by supplying an absolute path to the script, run:

```bash
python run_all.py --output /tmp/rit-fresh-replay
```

The output directory must not already exist. The runner first verifies MANIFEST.sha256 when present, then copies the programs to the new directory, executes all four programs without network access, and compares every mathematical datum with the archived outputs. It preserves the archived files. Elapsed times and runtime-version metadata may vary; all exact coefficients, fixtures, primes, residues, root choices, ring coordinates, and counts must agree. A fresh REPLAY_RECEIPT.json and per-program stdout/stderr files are saved in the selected directory.

The companion's PORTABLE_REPLAY_RECEIPT.json records a successful execution of this runner from the packaged directory. It records a replay of the programs, not a second independently written implementation of every algorithm.

## Programs and data

| Program | Inputs and outputs | Scope |
|---|---|---|
| generate_polynomial_oracles.py | polynomial_oracles.json | Fourteen exact resultant polynomials, determinant checks, and full integral quotient certificates |
| flat_math/check_flat.py | flat_math/flat_fixtures.json; flat_math/flat_results.json | 144 flat fixtures at eight proven 160-bit primes, 1,152 evaluations |
| check_deterministic_local.py | polynomial_oracles.json; deterministic_local_results.json | 36 exact finite-ring recovery cases for D=1,...,12 |
| check_nested_and_degree24.py | polynomial_oracles.json; nested_and_degree24_results.json | 480 nested evaluations and 200 degree-24 root-choice configurations |
| run_all.py | All archived files | Portable replay and exact-data comparison |

nested_and_degree24_fixtures.json separately serializes the nested circuits, prime lists, and all degree-24 sign choices. The deterministic output serializes its 36 input descriptions, field presentations, coefficients, chosen roots, precision, and full result coordinates. The flat fixture file contains every gate list and exact oracle. Seeds and candidate counts are recorded, so prime lists are reproducible; accepted primes use the proven FLINT fmpz.is_prime predicate.

Each individual program can also be run with Python, but it writes its result files beside itself. For an exploratory run, copy the required program and input JSON files to a fresh directory first, or use run_all.py. check_deterministic_local.py requires only standard-library Python once the oracle JSON is present. The other computation programs use python-flint for exact integer matrices or proven primality.

## Meaning of the results

COMPUTATION_AUDIT.md explains all algorithms, fixtures, exact oracles, and limits. It preserves the original 144/36/40/25 historical claims and records why they were not described as replayed: the original programs and input lists were not found in the cited workbench at the inspected commit. WORKBENCH_RECEIPT.json records that inspection. These are new explicit replacement suites.

The checks exercise the modular and finite-ring evaluation rules; they do not implement the asymptotic prime sampler with unspecified absolute constants. The deterministic small-field presentation search enumerates the fixed small fixtures and verifies irreducibility. The general polynomial-time claim is supported by the paper's cited Shoup algorithms, not by extrapolating that enumeration.

The original and separate replay receipts remain distinct. In particular, the flat implementation and resultant generator were supplied by /root/p01_math and checked and replayed by /root/p01_recursion; the deterministic and nested/degree-24 programs were supplied by /root/p01_recursion and checked and replayed by /root/p01_math. Detailed separate code-check reports are included. No downloaded research papers, books, scans, binaries, or unchanged attached manuscript copies are included.
