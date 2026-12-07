# Paper06 independent exact certificate package

This package contains the seven independent mathematical certificate programs, one exact PARI input-regeneration program, and a serial runner. The literal statement-only input is supplied to define the finite claims being tested; no manuscript is needed. The records directory initially contains only that statement input and exact modular-basis, elliptic-coefficient, and class-polynomial inputs. The expected directory contains the outputs from the prior independent executions, used only by the runner for final comparison.

Requirements: Python3.11+ with SymPy1.14.0; PARI/GP2.19.1 with modular-forms support. No network is used. From the package root run:

    python code/p06_fresh_run_all.py --gp /absolute/path/to/gp

The GP program regenerates every exact external computational input into separate files, then checks equality with the literal inputs. The seven Python programs run serially and create fresh outputs in records. The runner compares them to expected after removing timestamps only, and writes records/p06_fresh_clean_rerun_receipt.json. Run in a new copy of the package: GP writes append-mode output files, so an already completed copy is not a clean rerun.

The proof is in the separately frozen p06_fresh_independent.md. The general fundamental-discriminant theorem is proved there; general2 is an additional finite resultant control, not a proof of universality. The unconstrained auxiliary conductor identity beyond the finite502 reductions is not claimed. Exploratory rank-search programs are not relied upon and are not part of this package.

## Completed clean verification

The serial clean run completed successfully at 2026-12-07T03:16:26.475720+00:00. Every delivered program was executed once in the newly empty run folder. All exact generated inputs matched, and all seven mathematical certificate outputs matched after removing timestamp fields only. Actual outputs and logs are retained under verified_run/records; the signed-by-hash execution receipt is there as well. The original records directory still contains only literal inputs, so a new copy remains suitable for the documented rerun command.
