# Paper 06: arithmetic source journal

**Status:** source verification complete; arithmetic clean-run receipt is recorded separately in `p06_arithmetic_review.md`. This journal identifies the portions actually read. It does not claim that every proof in every cited paper was rederived.

**Reviewer:** GPT-6 Astra, ChatGPT Pro mode. The execution interface does not expose a reasoning-effort setting. This is a new audit of the supplied manuscript, not an attribution to its historical authoring or reviewing instances.

The manuscript examined is `WAITING/papers/06_E_SO_OGG/source/paper.tex`, SHA-256 `0da0bc62eabb832f208e40a9bc250e24f2e4534a58601cca62674a5763438b71`. Primary sources were obtained from the author, publisher, or institutional host. Copyrighted source PDFs remain temporary working copies outside the deliverable. The references and byte hashes below identify the exact copies. Web-only extraction is explicitly distinguished from a downloaded PDF.

## 1. Fisher: quartic Jacobian and Selmer interpretation

**Reference.** Fisher, T. (2022). On binary quartics and the Cassels–Tate pairing. *Research in Number Theory, 8*, Article 74. https://doi.org/10.1007/s40993-022-00376-z

**Version obtained and read.** Author version dated **1 August 2022**, 15 pages, from the primary ANTS XV site: https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf . Read the introduction for version context and **all of §2 on pp. 2–3**, including the invariant definitions, equation (2), Lemma 2.1, and its proof. The author's other URL failed; the ANTS copy supplied the cited version.

**Exact use and limits.** Equation (2) gives the Jacobian $y^2=x^3-27Ix-27J$. Rewriting $Dy^2=F(t)$ as $z^2=DF(t)$, with $z=Dy$, scales the invariants to $D^2I,D^3J$, producing the displayed $E_D$. Lemma 2.1 concerns locally soluble binary quartics and the 2-Selmer group with its specified equivalence. It does not itself calculate the Selmer group or the order of $\operatorname{Sha}$. The manuscript's explicit covariant and its degree/kernel argument are separately checked algebraically.

**Copy.** `Fisher2022_ANTS.pdf`; 336,667 bytes; SHA-256 `c1cc7f14eff42828765d7e5e0621b3d445198be48f9a589592d0bd9683f76a69`.

## 2. Gross–Zagier: precise height formula and analytic rank one

**Reference.** Gross, B. H., & Zagier, D. B. (1986). Heegner points and derivatives of $L$-series. *Inventiones Mathematicae, 84*, 225–320. https://doi.org/10.1007/BF01388809

**Version obtained and read.** Original journal scan, 96 pages, author-hosted at https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01388809/fulltext.pdf . Read **I.3–I.6, journal pp. 227–230**, including the hypotheses and Theorem I.6.3; visually inspected p. 230 to resolve the normalization. Read **V.1, journal pp. 306–309**, including the deduction of I.6.3 from I.6.1 and Corollaries V.1.1–V.1.3. The long proof of I.6.1 throughout the paper was not independently rechecked.

**Exact use and limits.** The original setup uses an odd negative fundamental Heegner discriminant, coprime to the level and square modulo $4N$. Its height identity supplies a non-torsion Heegner component from the appropriate nonzero first derivative. The theorem alone gives neither the rank upper bound nor full $\operatorname{Sha}$ finiteness. Those require the Euler-system theorem. The auxiliary Heegner discriminant is distinct from the manuscript's twist parameter $D$; imposing the hypotheses on this auxiliary field allows even conductors among the twists. V.1.3 explains the auxiliary nonvanishing input and conjugate-form consequences.

**Copy.** `GrossZagier1986_author.pdf`; 4,395,679 bytes; SHA-256 `8afee839cdc0e2056c6dcbe348e39c0a6aa27344125d8c3b80dd735f2e6d9521`.

## 3. Kolyvagin–Logachev: scope of the cited original

**Reference.** Kolyvagin, V. A., & Logachev, D. Yu. (1990). Finiteness of the Shafarevich–Tate group and the group of rational points for some modular abelian varieties. *Leningrad Mathematical Journal, 1*, 1229–1253. Russian original: *Algebra i Analiz, 1*(5), 171–196 (1989). https://www.mathnet.ru/eng/aa47

