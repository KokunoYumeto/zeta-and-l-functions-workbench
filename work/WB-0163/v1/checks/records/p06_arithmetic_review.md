# Paper 06: independent arithmetic reconstruction and proof review

**Status: PASS — complete isolated reproduction and final package verified.** The final process exited with code zero after all seven stages passed in 506.71 seconds. All 35 generated files were copied into the deliverable, and every recorded output hash was verified after the logs closed. All 27 non-log data/metadata outputs are byte-identical to the first successful isolated run. The actual command, runtime versions, eight frozen input hashes, stage timings, previous unsuccessful attempts, and verified output manifest are recorded in p06_arithmetic_clean_receipt.json. There is no outstanding arithmetic gate in this assignment.

**Scope and identity.** This is the arithmetic review of the conic section and Sections 9–12 of E_SO_OGG, performed by GPT-6 Astra in ChatGPT Pro mode. The execution interface does not expose a reasoning-effort setting. It covers computations and the proof steps turning them into the stated point-set decisions. It does not duplicate the parent review of the modular models, CM elimination, or 505 CM differences. No manuscript or global audit file was edited. No isolated reviewer's files were opened.

The examined manuscript is WAITING/papers/06_E_SO_OGG/source/paper.tex, SHA-256 0da0bc62eabb832f208e40a9bc250e24f2e4534a58601cca62674a5763438b71. The explicit input is frozen in code/E_SO_OGG/arithmetic/input_data.json. The reproduction uses Python integer/rational arithmetic, SymPy exact algebra, PARI exact modular symbols and modular forms, and directed mpmath interval arithmetic. It does not consume any historical certificate or claimed prepublication run. The separate source journal identifies exact versions and pages actually read.

## 1. Results and accounting conventions

No arithmetic discrepancy was found in the assigned assertions. The exact counts are:

| Assertion | Reconstructed result |
|---|---:|
| Fundamental discriminants of absolute value at most 500, including 1 | 307 |
| Fundamental discriminants of absolute value at most 2,000, including 1 | 1,219 |
| Nontrivial discriminants at the latter bound | 1,218 |
| Level-17 everywhere locally soluble parameters, including 1 | 180 |
| Level-17 parameters with a local obstruction | 1,039 |
| Nontrivial level-17 rational witnesses | 122 |
| Locally soluble empty level-17 torsors of Jacobian rank zero | 52 |
| Locally soluble empty level-17 torsors of Jacobian rank one | 5 |
| Soluble conics with explicit rational parametrizations | 1,081 |
| Conics with certified local obstructions | 454 |
| Primes at most 97 checked in the winding calculation | 25 |
| Nontrivial higher-genus embedding/twist pairs | 7,344 |
| Higher-genus order-zero / order-one / order-two pairs | 3,351 / 3,938 / 55 |
| Nontrivial higher-genus rank-zero point exclusions | 979 |
| Positive-genus locally obstructed / locally soluble rows | 1,839 / 1,231 |
| Independent finite-field curve/Hecke Jacobian-order comparisons | 60 |

The level-17 locally soluble set is exactly the disjoint union

$$
\{1\}\ \sqcup\ \{\text{122 printed witnesses}\}\ \sqcup\
\{\text{52 printed rank-zero exceptions}\}\ \sqcup\
\{-1636,-1412,-1124,901,1292\}.
$$

All lists are regenerated in the expected output, not merely counted. The fundamental-discriminant predicate is the usual exact squarefree test: $D\equiv1\pmod4$ and squarefree, or $D=4d$ with $d$ squarefree and $d\equiv2,3\pmod4$. The squarefree representative is $d=D$ in the first case and $d=D/4$ in the second. This convention includes the trivial character $D=1$ explicitly.

## 2. Conics: complete local decision and every parametrization

For $p=2,3,5,7,13$ set $c=p^{12/(p-1)}$. The homogeneous conic is

$$
Q(X,Y,Z)=X^2-dY^2-4cZ^2=0.
$$

At finite primes the Hilbert-symbol calculation checks $(d,c)_q$. Only primes dividing $2dc$ need testing. For odd $q$, writing $d=q^i u$ and $c=q^j v$ with units $u,v$, the program uses

$$
(d,c)_q=(-1)^{ij(q-1)/2}(u/q)^j(v/q)^i.
$$

