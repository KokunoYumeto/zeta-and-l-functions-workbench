# Exact finite checks for E_SO_SELMER

This directory contains six self-contained programs and their saved results for *Marked cubic twists realize prescribed pairs of three-primary Tate–Shafarevich groups, after Koymans–Smith and Wu–Zhu*. The first four programs below are named in the manuscript's Method note. The fifth is a supplementary program preserved from the independent statement-led reconstruction. The sixth is a separate postfreeze convention-reconciliation program, written after comparison with the target was authorized.

## Environment and execution

The recorded clean runs used **Python 3.12.16** and **SymPy 1.14.0**. Three programs require SymPy: check_from_definitions.py, independent_statement_checks.py, and p05_comparison_checks.py. The other three use the Python standard library alone.

Run these commands from this directory:

~~~bash
python3 -I check_from_definitions.py
python3 -I check_height200.py
python3 -I rerun_attached_example.py
python3 -I referee_cochain_controls.py
python3 -I independent_statement_checks.py
python3 -I p05_comparison_checks.py
~~~

Each program runs without command-line arguments and reads no companion data files. The first five write their checked results to standard output. The sixth writes p05_comparison_checks.json next to its program file and prints the output path followed by a success message. The -I option uses Python's isolated mode; the declared installed dependency remains available.

The audit started each run with **only that program present in an otherwise empty working directory**. clean_reruns.json records the actual interpreter path, program hashes, directory contents before and after, timestamps, zero exit codes, empty standard error, and result hashes. The four primary outputs matched their initial runs; the independent supplement matched its frozen output. The postfreeze comparison run on 7 December 2026 at 00:50:24 UTC created p05_comparison_checks.json, whose bytes matched the saved expected JSON. Its clean-run record is also preserved separately as records/p05_postfreeze_clean_rerun.json. Expected files in this directory match the recorded result hashes.

For example, after a run, the output can be checked byte for byte:

~~~bash
python3 -I check_height200.py > check_height200.actual.txt
cmp check_height200.expected.txt check_height200.actual.txt
~~~

Use the corresponding expected file in the table for each of the first five programs. For the sixth, compare its generated JSON file instead of redirecting standard output:

~~~bash
python3 -I p05_comparison_checks.py
cmp p05_comparison_checks.expected.json p05_comparison_checks.json
~~~

The path printed by the sixth program depends on its location, so its standard-output bytes are not the portable expected result. The expected files are comparison artifacts, not program inputs.

## Programs and checked assertions

| Program | Dependency | Saved output | Scope |
|---|---|---|---|
| check_from_definitions.py | SymPy | check_from_definitions.expected.txt | Exact diagonal-cubic local oracle on all 81 pairs of three-adic cube classes; isogeny, triplication, differential, rational-point and torsor identities; finite matrix and governing-group checks; negative controls. |
| check_height200.py | Standard library | check_height200.expected.txt | Both finite descent matrices on all 48,925 reduced parameters of height at most 200, with 11,538 distinct positive cube-free D and 97,850 rational Kummer-class checks. |
| rerun_attached_example.py | Standard library | rerun_attached_example.expected.txt | Reproduction of the attached empty-block example and all 98 admissible tuples with a,b at most 3000; every tuple has the asserted point identity and Selmer dimensions (0,2). |
| referee_cochain_controls.py | Standard library | referee_cochain_controls.expected.txt | Independent checks of a 54-element abstract governing group, its central coboundary, cup differential and inert-coordinate normalization. |
| independent_statement_checks.py | SymPy | independent_statement_checks.expected.json | Supplement from the frozen reconstruction: 18 illustrative local representatives, the two moving-matrix kernels, and explicit rank-one and rank-two prime examples. |
| p05_comparison_checks.py | SymPy | p05_comparison_checks.expected.json | Separate postfreeze check of norm-map and translation conventions, rank-two row/basis changes, torsion and D=6 examples, the empty-block point, and the rank-two parameter denominator degree. Writes p05_comparison_checks.json. |

### Checks from the definitions

The local oracle starts with the diagonal cubic. It removes cube factors, handles valuation residues, and uses primitive solutions modulo 27 together with the stated lifting criterion. It compares all 81 input class pairs with the local-image table. This is stronger than treating the existence of an arbitrary primitive zero modulo 9 as sufficient.

The same program checks the curve equations, isogeny compositions, triplication and differential identities, the finite-field obstruction used for nine-torsion, the two rank-two point products, the marked parameter relation, and the norm-torsor coordinate change and order-three translation. It also checks the rank-three local matrix and the equality of its kernel with the displayed rational Kummer span.

Its controls reject a modulo-nine false positive, a corrupted marked Kummer exponent, an unnormalized inert central coordinate, and the missing square in the printed Cohen–Pazuki verification. For the latter, the printed unsquared expression gives -1 while the corrected square gives 4. This is an external typographical-error control; the theorem and the manuscript's correctly squared model remain valid.

### Height-200 enumeration

The parameter set consists of reduced rational numbers a/b with positive b, height max(|a|,b) at most 200, and a/b different from 0 and 1. The program evaluates both matrices, checks the rational Kummer classes, and reports the dimension histogram. Separate known-case controls give dimensions (1,0) for D=1 and (0,2) for D=6.

This program is a **new audit computation**. The unavailable original historical executable or log was not recovered. Evaluating a descent matrix does not by itself compute a Mordell–Weil rank or a full Tate–Shafarevich group; those conclusions use the written descent and pairing arguments.

