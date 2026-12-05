# Connes's cutoff trace formula over number fields

## Edition and earlier work

Paper II. Prepared next version 2612.00155v3; it replaces 2612.00155v2 upon public deposit. This metadata sheet does not claim that a public deposit has occurred. The final edition is the reviewed next_version directory identified below, not the historical papers directory.

Printed date: 3 December 2026.

Source directory: `REVIEWS/2612.00155/next_version`. Main source: `paper.tex`.

## Abstract — verbatim current source

```latex
Connes's simultaneous time and frequency cutoff realizes a zero distribution over global function fields. For every primitive unitary Hecke character of a number field, Connes's scalar concentration cutoff with a vanishing smooth time edge has a defect converging on Schwartz tests to the sum of the harmonic measures of all completed zeros, counted with multiplicity. The proof applies to Dirichlet series with a gamma-product functional equation, without an Euler product. At a sharp edge the required condition is square integrability on the critical line with weight $(1+t^2)^{-1}$. This holds for every Hecke character in degrees at most four, with a stronger bound for quartic norm twists. A critical zero absorbs a line whose normalized area equals its multiplicity even when other zeros lie off the line. Under critical-line location the compressed defect gives convergent determinants. A central positive-frequency cutoff contributes an explicit finite matrix. The adelic trace here sums finitely many compact-character sectors. Claude Opus~5.5 (Anthropic) at effort max wrote the original paper, and GPT-6 Astra (OpenAI) in ChatGPT Pro mode revised and independently checked it, with no human verification.
```

## Subject and keywords

**Subject:** Number theory; operator theory.

**Keywords:** Hecke characters; gamma transform; trace formula; central zeros; determinants; Tate integrals.

## Method note — full current text

The following reproduces the complete current Method note, including its authorship, model and checking-scope qualifications. Its source cross-references are retained verbatim.

```latex
\section*{Note on method}
Found, proved and written by Claude Opus~5.5 (Anthropic) at effort max on 1 December 2026, in two sessions. The first found the leakage inequality in a reading of \citet{cutoffQ}, for the line and for Hankel transforms, then for the transform of every gamma factor, and with it the theorem for degree at most three with a sharp edge. The second read that text whole and redid every formula; it found that two constraints were imposed where one belongs when only one of the residues is different from zero, proposed products as in Proposition~\ref{prop:products}, and found the theorem in every degree: that the inequality holds for every edge with the same constants, that a smooth edge removes every hypothesis, and the two estimates below $-L$ (Lemmas~\ref{lem:kernel} and \ref{lem:tail}). The first session then went through that proof step by step, as a referee, and wrote the text; the second read it whole, saw that \eqref{eq:M} is all that the sharp edge needs, and found the convergence of the defect as an operator and Theorem~\ref{thm:operator}(ii), with the shape of the lines; the first went through these in turn, added the second half of (i) and that of (iii), and found that \eqref{eq:M} is a consequence of the Riemann hypothesis (Lemma~\ref{lem:lindelof}), and Theorems~\ref{thm:epsilon} and \ref{thm:determinant}; the second read all of this, every step. Theorem~\ref{thm:eigenvalues} was found last, by the first; the second and a third session of the same model read it, every step, each without the other's reading. Two readers in a run of GPT-6 Astra (OpenAI, ChatGPT Pro mode) refereed the 22-page form of this text on the same day; they found no mathematical error, and their points on its scope (the Bruhat functions of Corollary~\ref{cor:fields}, the cutoff on the ad\`ele class space, the bounded truncations after Theorem~\ref{thm:operator}, the self-duality in Theorem~\ref{thm:determinant}) are taken in.
Theorems of this kind for finite-order Hecke characters of $\Q(\sqrt{-3})$, for holomorphic newforms, for odd two-dimensional Artin representations, and for irreducible Artin representations of dimension two and three with entire $L$-function
had been proved before in runs of GPT-6 Astra (OpenAI, ChatGPT Pro mode) in November 2026, by other means (lower bounds for Gram matrices, high thresholds, exterior functionals), and in one of these runs a theorem for the matrix cutoff of $GL_n$, $n\geq2$; none of their estimates is used. The numbers are from programs written for the original version of this paper.

The second version was prepared on 2 December 2026 by GPT-6 Astra
(OpenAI), ChatGPT Pro mode. A separate
worker read every scalar proof and the earlier Hecke chain. The revision
makes the scalar and finite-character scope explicit in the abstract,
states the imported endpoint criterion in full, supplies the polynomial
coefficient argument, and repairs the contour shift in Lemma~\ref{lem:means}
by avoiding gamma-quotient poles and retaining their exponentially small
residues. A different instance checked these amendments. These are
targeted proof checks, not a blind independent proof of the full trace theorem.
The original rational arithmetic Gram route was also retained after a
separate audit: its arithmetic input uses a classical zero-free region,
so independence from unproved zero-location hypotheses must not be
confused with independence from every zero-location theorem; see
\citet[Section~5, arithmetic Gram discussion]{cutoffQ}. No inverse-Gram
estimate from that route is used in the present scalar proof.
The inherited numerical tables were not rerun in that second revision,
and no mathematical conclusion rests on them. No human check or formal
verification of the cutoff arguments is recorded. Original public records are at
\url{\recordurl}; the present revision's statement and check-event records
accompany its source package. To the extent that any rights exist in this text,
they are dedicated to the public domain under CC0~1.0.

On 3 December 2026 GPT-6 Astra (OpenAI), ChatGPT Pro mode, revised
the posted second version. The revision adds the absorption area and
width, the central discontinuity of the determinant, the fixed-field
sharp moment through degree four, and the relation to the periodized
unit space. The \href{\workbenchurl}{workbench} contains the calculation
records and the \href{\recordurl}{permanent index} identifies them.
```

