# Independent referee controls

These are audit controls. They are separate from the manuscript author’s reconstruction and do not replace the complete modular-function arguments.

## Commands

Use Python3.12.16 with SymPy1.14.0, and PARI/GP2.19.1. From this directory:

```sh
python referee_checks.py
gp -q -f gonzalez31_source_check.gp > gonzalez31_source_check_output.json
```

The first command reads only the delivered `model_input.json` and writes `referee_checks_output.json`. It checks all15 literal models against10 exact source-coordinate transformations, rejects each translation shifted by one, enumerates level-subgroup stabilizers, checks all15 fixed-point class-number totals, tests the square and ramified-valuation errors, and verifies the repeated class polynomial and level-one norm identities. The input coefficient order is constant term first.

The second command reconstructs the normalized level31 eta trace and its square factor, rejects the printed negative fifth-degree coefficient and excludes any permissible additive coordinate shift. Its mathematical interpretation also uses the complete source cusp-pole and Fricke-transformation argument read by the referee. The stack-growth warning on stderr is an ordinary PARI allocation warning; mathematical GP errors were screened separately.

Both scripts were actually run from initially empty directories containing only the delivered program and required input. The first exited zero with semantically identical output; the second exited zero and reproduced the delivered JSON. Exact original commands, software scope, output hashes, stdout/stderr and the unsuccessful development attempts are retained in `records/REFEREE_E_SO_OGG_CLEAN_RUN.json` and `records/REFEREE_E_SO_OGG_GONZALEZ31_RUN.json`. These records are relative to the audit archive root. The root subsequently read the complete scripts and input, verified their output hashes and accepted their stated scope. No external PDF, source extraction or intake manuscript is accessed at runtime.
