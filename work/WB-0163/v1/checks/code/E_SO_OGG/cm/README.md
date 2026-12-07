# Exact modular models and CM certificates

Run `python3 reproduce.py --gp /absolute/path/to/gp` in a copy of this directory.
The recorded environment is Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0 and
PARI/GP 2.19.1. No network access or manuscript is needed. The input JSON
contains only the fifteen asserted polynomial coefficient vectors and the121
CM table rows, with the source hash for provenance.

The first stage reconstructs normalized modular coordinates and endpoint
polynomials from modular cusp forms or eta quotients. The second performs all
1800 exact rational elimination tests and compares all121 roots, discriminants
and squareclasses. The third independently recovers the42 class polynomials
from reduced primitive forms and outward interval evaluations of the j-series
at110decimal digits with90terms and an explicit tail enclosure. The fourth
evaluates all952 admissible orientations of502 CM pairs using exact Hilbert
symbols, ideal counts, conductor corrections and Hecke recurrences, and handles
the remaining3pairs through symbolic levelone norm identities.

Expected counts:15models,42class polynomials,1800eliminations,121CM values,
184fundamental pairs,505total differences,952orientations,65orientations with
a nonzero conductor correction, and34such pairs after the manuscript's
least-conductor/least-coordinate selection. Deliberately false coefficient,
normalization, conductor and ramified-valuation controls must be rejected.

These computations do not prove the modular-form construction, completeness
of the class-number-one/two order lists, or the general theta-lift identity.
Those are separately checked mathematical/source obligations. The output files
give complete exact finite certificates; the audit records give the independent
source/proof reviews and isolated-run receipt.