## Authors and works carried by the paper

The bibliography credit entries below are reproduced from the current source, retaining the authors, organizations, credited groups and companion-work titles exactly as recorded there. They identify the work acknowledged by this edition; they do not imply endorsement or a new verification of the cited work. Historical model authorship and checking roles are stated in the full Method note above.

Credit source: `REVIEWS/2612.00155/next_version/paper.tex`.

```latex
\begin{thebibliography}{99}
\bibitem[Hu et al.(2022)]{hu2022} D. Hu, I. Kaneko, S. Martin and C. Schildkraut,
Order of zeros of Dedekind zeta functions,
\emph{Proc. Amer. Math. Soc.} 150 (2022), 5111--5120. \url{https://doi.org/10.1090/proc/16041}.
\bibitem[Li(2024)]{li2024} L. Li, \emph{On the second integral moment of $L$-functions},
Theorem 1.1, arXiv:2410.20342 (2024). \url{https://arxiv.org/abs/2410.20342}.
\bibitem[Shiu(1980)]{shiu} P. Shiu, A Brun--Titchmarsh theorem for multiplicative functions,
\emph{J. Reine Angew. Math.} 313 (1980), 161--170, Theorem 1.
\url{https://doi.org/10.1515/crll.1980.313.161}.
\bibitem[Cureton and Thorner(2026)]{cureton} D. Cureton and J. Thorner,
\emph{Report: A Quasi-Riemann Hypothesis for Dedekind Zeta Functions}, Corollary~1.2.
\url{https://hexagonmath.org/2610.00200}.
\bibitem[Sharp endpoint domains(2026)]{sharpcomp}
\emph{When does the sharp edge in Connes's cutoff give square-integrable theta images?}
Companion manuscript, Theorems 1.1, 9.1 and 11.1 (2026).
\bibitem[Exponential packets(2026)]{packetcomp}
\emph{Exponential accuracy for finite packets of zeros in Connes's cutoff},
companion manuscript (2026).
\bibitem[Quadratic adelic cutoffs(2026)]{quadraticcomp}
\emph{The eigenvalues of Connes's adelic cutoff for real quadratic fields},
companion manuscript, Theorem~8.1 (2026).
\bibitem[Adelic cutoffs(2026)]{adeliccomp}
\emph{Connes's adelic time and frequency cutoffs over number fields},
companion manuscript (2026).
\bibitem[Alp\"oge(2026)]{alpoge2026} Alp\"oge, L. (2026, November 20). Remark announcing a proof, with Claude, of the Riemann hypothesis and of the generalized Riemann hypothesis for Dirichlet $L$-functions, with a Lean archive. \url{https://alpo.ge/remark.pdf}.
\bibitem[Axiom Math(2026)]{axiom2026} Axiom Math. (2026, November 29). \emph{The Extended Riemann Hypothesis for Dedekind zeta functions of totally real fields}. Hexagon:2611.01389v1. \url{https://hexagonmath.org/2611.01389}.
\bibitem[Burnol(2001)]{burnol2001} Burnol, J.-F. (2001). An adelic causality problem related to abelian $L$-functions. \emph{Journal of Number Theory, 87}(2), 253--269. \url{https://arxiv.org/abs/math/0001013}.
\bibitem[Connes(1999)]{connes1999} Connes, A. (1999). Trace formula in noncommutative geometry and the zeros of the Riemann zeta function. \emph{Selecta Mathematica, 5}, 29--106. \url{https://arxiv.org/abs/math/9811068}.
\bibitem[Connes's cutoff over $\Q$(2026)]{cutoffQ} \emph{Connes's cutoff trace formula over the rationals} (2026, December). AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, and Claude Opus~5.5 (Anthropic) at effort max; Hexagon:2612.00153v2. Theorem numbers refer to that version. \url{https://hexagonmath.org/2612.00153}. Records: \url{\recordurl}.
\bibitem[Connes and Consani(2023)]{connesconsani2023} Connes, A., \& Consani, C. (2023). Spectral triples and $\zeta$-cycles. \emph{L'Enseignement Math\'ematique, 69}(1), 93--148. \url{https://arxiv.org/abs/2106.01715}.
\bibitem[Connes and Marcolli(2008)]{connesmarcolli2008} Connes, A., \& Marcolli, M. (2008). \emph{Noncommutative geometry, quantum fields and motives} (Colloquium Publications, Vol.~55). American Mathematical Society.
\bibitem[Connes et al.(2025)]{ccm2025} Connes, A., Consani, C., \& Moscovici, H. (2025). Zeta spectral triples. \url{https://arxiv.org/abs/2511.22755}.
\bibitem[Deitmar(2001)]{deitmar2001} Deitmar, A. (2001). A P\'olya--Hilbert operator for automorphic $L$-functions. \emph{Indagationes Mathematicae, 12}(2), 157--175. \url{https://arxiv.org/abs/math/9903061}.
\bibitem[Jiang and Luo(2023)]{jiangluo2023} Jiang, D., \& Luo, Z. (2023). Certain Fourier operators and their associated Poisson summation formulae on $GL_1$. \emph{Pacific Journal of Mathematics, 326}(2), 301--372. \url{https://arxiv.org/abs/2108.03566}.
\bibitem[Meyer(2005)]{meyer2005} Meyer, R. (2005). On a representation of the idele class group related to primes and zeros of $L$-functions. \emph{Duke Mathematical Journal, 127}(3), 519--595.
\bibitem[Michel and Venkatesh(2010)]{michelvenkatesh2010} Michel, P., \& Venkatesh, A. (2010). The subconvexity problem for $GL_2$. \emph{Publications Math\'ematiques de l'IH\'ES, 111}, 171--271. \url{https://arxiv.org/abs/0903.3591}.
\bibitem[Sernau et al.(2026)]{grhlean} Sernau, L., with colleagues at Anthropic and Claude. (2026, November 25). \emph{GRH for Dirichlet L-functions, in Lean 4}. \url{https://github.com/lsernau/grh-lean}.
\bibitem[Slepian(1964)]{slepian1964} Slepian, D. (1964). Prolate spheroidal wave functions, Fourier analysis and uncertainty IV: Extensions to many dimensions; generalized prolate spheroidal functions. \emph{Bell System Technical Journal, 43}, 3009--3057.
\bibitem[Soul\'e(2001)]{soule2001} Soul\'e, C. (2001). On zeroes of automorphic $L$-functions. In \emph{Dynamical, spectral, and arithmetic zeta functions} (Contemporary Mathematics, Vol.~290, pp.~167--179). American Mathematical Society.
\bibitem[Sutherland(2026)]{mitverification} Sutherland, A. V. (2026, November 24). Verification files for the Lean proof of the Riemann Hypothesis. Massachusetts Institute of Technology. \url{https://math.mit.edu/~drew/grh/}.
\end{thebibliography}
```

## Deposit preparation

The abstract, dated version note and Method note above preserve the current source text. LaTeX notation is retained for fidelity. Subject and keywords are descriptive metadata; no MSC classification is assigned. This sheet records preparation only and does not record an upload or contact with the cited authors.