At two it uses the standard exponent
$(u-1)(v-1)/4+i(v^2-1)/8+j(u^2-1)/8$ modulo two. The real symbol is automatically positive since $c>0$. Thus the finite test is complete by the conic local-global theorem. Independently, PARI's exact ternary quadratic-form solver returns either a rational isotropic vector or an obstructing prime. Every obstructing prime is rechecked by the separate integer Hilbert implementation.

For a rational isotropic vector $v$, choose two coordinate vectors $u,w$ whose span complements $v$. With $B$ the bilinear form of $Q$, the parametrization is

$$
r=su+tw,\qquad P(s,t)=Q(r)v-2B(v,r)r.
$$

The delivered certificate gives its three coefficient columns, verifies their rank is three, and verifies the polynomial identity $Q(P(s,t))=0$. Rank three prevents a simultaneous projective zero and identifies the image with the entire smooth conic. When $D=4d$, rescaling the ordinate by two converts between the $d$ and $D$ models.

| Level | Soluble | Obstructed |
|---|---:|---:|
| 2 | 307 | 0 |
| 3 | 307 | 0 |
| 5 | 77 | 230 |
| 7 | 307 | 0 |
| 13 | 83 | 224 |

There are 1,535 distinct level/discriminant keys, exactly one point-and-parametrization or obstruction certificate for each. The complete files are conic_parametrizations.tsv and conic_obstructions.tsv.

## 3. Level 17: local proof, witnesses, and exact Jacobian map

The branch quartic is

$$
F=t^4+2t^3-39t^2-176t-212.
$$

Exact symbolic arithmetic gives $I=33$, $J=24030$, and
$\operatorname{disc}F=-2^8 17^4$. Its values modulo three are $1,2,2$, so it has no rational root. The specialized local rule is implemented independently of the general disc-tree implementation described in §8. The two methods agree on every common level-17 input.

At two the represented squareclasses are the four odd unit classes together with 6 and 14. For the excluded even classes 2 and 10, both the integral chart and the residue-zero reciprocal chart have no solution modulo 32. At seventeen, the exact polynomial substitutions give

$$
\frac{F(-5+17z)}{17}\equiv4,\qquad
\frac{F(4+17z)}{17^2}\equiv13(z+1)^2,\qquad
\frac{F(-13+17^2z)}{17^3}\equiv4\pmod {17}.
$$

The first and third expansions cover the two odd valuation depths, while the middle expansion isolates the remaining disc. The represented nonzero unit parts are precisely squares, for either valuation parity. At other odd primes dividing $d$, a root modulo the prime is necessary and sufficient, because the discriminant makes it simple. At remaining good odd primes the genus-one Weil bound gives a smooth point; the real place is soluble because $F(0)<0$ and $F$ is monic of even degree. These tests leave exactly 180 of the 1,219 parameters.

Every one of the 122 printed abscissas is evaluated as a Python Fraction. Its exact positive ordinate is stored as a reduced fraction in exact_arithmetic.json, after checking $F(t)/D$ is a strictly positive rational square. No floating-point recognition of a square is used.

With $V=3F'^2-4FF''$ and $U=V/(48F)$, exact rational-function cancellation gives

