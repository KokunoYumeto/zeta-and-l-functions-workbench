# Post-freeze comparison controls

These programs were written after the independent reconstruction was frozen and accepted. They compare only the authorized comparison manuscript data against the existing independent definitions. They do not form part of the pre-freeze independence claim.

Runtime: Python3 with SymPy1.14.0. Commands, run serially from this directory:

```sh
python code/p06_fresh_comparison_controls.py
python code/p06_fresh_arithmetic.py
```

The initial clean directory contained only the two programs, the original statement-only input, and literal comparison inputs. The checker verifies all952 admissible orientations, the canonical502 choices and34 nonzero corrections, four level-one raw coefficient rows,121 CM rows, the quartic covariant identity, mod32 and mod17 congruences, all five alternate finite-field doubling and fiber certificates, and containment of the independent derivative intervals. It uses no manuscript source file at runtime.

The imported arithmetic module is the already delivered independent program, byte-for-byte identical to its portable version. Both executable programs were separately run once with all assertions passing; actual commands, exit codes, stdout and stderr are in clean_rerun_receipt.json. Full exact outputs are in verified_run/. The literal derivative intervals are previously certified independent outputs; this checker checks containment, not their recomputation.