### Attached example

The example uses a=11, b=191 and the third prime 27000a+b. The complete bounded family check reproduces all 98 admissible empty-block tuples with a,b at most 3000. A changed congruence provides the reported dimension control.

The script preserves the historical header crediting Claude Opus 5.5 at effort max on 5 December 2026 and adds the current reproduction attribution. That header records provenance; it is not a claim that the current auditor observed the historical execution.

### Referee cochain controls

The independent group program checks 2,916 ordered pairs for the central coboundary, 157,464 ordered triples for associativity and the cup differential, and all 27 inert conjugation normalizations. It rejects 12 false raw-coordinate instances and 18 instances that omit the required normalization of the squared inert element.

These are abstract finite group and cochain checks. They do not certify existence of the number fields, local Selmer conditions, reciprocity, or a global Cassels–Tate pairing.

### Independent reconstruction supplement

The fifth file is the byte-identical program supplied from the frozen statement-led reconstruction. Its separately recorded clean rerun matched the frozen output. It does not import the target proof, another source folder, or any other agent record.

Its local search uses 18 representatives 3^e u, with e=0,1,2 and u in {1,2,4,5,7,8}, and searches integer witnesses in the displayed finite range. These illustrative searches are distinct from the exhaustive 81-pair diagonal-cubic test in check_from_definitions.py. It exhaustively compares the displayed finite moving-matrix kernels with their proposed spans and finds one explicit prime example for each construction. It does not replace the infinite-family existence or counting arguments.

### Postfreeze convention reconciliation

The sixth program was written after target-comparison authorization. It is separate from the frozen independent reconstruction and does not modify that reconstruction or its program.

It checks polynomial identities relating the two norm-torsor maps to the order-three translation and negation maps, and their transforms under the cubic coordinate permutation. The semilinear-descent interpretation of the resulting point-cocycle signs is part of the written comparison; the program verifies the underlying coordinate identities.

It also verifies the changes from the independently reconstructed rank-two descent/Kummer rows to the target conventions, the zero matrix product and two nonzero minors modulo three, the torsion-cubic values modulo five, the D=6 point and cube class, the empty-block prime and marked-point identities, and the rank-two parameter's denominator degree.

The program creates p05_comparison_checks.json beside its own source. Its clean run exited with code zero, empty standard error, and generated JSON SHA-256 40e392ed2f4919c68056c736888aed3a1dda258ec56b7c3ca999909abb85a1b7, exactly matching the delivered expected file. It is a reconciliation check, not independent evidence produced before proof exposure.

## Provenance and proof boundary

The current audit programs and clean reproductions were prepared or run by GPT-6 Astra (OpenAI), ChatGPT Pro mode; the runtime does not expose its reasoning-effort setting. The supplied historical example attributes its earlier work to Claude Opus 5.5 (Anthropic), effort max. The manuscript also records earlier introductory work by Claude Fable 5.2 (Anthropic), effort max.

The general claims rely on the written proofs and their explicitly cited external theorems. Finite tests do not establish global reciprocity, the governing-field construction, the prime asymptotics, all completion/localization assertions, or the autumn analytic/BSD theorems. The two October preprints are external background; their exact statements and applications were checked, but their complete upstream proofs were not re-proved.

No local formalization or proof-assistant verification was performed. No human has checked the mathematics or text.

## Integrity

| Program | SHA-256 | Saved-result SHA-256 |
|---|---|---|
| check_from_definitions.py | d91c3f9d982cf15c58e88ea14f54bbb2f1856d9a26e47c5db7ab530b398d54b0 | 93b6195f413783a8ff7135aa69a05d2b839700bc188f09051c4158e45c8f26a5 |
| check_height200.py | 0a741e17bfa4b26b7923c65daf9660ccb2ec66094e0366882741438aba0f31fa | aed78041ee68c184967b15356f8bc7769beb432c993b4ac0faab1d87a9ac6cdc |
| rerun_attached_example.py | a776ff5a477ccd260522e2827e5445de95a073ab6f8cd7df16d9292dc9ba446e | ec90dada7ba4b8badc46684bef904416d53dc8177b08dae9cb88f6f04d236b60 |
| referee_cochain_controls.py | 8ad651949f4f1f7a6d626d68461ac3711d5e225ce094dc8dbf23bccfec99d135 | 8ac55b7e9d7ea616cd778634ee7ef9389f6d38e0f86092c96052cb860c933b2b |
| independent_statement_checks.py | 882dda45b532562fc1b63b381fbdbe19bec7851536b94c36b46c7e505868dc87 | e72daf584f3d7c7f9d49e8b3a5c5012a641a604bb9070beee99150619ce47326 |
| p05_comparison_checks.py | 4dc2fbb340672636ae030b14eb97597b76ecb13f0f52e7bda338627c4568ae33 | 40e392ed2f4919c68056c736888aed3a1dda258ec56b7c3ca999909abb85a1b7 |

The full six-program run receipt is clean_reruns.json. The saved-result hashes above are hashes of the delivered expected files: standard output for the first five programs and generated JSON for p05_comparison_checks.py. They match the corresponding recorded clean results. The source and PDF hashes are pinned in the final source receipt and deposit sheet; the later documentation supplement preserves that initial receipt and records the sixth program and final referee approval.