$$
\frac{FU'^2}{4}=4U^3-\frac{33}{12}U-\frac{24030}{432}.
$$

Consequently

$$
\delta(t,y)=(36DU(t),54D^2yU'(t))
$$

lies on $E_D:Y^2=X^3-891D^2X-648810D^3$. Fisher (2022, §2, equation (2)) supplies the compatible quartic Jacobian identification; the identity itself is separately computed.

The proof of the coset statement is complete. Over an algebraic closure, choose a branch point as origin. The involution is negation. The four order-two poles of $U$, together with the degree-two abscissa on the target, show that $\delta$ has degree four. It sends the chosen origin to the identity and has the four branch points as kernel, so factors through multiplication by two and an isomorphism. The canonical divisor map $P\mapsto[P-wP]$ has the same factorization. The intervening isomorphism is rational because the two maps are rational and surjective. If a rational base point exists, the rational curve points form its translate by the entire Jacobian group. Thus the image is **the full coset** $\delta(P_0)+2E_D(\mathbb Q)$, not merely a subset. That surjectivity onto the coset is essential for the subsequent fiber exclusions.

## 4. Level 17: torsion, all empty cases, and the five derivatives

The cubic has exactly one rational nonidentity 2-torsion point,
$T=(90D,0)$; its other quadratic factor has discriminant $-20736D^2$.
For every locally soluble parameter, the successive good odd-prime point counts give a torsion-order gcd of four. In this reconstruction the gcd reaches four by a prime no larger than seven; this is stronger than the manuscript's stopping allowance below 400. The exact reduction steps for all 180 parameters are stored.

Full rational torsion injects at odd good primes by the specialization statement with $e=1<q-1$ (Mazur, 1978, §1(c), p. 135). This includes the residue-characteristic primary part; it is not merely prime-to-$q$ injection. The duplication identity is

$$
(X-243D)^2(X+63D)^2=0,
$$

with potential ordinate squares $3672^2D^3$ and $-918^2D^3$. Hence only $D=1,-4$ have rational 4-torsion in this fundamental list. Their torsion is $C_4$; the other 178 groups have torsion $C_2$.

For a nontrivial twist, the two infinity points are conjugate, and no finite rational point maps to the identity. The $T$ fiber reduces to $(t^2+9t+16)^2=0$, whose quadratic discriminant is 17. Thus no rational curve point maps to either torsion point in the $C_2$ cases. The special $D=-4$ witness at $t=-2$ has covariant abscissa $-207$, different from its torsion abscissas. All 122 witnesses therefore give nontorsion points under the Jacobian action and infinitely many rational curve points. This does **not** assert that all 122 Jacobians have rank one; some witness parameters have vanishing central value and positive functional sign.

For $D=1$, the exact central symbol is nonzero, giving rank zero. The $C_4$ group and the covariant fibers yield exactly the two infinity points and $(-9/2,\pm17/4)$. The identities at $t=-9/2$ and infinity are checked directly.

Exactly the printed 52 nontrivial locally soluble parameters have nonzero central modular symbol, besides $D=1$. The modular rank-zero theorem gives rank zero and finite full $\operatorname{Sha}$, and the excluded torsion fibers prove each curve empty.

For the remaining five parameters, all printed abscissas give exact rational points $P$ on $E_D$. The certificates enumerate the entire point set and its doubled subset at each printed doubling prime, then show that both $P$ and $P+T$ lie outside that subset. Once rank one is established, $E_D(\mathbb Q)/2E_D(\mathbb Q)$ has dimension two. Since $T$ has no rational half, it is nonzero in this quotient; the two reductions show that $P$ is neither zero nor $T$. Thus $P,T$ generate the quotient without any claim to a saturated Mordell–Weil basis.

| $D$ | $X(P+T)$ | Doubling primes for $P,P+T$ | Fiber primes for $P,P+T$ |
|---:|---:|---:|---:|
| −1636 | $7218441/16$ | 5, 5 | 3, 3 |
| −1412 | $81842697/1444$ | 5, 5 | 5, 11 |
| −1124 | $1446588$ | 5, 5 | 3, 3 |
| 901 | $1905615$ | 7, 7 | 3, 3 |
| 1292 | $1873040322780/6964321$ | 13, 5 | 3, 3 |

At each fiber prime the primitive homogeneous form from $4XF-3DV$ has no projective root. The certificate stores every affine residue value and the nonzero leading coefficient, so possible rational roots with a denominator divisible by that prime are also excluded. The other two coset fibers, at $O,T$, were already excluded. The full-coset property now proves all five curves empty.

The five analytic certificates enclose $L'(E_D,1)$ at 125-bit directed precision. Their conductor is $N=17D^2/(17,D)$, their split-Mellin cutoff is $M=\lceil29/c\rceil$, where $c=2\pi/\sqrt N$, and they use four midpoint/trapezoid subintervals for each kernel difference. The following decimal bounds are rounded **outwards** from the exact binary endpoints and are for $1000L'(E_D,1)$:

| $D$ | $N$ | $M$ | Reconstructed lower bound | Reconstructed upper bound | Printed enclosing interval |
|---:|---:|---:|---:|---:|---:|
| −1636 | 45,500,432 | 31,134 | 10726.480167 | 10742.537671 | (10725, 10744) |
| −1412 | 33,893,648 | 26,871 | 20070.273909 | 20086.331372 | (20069, 20088) |
| −1124 | 21,477,392 | 21,390 | 5722.370310 | 5738.427705 | (5721, 5740) |
| 901 | 811,801 | 4,159 | 3373.606964 | 3392.027620 | (3372, 3394) |
| 1292 | 1,669,264 | 5,964 | 14654.016186 | 14670.059465 | (14653, 14672) |

All five root signs are negative. The strict positive derivative bounds establish analytic rank one; the applicable Gross–Zagier/Euler-system theorem then gives rank one and finite full $\operatorname{Sha}$. The 57 empty locally soluble quartics define nonzero torsor classes. Their degree-two infinity divisors kill these classes, so each class has **exact order two**. Neither this argument nor the computation establishes that the entire Tate–Shafarevich group has order two.

## 5. Exact modular symbols and the winding calculation

PARI constructs the exact cuspidal modular-symbol spaces of both signs. The computation evaluates the character-sum functional

$$
v_D=\sum_{a=1}^{|D|-1}\chi_D(a)\{\infty,a/|D|\}
$$

on a rational basis, with the sign selected by $\operatorname{sgn}D$. For $D=1$ it uses the ordinary winding path. This is equivalent to the manuscript's projected Manin-symbol presentation and avoids the Eisenstein line by working directly in the cusp space. Stein (2007, Ch. 8) supplies the generation, Hecke action, and pairing statements; its conjugation-convention remark is accounted for in the source journal.

For each relevant sign and level, the exact $T_2$ characteristic polynomial is squarefree. The rank of the rows $v,vT_2,\ldots,vT_2^{g-1}$ therefore counts precisely the nonzero eigenspace components. The central values are classified through exact rational linear algebra, not a numerical near-zero threshold. The complete rational vectors, Hecke matrices, characteristic polynomials, and Fricke matrices are stored.

For each of the 25 primes through 97, the winding span is closed under $T_2,T_3,T_5,T_7$ at good primes until its dimension stabilizes. Its complement equals $(g+\operatorname{tr}W_p)/2$, the dimension forced to have root number minus one. Outside the Ogg list the complements at $37,43,53,61,67,73,79,83,89,97$ are respectively

$$
1,1,1,1,2,2,1,1,1,3.
$$

All other complements are zero, with the genus-zero cases vacuous. Agreement of the generated lower bound with the forced dimension proves the claim without requiring that these four Hecke operators generate the full Hecke algebra abstractly.

At level 71 the exact factors are $A(X)=X^3-5X+3$ and $B(X)=X^3+X^2-4X-3$. Multiplication by these polynomials in $T_2$ isolates the other factor. In the exceptional parameters $D=-287,77$, the nonzero central component is the $A$ factor, so $B$ is certified at order two. For $D=-119,357$, the roles reverse. The coefficient-field model used for each newform is matched to its $a_2$ minimal polynomial by an exact resultant, avoiding an assumption that orbit ordering is consistent across software functions.

## 6. Higher-genus analytic orders and interval rigor

The reconstructed row counts, including the trivial character in the order-zero column, are:

| $p$ | $g$ | All components order zero | All components order one | Exceptional rows |
|---:|---:|---:|---:|---:|
| 23 | 2 | 139 | 160 | 8 |
| 29 | 2 | 144 | 158 | 5 |
| 31 | 2 | 139 | 161 | 7 |
| 41 | 3 | 144 | 162 | 1 |
| 47 | 4 | 146 | 161 | 0 |
| 59 | 5 | 141 | 166 | 0 |
| 71 | 6 | 133 | 170 | 4 |

The 25 exceptional parameters are, by level: 23: $-271,-167,177,209,236,265,301,449$; 29: $-404,-391,-287,161,284$; 31: $-227,-159,-143,-131,-47,249,253$; 41: $332$; 71: $-287,-119,77,357$. At 71 only one cubic factor has order two in each row; the other has order zero. The accounting is exactly $3351+3938+55=7344=306(2+2+2+3+4+5+6)$.

For every newform orbit, exact power-basis Fourier coefficients are generated by PARI's rational modular-form construction. Real embeddings are enclosed by SymPy's exact polynomial root isolation to width at most $2^{-145}$; all expected roots are real and simple. Those rational isolating intervals and all coefficients are delivered. The interval evaluation uses 125-bit directed arithmetic throughout; the separate 180-bit ordinary context is used only to expose exact binary endpoints and format decimal approximations, not as the enclosure arithmetic.

Let $N=pD^2/(p,D)$ and $c=2\pi/\sqrt N$. The root sign is $\chi_D(-p)$ when $p\nmid D$ and $-\operatorname{sgn}D$ otherwise. The coefficient $a_p=1$ and the Steinberg local type give the stated ramified conductor/sign formula. The kernel identity is

$$
\frac{L^{(k)}(1)}{k!}
=2\sum_{n\ge1}\frac{a_n\chi_D(n)}{n}K_k(cn),
$$

provided the sign is $(-1)^k$ and all lower derivatives vanish. Exact central symbols establish the lower vanishing for the order-two rows. Here $K_1(x)=E_1(x)$ and $K_{k+1}(x)=\int_x^\infty K_k(u)\,du/u$. The tail after $M$ is bounded using $|a_n|\le d(n)\sqrt n\le2n$ and $K_k(x)\le e^{-x}/x^k$:

$$
R_{M,k}\le
\frac{4e^{-c(M+1)}}{(c(M+1))^k(1-e^{-c})}.
$$

The finite quadratures are also enclosures. The functions $e^{-cx}/x$ and $E_1(cx)/x$ are convex on the positive axis, so composite midpoint and trapezoid sums respectively bound their integrals below and above. For first derivatives the cutoff is $\lceil24/c\rceil$, with direct exponential-integral series for the first 23 terms and the convexity recurrence thereafter. No adaptive prefix enlargement was needed. For second leading coefficients the cutoff is $\lceil30/c\rceil+1$; the first 50 intervals use 16 subdivisions, and later intervals enclose the required $E_1$ midpoint using the same rules on a half-interval.

The direct series is

$$
E_1(x)=-\gamma-\log x-\sum_{j\ge1}\frac{(-x)^j}{j\,j!}.
$$

After the terms decrease, the next alternating term bounds the tail. The implemented remainder is rounded upwards with interval arithmetic before it is added symmetrically. Exact algebraic coefficients, interval roots, transcendental rounding, finite quadrature errors, initial kernel tails, and the infinite Fourier tail are all enclosed. Repeated exponential factors are multiplied as intervals, retaining accumulated rounding error.

All **3,938 first-derivative** and **55 second-leading-coefficient** intervals have positive lower endpoints. The smallest first-derivative lower endpoint is approximately $0.04039032408006519331889579159501908661383$ at $p=41,D=-487$, orbit 1, zero-based embedding 2. The smallest second-leading lower endpoint is approximately $2.0717528921852656470694292198785691791$ at $p=29,D=-391$, orbit 1, embedding 0. Decimal strings are explanatory; each row's exact binary endpoints are the authoritative proof data.

The 986 all-order-zero rows and 1,138 all-order-one rows have ranks $0$ and $g$ and finite full $\operatorname{Sha}$ by the modular newform rank-zero/rank-one theorem. The source chain uses Gross–Zagier and the Euler-system result in Nekovář (2007, Theorem 3.2); Keller and Stoll (2025, §1.2, p. 4, corresponding to the 2023 author version) state the conclusion in the absolutely simple RM setting. The hypotheses and distinction are recorded in the source journal. At 71 the modular theorem is applied to the two simple factors and transferred across an isogeny. No algebraic rank or full-$\operatorname{Sha}$ finiteness is inferred from the 55 analytic order-two components.

## 7. The 979 higher-genus point exclusions

For every nontrivial all-order-zero row, the code computes

$$
\#J_D(\mathbb F_q)=\det((q+1)I-\chi_D(q)T_q)
$$

at successive odd good primes. Exact Euler factors and Eichler–Shimura justify the formula. The successive running gcd reaches an integer $n$ with $1\le n\le g$ in all 979 cases, always by $q=43$; the largest final prime actually used is 43. The file higher_torsion.tsv stores every order and intermediate gcd.

Rank zero makes the rational Jacobian finite, and odd-good-prime specialization makes its order divide $n$. Thus a rational point $P$ would satisfy $n[P-wP]=0$. If $P\ne wP$, this gives a function with divisor $nP-nwP$ and a single pole of order at most $g$ at the nonbranch point $wP$. The gap sequence there is $1,\ldots,g$: local expansion of the basis $t^jdt/y$ produces differential orders $0,\ldots,g-1$, with the reciprocal chart giving the same conclusion at even-degree infinity. This is a contradiction. All seven branch polynomials have no rational root by exact rational-root testing, so the remaining branch-point possibility is absent.

For $D=1$, Mazur's prime-isogeny theorem instead gives exactly the two cusps on each modular curve. The seven excluded prime degrees are outside its allowed list. This conclusion uses the independently reviewed modular-curve identification.

As an independent check of the Hecke determinant's use for the concrete polynomial models, PARI's hyperelliptic finite-field zeta routine computes 60 characteristic polynomials: ten positive-genus levels, three good primes $q=3,5,7$, and a square and nonsquare twist. The check evaluates each polynomial at one and compares that Jacobian order with the Hecke determinant. All 60 orders agree. The complete curve characteristic polynomial is stored, but this program does not separately compare all its coefficients against a Hecke polynomial. This is a finite cross-check, not an assertion that three primes alone prove the modular identification.

## 8. Complete positive-genus local classification

The independent implementation enumerates $q$-adic value squareclasses from both integral charts at $q=2,p$. On a disc $a+q^k\mathbb Z_q$, either an exact root or the inequality $v_q(F(a))>2v_q(F'(a))$ supplies a simple $q$-adic root, from which all squareclasses occur by the local inverse-function theorem. Otherwise, when $u=v_q(F(a))$ and $k\ge u+1$ for odd $q$, or $k\ge u+3$ at two, the whole disc has the recorded constant squareclass. Remaining discs are subdivided into their $q$ children. Both charts and all initial residue discs are covered.

The termination argument is valid: an infinite branch has a limit; a nonzero polynomial value eventually satisfies the constant-class stopping condition, while a characteristic-zero simple root eventually satisfies the Hensel condition. Exact resultants verify that all remaining bad primes lie over $2p$. At odd $q\mid d$, $q\nmid2p$, a simple root modulo $q$ is necessary and sufficient. At other good primes all residue classes and infinity are checked through $4g^2$, and the Weil bound covers larger primes. Explicit negative rational polynomial values certify the real place for negative twists.

The maximum disc depth actually used is seven at two and four at the level prime. Every represented class set, disc count, stopping depth, and Hensel-root witness is recorded in exact_arithmetic.json. The result is:

| $p$ | Obstructed | Everywhere locally soluble |
|---:|---:|---:|
| 11 | 0 | 307 |
| 17 | 254 | 53 |
| 19 | 0 | 307 |
| 23 | 211 | 96 |
| 29 | 260 | 47 |
| 31 | 207 | 100 |
| 41 | 261 | 46 |
| 47 | 225 | 82 |
| 59 | 192 | 115 |
| 71 | 229 | 78 |
| **Total** | **1,839** | **1,231** |

Every obstruction is labelled by a prime, and the locally soluble rows pass all completion tests. The computation does not claim that every locally soluble higher-genus row has a rational point.

## 9. Adverse controls, software scope, and reproducibility

The delivered checker performs actual deliberate corruptions or false-certificate tests. It rejects a shifted level-17 abscissa; the covariant $U+1$ leaves a nonzero residual; the identity fails the required nondivisibility-by-two test; the false local assertion for $D=8$ is obstructed at two; adding one to the first conic's $X$ coordinate breaks isotropy; and negating all Fourier coefficients makes each positive level-17 enclosure negative by the exact linearity of the computed sum. Deleting a higher-derivative receipt breaks the complete inventory. Changing the first higher torsion order from 11 to 12 contradicts its recorded gcd.

Independent GP controls reject the wrong twist sign on the level-11 curve at 3 (correct order 5 versus false order 3), and a zeroed central symbol at level 17, $D=53$ (the exact computed vector is [64]). The checker also verifies each asserted winding dimension, the 7,344-pair split, all expected derivative orders, the strict printed five bounds using exact rational endpoints, all 979 gcd chains, and every conic obstruction prime.

The reproduction package depends on the named exact algorithms of PARI, SymPy, and mpmath's directed interval implementation. It does not claim a formal proof-assistant verification of those libraries. The programs are short enough to inspect, use exact certificates where possible, and expose every interval endpoint and finite search range. The source journal documents the theorem hypotheses rather than treating a package rank command as a proof.

An initial development attempt held interval Fourier coefficients for all levels simultaneously and was killed; memory pressure was suspected. The delivered program processes one level at a time, and the complete isolated arithmetic run succeeded. A development cross-check launched in the wrong working directory was corrected. Neither failed attempt is counted as a passed reconstruction. The sole subsequent code change moves the final manifest generation until after the final stage log is closed. A later packaging rerun was terminated by SIGKILL during level 59, without an arithmetic assertion failure. The following attempt was interrupted by complete executor disconnection after its first START line; its exit status is unknown. Those two attempts have separate preserved logs and JSON receipts. Their causes are not asserted as proved. The final clean-run receipt records the actual completed command, runtime, eight input hashes, generated-output hashes, and exit status.

No external workbench program, inaccessible attachment, stale historical certificate, or numerical zero heuristic is required by the delivered command. The reviewer has not changed the manuscript's mathematics or its attribution statements. The parent reviewer retains responsibility for the whole-paper acceptance decision, model/CM sections, and earlier-work credit.

## 10. Source implications and remaining limits

The source checks support the qualitative rank and finiteness conclusions used above. Fisher fixes the quartic/Jacobian convention. Gross–Zagier supplies the height/non-torsion implication under its Heegner hypotheses, and the Euler-system result supplies the rank upper bound and full-$\operatorname{Sha}$ finiteness. Keller–Stoll §1.2 states the newform formulation in its absolutely simple RM setting; the matching passage was checked in both the December 2023 author version and the published 2025 article. The original Kolyvagin–Logachev article should be described with care: its prominent printed theorem is a rank-zero statement. The broader rank-one conclusion is supported by the directly checked Nekovář theorem for the relevant simple GL2-type factors, which does not impose odd conductor.

Mazur supports both the untwisted point exclusion and full torsion specialization at odd good primes. Stoll's rank-zero input remains valid after its published errata. Ozman's local theorem is not treated as an unqualified complete classification at simultaneously ramified primes, and its earlier higher-genus Hasse failure is credited within its actual scope.

The assigned computational and proof gates are satisfied, with the completed-package receipt now present. The conclusions stop at the statements proved: 57 nonzero order-two torsor classes, full-$\operatorname{Sha}$ finiteness only in the rank-zero/rank-one situations, exact analytic order two for the 55 exceptional components, and no computed strong BSD formula or Tate–Shafarevich group order.

## 11. Final handoff and integrity receipt

The eight frozen inputs are in code/E_SO_OGG/arithmetic/. The complete generated certificates, including the exact Fourier coefficients, are in its expected/ subdirectory. That directory has **35 files totaling 5,608,542 bytes**. Its output_hashes.json has SHA-256 **75592cf953ff6d9985b19d5f252c51838f1124db683562945bc7aeb0054b61d6**; the checks_summary.json SHA-256 is **d2e3bad15782b92e1955c6bcb83d2114a364704a58c975ff637ce797659f4824**. The manifest excludes itself and covers every other generated file.

The final execution used Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0, and PARI/GP 2.19.1. The copied working directory contained only the eight delivered inputs and run-observation metadata before its output directory was created. No manuscript file, source-paper copy, historical certificate, or network access was read by the reproduction. The entry point was:

    GP_EXEC=/absolute/path/to/gp python code/reproduce.py --out results

The recorded stages took 1.09 seconds for exact arithmetic, 1.58 for modular symbols/conics, 12.66 for exact Fourier coefficients, 0.10 for the independent finite-field comparisons, 22.39 for the five level-17 intervals, 468.23 for the higher intervals, and 0.66 for the final checker. The outer observer recorded the subprocess return code independently; both it and the command tool reported zero.

The accompanying records are p06_arithmetic_clean_receipt.json, p06_arithmetic_process_exit.json, p06_arithmetic_final_clean.log, p06_arithmetic_input_hashes.json, and p06_arithmetic_checks_summary.json. The two later unsuccessful attempts have distinct failed/interrupted JSON records and logs; the earlier successful full run also has its preserved stdout. They are not relabelled as successful final runs. The first successful mathematical output directory was left intact.

The final delivery manifest lists hashes for this narrative, the source journal, the code, the complete expected outputs, and the audit receipts. External source PDFs, raster pages, and text or web extractions remain outside the deliverable; only citations, exact source locators, source hashes, and the reviewer's own account of the checks are included.
