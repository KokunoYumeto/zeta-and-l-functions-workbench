# Exact computation report for E_CXB_08_RIT

GPT-6 Astra Pro (OpenAI), 2 December 2026; separate mode and effort setting not exposed by the runtime. Run /root/p01_recursion; a separate instance, /root/p01_math, supplied the flat suite and polynomial oracles and checked the other implementations.

## Provenance and scope

The submitted paper has SHA-256 6c292848994fc358607f79a171acc6bda6fc420a0d5f5579f6c126a7d3125fd5. Its proofs were read before this work. Mathematical checks are targeted proof checks; new implementation and fresh execution are not described as blind independent mathematical re-proofs.

Before writing replacements, this reviewer inspected the complete 387-entry recursive tree of the cited workbench at commit d9f5b0a5f1572289bda1d7b0d83bdc8f1240b121, its branch and tag lists, and its catalogue metadata. No program or fixture list for these RIT experiments was identified. WORKBENCH_RECEIPT.json records the actual URLs and response hashes. This is a bounded, recorded search of the cited public workbench, not a claim that no historical program exists anywhere.

The original paper reported 144 flat tests, 36 deterministic bounded-integer tests, forty 200-bit-prime Ramanujan tests, and twenty-five 160-bit-prime degree-24 tests. Those exact historical inputs remain unrecovered. They are preserved here as historical assertions, not declared false and not counted as replayed. Under decision D009 the revised paper uses explicitly specified new fixtures. Every resulting number below is backed by code, serialized inputs, exact outputs, and execution receipts.

All arithmetic in the checks is integral, rational, finite-field, or finite-ring arithmetic. There are no floating-point algebraic oracles. Timings are observational metadata, not mathematical certification. Prime generation uses FLINT's proven fmpz.is_prime predicate, not its probable-prime predicate; no separately exported primality certificate is claimed. These suites check the modular evaluation and finite-ring recovery rules at explicit admissible primes. They do not implement or benchmark the theoretical X sampler with unspecified effective absolute constants.

## Completed suites

| Suite | Explicit instances and executions | Result |
|---|---|---|
| Flat normalization and reduction | 144 serialized fixtures at 8 proven 160-bit primes: 1,152 modular evaluations | PASS; separately checked and replayed |
| Deterministic local-ring recovery | Three fixtures for each D=1,...,12: 36 recoveries | PASS; separately checked and replayed |
| Nested odd roots and defined divisions | 12 serialized fixtures at 40 proven 200-bit primes: 480 modular evaluations | PASS; separate check and replay recorded in the accompanying receipt |
| Flat degree 24, arbitrary root choices | 25 proven 160-bit primes, eight root-choice triples each: 200 configurations | PASS; 600 root equations, 400 annihilating identities, 400 plus-one checks |
| Exact resultant oracles | Fourteen monic integer polynomials and full quotient-zero certificates | PASS; separately checked and replayed |

## Flat suite: separate implementation and replay

The flat suite was written by /root/p01_math. This reviewer read its complete source and separately executed it. The original source SHA-256 is a91d53f54750f2c1030be130fc65181c392d3eb740764631113f761da4bf04cf. Original and separate replay outputs and receipts are kept distinct under flat_math/.

The 144 fixtures consist of 112 characteristic-polynomial identities and plus-one perturbations; 16 dependent-radicand identities and perturbations; eight r=0 repeated-squaring cases; four small positive or cancellation examples; and four cases with binary degrees up to 105 bits. Characteristic polynomials are computed over exact integer multiplication matrices. A separate exact quotient-algebra Horner evaluation verifies each zero identity, so the oracle does not merely repeat the finite-field evaluation.

The normalization implementation refines by gcd, extracts maximal perfect powers, reconstructs the original radicands in the resulting primitive coprime bases, and then evaluates the normalized circuit. The finite-field root choices are checked by powering back. The expected failure of an intentionally unnormalized square-root dependency is retained as a negative control. The shared gate-list/output-index detail was checked: adding an unused plus-one gate does not change the earlier identity fixture's output index.

