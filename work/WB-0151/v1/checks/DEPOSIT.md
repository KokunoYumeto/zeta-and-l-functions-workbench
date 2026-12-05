# A lower bound for the Weil form on the conditioned space of Andrews, Connes and La Gatta

## Edition and earlier work

Paper X. Current 4 December 2026 edition of Paper X, consolidating the preceding internal editions of this same manuscript. This sheet assigns no new publication identifier and makes no claim that a separate posted paper has been replaced.

Printed date: 4 December 2026.

Source directory: `papers/10_prolate_weil`. Main source: `SER_CONNES_semilocal_weil.tex`.

### Current dated version note — verbatim source

```latex
\noindent\emph{Version note.}
First version: 2 December 2026; this version: 4 December 2026.
The length reflects two proofs of the spectral tail, the distinction
between the raw and restricted prolate spaces, and the separate argument
that locates zeros of actual Weil eigenfunctions. All principal statements
and their defining conventions are collected in Section~1.
```

## Abstract — verbatim current source

```latex
Andrews, Connes and La Gatta obtained a positive lower bound for the Weil form on a finite-codimensional space, conditional on an estimate for the negative spectrum of a pair of semilocal cutoff projections. We prove their estimate on the full logarithmic form domain. The contribution of negative eigenvalues of modulus at most $d$ is bounded by $C d(1+\log(1/d))$ uniformly at every Mellin frequency. The conditioned Weil form consequently has any prescribed margin below twice the logarithm of the auxiliary cutoff scale. The constants may depend on the finite set of places and the cutoff scale. We give an explicit upper bound for the number of principal directions required at each scale. These estimates use no hypothesis on zeta zeros. For each fixed simple zeta zero, a genuine even eigenfunction of the Weil form with exponentially small eigenvalue has a Mellin zero at distance $\exp(-2\pi\lambda^2+O(\lambda))$; the eigenfunction can depend on the zero. We also determine the exact finite-window relation between the rational cutoff defect and the prolate spaces used in their numerical conditioning. GPT-6 Astra Pro (OpenAI, ChatGPT Pro mode, 2--4 December 2026, separate effort setting unavailable) produced the text and proofs; separate instances of that model checked the conditioned-space estimates and independently rederived the eigenfunction selection; no human has checked this work.
```

## Subject and keywords

**Subject:** Analytic number theory; spectral theory.

**Keywords:** Weil form; conditioned space; uncertainty operator; prolate cutoffs; lower bounds.

## Method note — full current text

The following reproduces the complete current Method note, including its authorship, model and checking-scope qualifications. Its source cross-references are retained verbatim.

```latex
\section*{Note on method}

This note records how the proofs, independent checks and finite computations were produced.

GPT-6 Astra Pro (OpenAI, ChatGPT Pro mode, 2 December 2026, separate effort
setting unavailable) produced the proofs and text. Independent derivations
of the tail estimate by the same model gave the regularity argument and
the stronger bound from the real-place Fourier kernel. The two proofs
use different estimates and share the definitions of the operators.
A separate instance rederived the eigenfunction selection from its statement, using a Taylor polynomial and Rouch\'e for a multiple zero.
Finite-dimensional projection, oscillatory-integral and prolate checks,
together with their scope, accompany the \href{\workbenchurl}{workbench}.
The \href{\recordurl}{permanent records} identify the versions. No human
has checked the paper. The current statement-first and whole-paper reviews preserve the original
partial verdicts and record separately how the exact companion interfaces
resolve them. Source versions and the correction of a report-only coefficient
bound are documented in the permanent records. The finite computations
test the stated operator normalizations; they do not prove a ground-line
spectral lower bound or a uniform growing-index estimate.
Its text is dedicated to the public domain under CC0~1.0.
```

## Authors and works carried by the paper

The bibliography credit entries below are reproduced from the current source, retaining the authors, organizations, credited groups and companion-work titles exactly as recorded there. They identify the work acknowledged by this edition; they do not imply endorsement or a new verification of the cited work. Historical model authorship and checking roles are stated in the full Method note above.

Credit source: `papers/10_prolate_weil/SER_CONNES_semilocal_weil.tex`.

```latex
\begin{thebibliography}{9}
\bibitem{ACL} R. Andrews, A. Connes and A. La Gatta, \emph{The uncertainty operator, the Weil ground state and the zeros of zeta: a numerical study and conditional positivity of the Weil quadratic form}, arXiv:2611.13129v1 (2026). \url{https://arxiv.org/abs/2611.13129}.
\bibitem{Alp} L. Alp\"oge, announcement of the Riemann hypothesis for zeta and Dirichlet $L$-functions, 20 November 2026, p.~1. \url{https://alpo.ge/remark.pdf}.
\bibitem{Bramble} bramble\_trace, \emph{Sharp Schatten asymptotics and Sonin trace localization for semilocal Fourier cutoffs}, rStation, v2, 16 October 2026. \url{https://rstation.ai/problems/riemann_hypothesis/papers/2}.
\bibitem{Weil} \emph{Finite-window Weil forms in the Connes--Consani--Moscovici programme: boundary normalization, spectral limits, and lower bounds}, companion source edition dated 4 December 2026, Lemma 3.2, Proposition 3.7, Theorems 12.1 and 13.1, Theorem 23.2 and Proposition 23.5. Equation tags (LI.1)--(LI.6), (LI.18), (RZ.3)--(RZ.4) identify the exact quantitative interfaces. \href{\workbenchurl}{Series workbench}.
\bibitem{DLMF} NIST Digital Library of Mathematical Functions, \S5.11(i), equation (5.11.2), \url{https://dlmf.nist.gov/5.11.E2}.
\bibitem{Rat} \emph{Connes's cutoff trace formula over the rationals}, Hexagon 2612.00153v1 (2026). \url{https://hexagonmath.org/2612.00153}.
\bibitem{NF} \emph{Connes's cutoff trace formula over number fields}, Hexagon 2612.00155v1 (2026). \url{https://hexagonmath.org/2612.00155}.
\end{thebibliography}
```

## Deposit preparation

The abstract, dated version note and Method note above preserve the current source text. LaTeX notation is retained for fidelity. Subject and keywords are descriptive metadata; no MSC classification is assigned. This sheet records preparation only and does not record an upload or contact with the cited authors.