**Version obtained and read.** The primary Math-Net PDF was read through web extraction: https://www.mathnet.ru/links/e86c7989d49d1aedf02cb1f2dd89becb/aa47.pdf . Read the Russian original's **§§0–1, pp. 171–177**, including Theorem 0.3, Theorems 1.3.2–1.3.3, and the proof outline; also the relevant **§2.1 passage, pp. 178–179**. The full 26-page proof was not read. A direct download returned HTTP 403; a mobile-address attempt returned an HTML challenge, not a PDF, and is not treated as a source copy.

**Exact use and limits.** The prominently stated conclusions in this original paper are the **rank-zero/nonzero-central-value** cases, with an auxiliary rank-one Heegner twist entering the proof. It should not be represented as a printed, unrestricted rank-one theorem merely from its title. The submitted manuscript also explicitly cites Keller–Stoll §1.2 for the general newform rank-zero/rank-one and full-$\operatorname{Sha}$ formulation. That reference supplies the needed statement; Nekovář below makes the Euler-system scope directly checkable. This is a citation-scope qualification, not a discrepancy in the computed ranks.

**Receipt.** Selected primary web results are preserved in a retrieval-payload receipt, SHA-256 `63a5860968e27c64df3257523fb8cdc6d5a76356f94aad8796c20f96e75eb235`. This hash identifies the combined web extraction receipt, **not PDF bytes**.

## 4. Keller–Stoll: newform rank theorem, height normalization, finite support

**Published reference.** Keller, T., & Stoll, M. (2025). Complete verification of strong BSD for many modular abelian surfaces over $\mathbb Q$. *Forum of Mathematics, Sigma, 13*, e20, 1–82. https://doi.org/10.1017/fms.2024.133 . Published online **30 January 2025**, as verified on the publisher's article page and the author's publications page (entry AG74).

**Earlier version actually cited in the submitted manuscript.** Keller, T., & Stoll, M. (2023, December 15). *Complete verification of strong BSD for many modular abelian surfaces over $\mathbb Q$* [Author manuscript]. https://www.mathe2.uni-bayreuth.de/stoll/papers/FiniteSupport.pdf

**Version obtained and read.** The cited 102-page author version dated **15 December 2023**. Read **all of §1.2, printed pp. 5–6**; the table of contents retains an earlier page number. Read **all of §3.7, printed pp. 51–53**, including Theorem 3.7.1, its proof, and Corollary 3.7.2. Read the definition preceding **Theorem 5.2.3 and its complete proof, printed pp. 72–73**.

**Exact use and limits.** Section 1.2 assumes an **absolutely simple** dimension-$g$ abelian variety with RM by a degree-$g$ totally real order. In that setting, newform $L$-rank $r=0$ or $1$ gives Mordell–Weil rank $gr$ and **finite full** $\operatorname{Sha}$. This hypothesis should not be silently weakened to simplicity over $\mathbb Q$. Nekovář's theorem below supplies the broader GL2-type factor formulation used in the audit. Section 3.7 uses height normalization $1/(2h_K)$ relative to Gross–Zagier. Theorem 5.2.3 has extra residual, Heegner, index, and Tamagawa hypotheses for specified prime-primary vanishing; the audit does not claim that result's quantitative conclusions.

**Copy.** `KellerStoll2023.pdf`; 1,239,524 bytes; SHA-256 `dc51418f4f3fb3d48f6eeb9ad3e8293ab4871e0afc777550cfea6b6d1810660b`.

**Published-version follow-up.** Read all of published **§1.2, pp. 4–5**, and visually inspected p. 4. Its final paragraph retains the unconditional rank-zero/rank-one and full-$\operatorname{Sha}$ assertion. The publisher PDF is at https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8154162660F5F225C45787570719D85D/S2050509424001336a.pdf/complete-verification-of-strong-bsd-for-many-modular-abelian-surfaces-over-dollarmathbf-qdollar.pdf . It is 1,117,297 bytes, SHA-256 f690494756fb50d4f1cdd940b6f4ac4abe7773c6507c533d78614947fa150391. The former Theorem 3.7.1 is published **Theorem 3.14, p. 42**; its statement and complete short proof were also read in the published version. The former Theorem 5.2.3 is **Theorem 5.7, p. 59**, with proof on p. 60; only its published statement was checked here, while its complete-proof reading above refers to the **2023 author version**. No complete reading of all 82 published pages is claimed.