The eight primes are proven prime and satisfy all required degree and residue exclusions. All 1,152 evaluations passed. See flat_math/REPLAY_BY_RECURSION_RECEIPT.json for this reviewer's run, and flat_math/EXECUTION_RECEIPT.json for the separate author's final run.

## Exact polynomial oracles

For positive a,b and D, define

P_D(T)=Res_X(X^D-a,(T-X)^D-b).

Its roots are the sums of roots of the two binomials. Simultaneously multiplying both roots by a D-th root of unity shows P_D(T)=R_D(T^D), with R_D monic of degree D. The generator evaluates P_D at T=0,...,D using exact D-by-D multiplication determinants in Z[X]/(X^D-a). Rational interpolation at the distinct values T^D obtains R_D; it then checks integral coefficients, the leading coefficient, and the constant term ((-1)^D a-b)^D. A further determinant evaluation at T=D+2 is checked. Finally the complete polynomial P_D(X+Y) is reduced in Z[X,Y]/(X^D-a,Y^D-b), and its remainder is exactly zero.

The fourteen oracle entries are (D,a,b)=(D,2,3) for D=1,...,12 and D=24, together with (24,3,5). In particular the degree-24 tests use two degree-576 annihilating polynomials. No claim that these polynomials have been separately proved minimal is needed.

The generator was written by /root/p01_math, read completely by this reviewer, and replayed in a separate temporary directory. All coefficients and quotient-zero certificates passed. Source SHA-256: 3160df8f449c00220ea53a5e8b03106a28bd65dfb0126920d0b803ef0ed9e177. The archived oracle input SHA-256 is 3890cf3f82fbd5be02e2843d805703f4a8c66aff58609b9187084752a95aadc5. See POLYNOMIAL_ORACLE_REPLAY_RECEIPT.json.

## Deterministic local-ring suite

The original implementation check_deterministic_local.py was written by this reviewer. It uses standard-library Python only; its oracle coefficients are supplied as exact integers in polynomial_oracles.json. Its SHA-256 is 3b6df9240e959d70524556f3fbacdbd42dae8ca59014ab12aff855142351fd95. The separate instance read the whole implementation and replayed it successfully without overwriting the original outputs; see DETERMINISTIC_REPLAY_BY_MATH_RECEIPT.json.

For each D it chooses the least prime p not dividing D and computes f=ord_{D(p-1)}(p), with the D=1 case handled explicitly. The exact parameters are:

| D | p | f | Rank fD |
|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 |
| 2 | 3 | 2 | 4 |
| 3 | 2 | 2 | 6 |
| 4 | 3 | 2 | 8 |
| 5 | 2 | 4 | 20 |
| 6 | 5 | 2 | 12 |
| 7 | 2 | 3 | 21 |
| 8 | 3 | 4 | 32 |
| 9 | 2 | 6 | 54 |
| 10 | 3 | 4 | 40 |
| 11 | 2 | 10 | 110 |
| 12 | 5 | 4 | 48 |

For these small fixed fields, monic irreducible polynomials are enumerated and verified by the exact Rabin criterion. This finite-fixture construction is not presented as an implementation of Shoup's general asymptotic construction. The paper's polynomial-in-numerical-p guarantee is supported by Shoup's primary theorem, not by extrapolating these timings.

Root finding does implement small-characteristic deterministic trace splitting. The trace polynomials associated with an F_p-basis separate the simple roots of T^D-u; gcds with each trace value in F_p recover the linear factors. The program does not enumerate all p^f field elements. Digit-by-digit Hensel lifting checks coefficient divisibility and each lifted root equation. Arithmetic then takes place in the explicit monic quotient W_M[pi]/(pi^D-p), where W_M is the lifted unramified ring modulo p^(w+2). Every root is powered back, every output is checked to be scalar, and balanced reconstruction is compared with the exact promised integer.

