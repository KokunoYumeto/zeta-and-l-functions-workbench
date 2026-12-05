# Prime fibres in the abelian covers of Connes and Consani

## Edition and earlier work

Paper VIII-prime. Current 4 December 2026 edition of Paper VIII-prime, consolidating the preceding internal editions of this same manuscript. This sheet assigns no new publication identifier and makes no claim that a separate posted paper has been replaced.

This is the separate prime-fibre paper (VIII-prime), alongside the reviewed next version of Paper VIII on boundary K-theory; it is not a replacement for that boundary K-theory paper.

Printed date: 4 December 2026.

Source directory: `papers/08_prime_fibres`. Main source: `SER_CONNES_prime_fibres.tex`.

### Current dated version note — verbatim source

```latex
\paragraph{Version of 4 December 2026.} This result paper keeps its complete proofs in the main text. The intrinsic suspension, inherited quotient topology and normalized winding use the same prime fibre, so their definitions and comparisons are most useful together. Section 1 states all principal assertions; the length includes the ramified example and the explicit comparison map.
```

## Abstract — verbatim current source

```latex
Connes and Consani describe prime monodromy in the rational adele class space by a Frobenius suspension. Its intrinsic prime fibres have winding numbers normalized by the residue degree, functorially in every abelian extension. We distinguish their topology from the topology inherited from the additive adele quotient. In the former, the components in every abelian extension are solenoids determined by Frobenius modulo inertia. Every supernatural order occurs; the maximal abelian cover gives the universal solenoid. Laca and Raeburn's description of adelic orbit closures makes the entire inherited adelic prime preimage indiscrete. For an admissible Deninger--Morishita orbit the quotient by topological indistinguishability is the profinite set of primes above the rational prime. Root restriction is a flow-reversing bijection, and is a homeomorphism for the inherited topologies exactly when that prime has one extension. GPT-6 Astra and GPT-6 Astra Pro (OpenAI, ChatGPT Pro mode, 1--4 December 2026; separate effort setting unexposed) produced the mathematics and text, separate GPT-6 Astra Pro instances rederived the assertions and checked their proofs, and no human has checked them.
```

## Subject and keywords

**Subject:** Arithmetic geometry; dynamical systems; class field theory.

**Keywords:** prime fibres; abelian covers; semilocal adeles; norm flow; Frobenius; suspensions.

## Method note — full current text

The following reproduces the complete current Method note, including its authorship, model and checking-scope qualifications. Its source cross-references are retained verbatim.

```latex
\section*{Method and sources}
This note records production, independent checking and the scope of the finite computations.
The mathematics and text were produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, using the November 2026 work on semilocal adele spaces and the proof checks of 1--2 December 2026. The original finite and universal cases and the finite-kernel restriction were checked by separate instances of GPT-6 Astra Pro. A separate instance subsequently derived the profinite classification and realization after receiving the statement and the earlier full-cover computation. A separate referee found the coarse-topology counterexample and independently verified the different quotients by topological indistinguishability. On 3 December 2026 GPT-6 Astra Pro independently checked the six earlier statements and their proofs and calculated the effect of a field extension and of flow reversal on normalized winding. The proof of the winding formula uses finite circle covers and the continuity of topological $K$-theory. The accompanying finite calculation constructs the quotient permutations and checks the inertia correction at three in the fifteenth cyclotomic field. On 4 December 2026 a separate GPT-6 Astra Pro instance completed a frozen reconstruction of all eight principal assertions, then read the whole current paper and compared each proof with its precise primary inputs. A separate complete newcomer reading checked the exposition. The accompanying comparison programs were rerun in initially empty folders using their delivered inputs. They test finite quotient permutations, ramification and normalization; the infinite topological conclusions rest on the proofs above. The separate effort setting is not exposed. No human has checked the paper. The original text and programs are dedicated to the public domain under CC0 1.0. The \href{\workbenchurl}{workbench} and \href{\recordurl}{permanent records} give the computations and the provenance of these results.
```

## Authors and works carried by the paper

The bibliography credit entries below are reproduced from the current source, retaining the authors, organizations, credited groups and companion-work titles exactly as recorded there. They identify the work acknowledged by this edition; they do not imply endorsement or a new verification of the cited work. Historical model authorship and checking roles are stated in the full Method note above.

Credit source: `papers/08_prime_fibres/SER_CONNES_prime_fibres.tex`.

```latex
\begin{thebibliography}{9}
\bibitem[Alp\"oge(2026)]{Alpoge2026}
Alp\"oge, L. (2026, November 20). \emph{Remark announcing a proof, with Claude, of the Riemann hypothesis and the generalized Riemann hypothesis for Dirichlet $L$-functions}, with a Lean archive. \url{https://alpo.ge/remark.pdf}.
\bibitem[Connes and Consani(2026a)]{CC}
Connes, A., \& Consani, C. (2026a). Knots, primes and class field theory. \emph{Contemporary Mathematics, 842}, 105--132. \url{https://doi.org/10.1090/conm/842/16852}.
\bibitem[Connes and Consani(2026b)]{CCJacobian}
Connes, A., \& Consani, C. (2026b). \emph{On the Jacobian of $\overline{\operatorname{Spec}\Z}$}. arXiv:2602.15941v1. \url{https://arxiv.org/abs/2602.15941}. Author's 53-page submitted version, Theorem 7.7, p.~33: \url{https://alainconnes.org/wp-content/uploads/JNcG2026-1.pdf}.
\bibitem[Deninger(2024)]{Deninger2024}
Deninger, C. (2024). \emph{Dynamical systems for arithmetic schemes}. arXiv:1807.06400v4. \url{https://arxiv.org/abs/1807.06400v4}.
\bibitem[Laca and Raeburn(1999)]{LR} Laca, M., \& Raeburn, I. (1999). \emph{The ideal structure of the Hecke $C^*$-algebra of Bost and Connes}. arXiv:math/9911134v1, Lemma 3.2 and Proposition 3.3. \url{https://arxiv.org/abs/math/9911134}.
\bibitem[Morishita(2026)]{Morishita2026}
Morishita, M. (2026). \emph{On a relation between Deninger's foliated dynamical systems and Connes--Consani's adelic spaces}. arXiv:2508.15971v5. \url{https://arxiv.org/abs/2508.15971v5}. To appear in \emph{M\"unster Journal of Mathematics}.
\bibitem[Sernau et al.(2026)]{GRHLean2026}
Sernau, L., with colleagues at Anthropic and Claude. (2026, November 25).
\emph{GRH for Dirichlet $L$-functions, in Lean 4} [Lean library; a shorter version of Alp\"oge's proof].
\url{https://github.com/lsernau/grh-lean}.

\bibitem[Boundary $K$-theory(2026)]{posted} \emph{Boundary $K$-theory of semilocal adele spaces, after Connes and Consani}, Hexagon 2612.00157v1 (2 December 2026), Theorem 5.1 and Theorem 1.5, with its proof in \S8.2. \url{https://hexagonmath.org/2612.00157v1}. Prepared second version (3 December 2026), same numbered statements and section.
\end{thebibliography}
```

## Deposit preparation

The abstract, dated version note and Method note above preserve the current source text. LaTeX notation is retained for fidelity. Subject and keywords are descriptive metadata; no MSC classification is assigned. This sheet records preparation only and does not record an upload or contact with the cited authors.