## 5. Additional primary check: Nekovář's Euler-system theorem

**Reference.** Nekovář, J. (2007). The Euler system method for CM points on Shimura curves. In D. Burns, K. Buzzard, & J. Nekovář (Eds.), *$L$-functions and Galois representations* (London Mathematical Society Lecture Note Series, Vol. 320, pp. 471–547). Cambridge University Press. https://doi.org/10.1017/CBO9780511721267.014 . Author copy: https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf . The publication metadata and editors were independently checked on the primary Cambridge chapter page.

**Version obtained and read.** The 53-page author copy. Read **the entire introduction, p. 1**; **§§3.1–3.5, author pp. 18–20**, including Theorem 3.2 and the full-$\operatorname{Sha}$ conclusion; and **§§7.3–7.4, p. 45**. The opening portions of §§3.6 and 7.5 were consulted for context. The long Euler-system proof was not fully rechecked.

**Exact use and limits.** For the specified non-CM, GL2-type simple quotient, a non-torsion CM-point character component gives the corresponding Mordell–Weil rank bound and finiteness of the entire $\operatorname{Sha}$ component. There is no odd-level restriction in Theorem 3.2. Its proof setup controls each prime and gives zero support outside finitely many primes. In the present setting the prime-level factors are Steinberg at the level prime, hence non-CM; quadratic twisting preserves this. Combining an auxiliary Heegner field, Gross–Zagier, and this theorem supplies the needed rank-one conclusion also when the twist conductor is even. This source is an additional audit check, not an asserted historical citation in the submitted text.

**Copy.** `Nekovar2007_author.pdf`; 475,343 bytes; SHA-256 `05c8debf4783f4604afe71a0b4367554ac62d52a6a462daa5e2e8c2ed6bfd26a`.

## 6. Mazur: rational isogenies and full torsion specialization

**Reference.** Mazur, B., with an appendix by Goldfeld, D. (1978). Rational isogenies of prime degree. *Inventiones Mathematicae, 44*, 129–162. https://doi.org/10.1007/BF01390348

**Version obtained and read.** Original journal copy, https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf . Read **Theorem 1 and its surrounding statement, pp. 129–130**, and **the specialization lemma and explanation in §1(c), p. 135**. The full isogeny classification proof was not independently rechecked.

**Exact use and limits.** The allowed prime isogeny degrees exclude 23, 29, 31, 41, 47, 59, and 71, giving only the two rational cusps on the corresponding untwisted modular curves. The specialization lemma has ramification hypothesis $e<q-1$. Over $\mathbb Q_q$ at an odd good prime, $e=1$, so finite flat torsion specializes injectively, **including its $q$-primary part**. This justifies taking the gcd of complete point-group orders at odd good primes. The computations correctly avoid relying on this assertion at $q=2$.

**Copy.** `MazurGoldfeld1978.pdf`; 1,789,871 bytes; SHA-256 `f3da9ef0d3d184225c4799951897be7b90d8b25050c5d508b69aeff70fd2ead3`.

## 7. Ozman: local theorem and earlier higher-genus Hasse failure

**Reference.** Ozman, E. (2012). Points on quadratic twists of $X_0(N)$. *Acta Arithmetica, 152*(4), 323–348. https://doi.org/10.4064/aa152-4-1

**Version obtained and read.** Published article obtained from the publisher: https://www.impan.pl/shop/publication/transaction/download/product/83165 . Read **Theorem 1.1 and its complete surrounding hypotheses, pp. 324–325**, and **the complete Example 6.4, pp. 344–345**. The earlier arXiv v2 was also retrieved but is not the version used for these page-specific checks.

**Exact use and limits.** The local theorem contains cases and qualifications; in the simultaneous-ramification case, part (6) supplies a necessary condition, not an unconditional complete classification. Example 6.4 treats the locally soluble, rationally empty $N=23,d=17$ twist using a rank-two Jacobian and a Mordell–Weil sieve at 3 and 19. It establishes relevant earlier higher-genus Hasse-principle failure. It does not supply the manuscript's complete level-17 decision or its new finite local inventory; those were independently reconstructed.