There are three fixtures for each D. The first is P_D(beta_2+beta_3), whose exact value is zero. The second adds +2^w, with w=16+D. The third uses the dependent radicand 2^(D+1), the argument 2(beta_2+beta_3), the scaled polynomial 2^(D^2)P_D(T/2), and the value -2^w, with w=32+D. The zero cases use w=4+D. Thus the suite covers both recovery endpoints, actual ramified radicands, dependent input radicals, nontrivial residue fields, and D=1. All 36 cases passed.

## Nested and defined-division suite

The program check_nested_and_degree24.py was written by this reviewer after reading the submitted arguments. It serializes every circuit as a topologically ordered gate list; large powers are repeated-squaring DAGs. Forty distinct proven 200-bit primes are generated deterministically from the recorded seed, constrained to 527 modulo 840 and checked against the lcm of all written odd degrees. They exceed 2^191.

The twelve fixtures are:

1. For t=cube_root(2), cube_root(9(t-1))-(t^2-t+1)=0.
2. The preceding expression plus one.
3. The negative-radicand version cube_root(9(1-t))+(t^2-t+1)=0.
4. The seventh root of fifth_root(-32)+2, testing a computed zero radicand.
5. cube_root(t^3)-t, testing relative-degree collapse.
6. cube_root(cube_root(2))-ninth_root(2).
7. cube_root(fifth_root(-243)^3)+3.
8. The nonzero unit t-1; the inverse witness is t^2+t+1.
9. root_d(7^d)-7 for d=2^90+1, a 91-bit written degree.
10. The first zero identity plus 2^190, with exact balanced recovery.
11. The first zero identity minus 2^190, with exact balanced recovery.
12. cube_root(2/(-3))+cube_root(18)/3, testing the new defined-division corollary and a negative denominator.

The cubic relation and unit witness are also checked directly in the exact quotient Z[t]/(t^3-2). Every modular root is powered back. The division fixture is additionally translated to an integral division-free numerator/denominator DAG by the proposed fraction-pair formulas, evaluated independently of the direct division gates, and checked to have a nonzero denominator and the same quotient. All 480 evaluations passed. The full circuits, primes, and root choices are in nested_and_degree24_fixtures.json; all residues are in nested_and_degree24_results.json.

## Degree-24 root-choice suite

Twenty-five distinct proven 160-bit primes are chosen in the class 47 modulo 48. In F_p[i], i^2=-1, the program first takes the unique cube root in F_p and then three square roots, with independently recorded sign choices. Its square-root routine uses an explicit norm formula in the quadratic field; it is distinct from the separate flat suite's Tonelli–Shanks implementation. Every intermediate square equation and final 24th-power equation is checked exactly.

For each prime, eight root-choice triples are generated for bases 2,3,5. Both exact annihilating identities P_{24,2,3}(y_2+y_3)=0 and P_{24,3,5}(y_3+y_5)=0 are evaluated, along with their plus-one perturbations. This gives 200 configurations, 600 final root equations, 400 zero identities, and 400 nonzero-one identities, all passing. Configurations means executed root-choice triples; no claim that every possible root choice was enumerated is made.

The script SHA-256 is 40e34ca7ed5aef1067a6a5b6c63031f174dfc564b3fcdb1dafcd41a56096903e. NESTED_DEGREE24_EXECUTION_RECEIPT.json records this reviewer's completed run. The separate instance's receipt records its targeted code check and replay.

## Limits and connection to the proofs

These computations validate the exact instances and implementation steps described above. They do not prove a complexity classification by experiment. The universal claims are supported by the separately checked order injection, compatible local embeddings, norm bounds, prime-distribution argument, and finite-rank construction. The computations particularly exercise dependencies that arbitrary finite-field root choices could mishandle without normalization, nested zero/negative inputs, large binary degrees, denominator signs, and ramified local-ring arithmetic.

Historical-input absence is the only reason the original counts are replaced. No numerical disagreement with an identified historical test was observed. All new programs, inputs, outputs, receipts, and portable replay instructions accompany the revised paper; downloaded papers and unchanged attached manuscript files are excluded from that companion.