**Copy.** `Ozman2012_publisher.pdf`; 398,074 bytes; SHA-256 `6cdb403ba4fadd4b4942dc4457861a27486a0bd47d4a9a4e830f2c4272f6c0c3`. Earlier `0911.4537v2` copy: 343,354 bytes, SHA-256 `0251fbf97bb33c3d4af929662188a0a48f87f8f1a12be0660a1c3d78736f8179`.

## 8. Stein: Manin symbols, Hecke actions, and the pairing

**Reference.** Stein, W. (2007). *Modular forms, a computational approach* (Graduate Studies in Mathematics, Vol. 79). American Mathematical Society. Chapter 8. Author-hosted HTML: https://www.wstein.org/books/modform/modform/modular_symbols.html

**Version obtained and read.** Author-hosted Sphinx HTML, version 0.1, copyright 2009, corresponding to the modular-symbol chapter. Read the **Manin-symbol generation and relations subsection with proof**, the **Heilbronn/condition-$C_n$ Hecke-action subsection**, and the **cuspidal-boundary definition**. Subsequently read the entire **“Pairing Modular Symbols and Modular Forms” subsection**, including Proposition 1.38 and its weight-two proof, the Mellin/critical-value formula, the complete Hecke-compatibility proof of Theorem 1.42, Theorems 1.39/1.44, and sign-convention Remark 1.43. The displayed proof of nondegeneracy cites Shokurov/Merel; those underlying papers were not read. No full-chapter rereading is claimed. Direct source/PDF retrieval failed; the primary HTML extraction was readable.

**Exact use and limits.** These results identify the character-sum and winding components with nonzero central periods and justify the exact Hecke-span test. Stein explicitly distinguishes a conjugation convention from Cremona's by a minus sign. The manuscript's relation $[-c,d]=s[c,d]$ and the PARI sign convention must be compared in that convention; the twist character sum has sign $\operatorname{sgn}D$. The audit uses exact cuspidal modular symbols through PARI, avoiding numerical central-value zero tests. It checks equivalent exact cusp spaces, rather than claiming a new implementation of all of PARI's Manin-symbol internals.

**Receipt.** Selected primary web results are in the same combined retrieval-payload receipt identified in §3. No hash of a downloaded Stein PDF is claimed.

## 9. Stoll and the errata

**Reference.** Stoll, M. (2007). Finite descent obstructions and rational points on curves. *Algebra & Number Theory, 1*(4), 349–391. https://doi.org/10.2140/ant.2007.1.349 . Stoll, M. (2017, March 29). *Errata: Finite descent obstructions and rational points on curves*. https://msp.org/ant/2007/1-4/ant-v1-n4-x01-Errata-FiniteDescent.pdf

**Version obtained and read.** Publisher's original article, https://msp.org/ant/2007/1-4/ant-v1-n4-p01-p.pdf . Read **pp. 374–376**, including Corollaries 6.2–6.3, Theorem 6.4 and proof, and Corollary 6.6 and proof; read **pp. 384–385**, including Proposition 8.5 and proof and Theorem 8.6 and proof. Read **all three pages of the errata**, §§1–3 and typographical corrections.

**Exact use and limits.** Corollary 6.3's proof explicitly uses finiteness of both rational points and full $\operatorname{Sha}$ for modular analytic rank zero. The errata remove complex factors in the modified adelic set, repair an incorrect connected-component torsor argument, and correct the real-place step in Proposition 8.5. They do not retract the rank-zero finiteness input needed here. The other descent statements were checked with those repairs, but the manuscript's explicit torsion/gap argument does not depend on importing all of the broader finite-descent machinery.

**Copies.** `Stoll2007.pdf`; 1,223,952 bytes; SHA-256 `e132164ca56e2c1d77500856cd367f7a5b3af2b600c37f6ca0e4a188812b20ea`. `Stoll2007Errata.pdf`; 178,263 bytes; SHA-256 `db2d027212299b0ead7e6412605b95913e05c957e203f1ab988d08dbcae5d94d`.

## Source conclusion

The arithmetic rank-zero and rank-one implications used by the manuscript have an applicable primary-source chain and the exact modern newform formulation quoted by the manuscript. They are unconditional qualitative rank and finiteness results. No source justifies assigning an algebraic rank from the 55 analytic order-two components here, and the audit makes no such assignment. No source reading is being substituted for the finite arithmetic: the complete computational receipts are regenerated separately. Earlier level-17 work in Clark (2007) is being checked by the parent reviewer and is outside this source journal's assignment.
