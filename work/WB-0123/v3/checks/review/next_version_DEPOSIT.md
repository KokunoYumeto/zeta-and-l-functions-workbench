# Connes's cutoff trace formula over the rationals

## Edition and earlier work

Paper I. Prepared next version 2612.00153v3; it replaces 2612.00153v2 upon public deposit. This metadata sheet does not claim that a public deposit has occurred. The final edition is the reviewed next_version directory identified below, not the historical papers directory.

Printed date: 3 December 2026.

Source directory: `REVIEWS/2612.00153/next_version`. Main source: `paper.tex`.

## Abstract — verbatim current source

```latex
Connes identified the rational prolate cutoff in his trace formula for global fields. For every primitive Dirichlet character its defect converges on Schwartz frequency tests to the sum of the harmonic measures of all nontrivial zeros, counted with multiplicity and with no hypothesis on their location. The projection uses the full Gram matrix of the theta images and retains the two principal polar coordinates. By Alp\"oge's theorem its trace equals Weil's distribution on the Bruhat algebra of the rational idele class group. Locally the defect converges in trace norm to zero packets. A critical zero of multiplicity $m$ absorbs a line of area asymptotic to $m\pi/\log\Lambda$. The rescaled line and all its derivatives have uniform limits. Conductor and height estimates quantify absorption for moving critical zeros. A contour estimate uniform in clusters gives the harmonic limit also for periodic coefficients without an Euler product, including the Davenport--Heilbronn function. GPT-6 Astra (OpenAI) in ChatGPT Pro mode and Claude Opus~5.5 (Anthropic) at effort max produced and checked the work in the roles detailed below, with no human verification.
```

## Subject and keywords

**Subject:** Number theory; operator theory.

**Keywords:** Dirichlet characters; theta projection; prolate spheroidal functions; absorption lines; harmonic measure; polar trace.

## Method note — full current text

The following reproduces the complete current Method note, including its authorship, model and checking-scope qualifications. Its source cross-references are retained verbatim.

```latex
\section*{Note on method}
The original theorems and proofs were found and written by GPT-6 Astra (OpenAI, ChatGPT Pro
mode) in November 2026, in a run on Connes's cutoff formula after the proof of the Riemann
hypothesis. Separate instances of the same model made targeted proof checks of every
step of the chain and re-proved parts of it from the statements; their attempts at a
complete independent proof stopped at the local upper bound and the uniform mass
estimate. An earlier conditional form of the Gram, leakage and trace-comparison
arguments was checked by Claude Fable~5.2 (Anthropic) at effort max, and the local upper
bound, the uniform mass bound and the assembly by Claude Opus~5.5 (Anthropic) at effort
high. Claude Opus~5.5 at effort max then cut the present paper out of the
run's longer text, read every proof, and wrote the first part of Section~\ref{sec:numerics} and its
programs from the definitions of Section~\ref{sec:introduction}. The run's proof used an estimate of the
inverse Gram matrix by M\"obius sums and the classical zero-free region.
The first version retained that route in Remark~\ref{rem:moebius} without
its operator proof; the present version supplies the proof in
Proposition~\ref{prop:gram-control}. A second instance of
Claude Opus~5.5 at effort max, asked for an independent reading, read every proof, recomputed the numerical
comparison by another method, found Theorem~\ref{thm:leakage} and Proposition~\ref{prop:theta-control},
which replace that estimate, and wrote Section~\ref{sec:periodic} and the computation with zeros off the
line. The first instance then read the whole again and recomputed the rows $\kappa=2$ and $\kappa=6$ of the table of leakage
quotients in fifty to seventy digits by a program of its own; a third instance read Theorem~\ref{thm:leakage} and
Proposition~\ref{prop:theta-control} without having seen the other readings and tested the inequality by
another program. The first instance added part (iii) of Corollary~\ref{cor:davenport-heilbronn} and
Remark~\ref{rem:mass-necessary}, the latter from another run of GPT-6 Astra (ChatGPT Pro mode), and it found Theorem~\ref{thm:operator-form} and
Corollary~\ref{cor:absorption}; Corollary~\ref{cor:eigenvalues} is by the second instance. A fourth instance read these three and their proofs without the other readings. Two readers in a run of GPT-6 Astra (OpenAI,
ChatGPT Pro mode) refereed this text on 1 December; they found no mathematical error, and their three requests on it (Remark~\ref{rem:moebius},
the bound on the coefficients of a polynomial in the proof of Theorem~\ref{thm:leakage}, and the zero count in Section~\ref{sec:numerics})
are taken in.

For version 2 on 2 December 2026, separate instances of GPT-6 Astra
(OpenAI), ChatGPT Pro mode, reopened the
original arithmetic Gram proof, its analytic inputs, the replacement leakage
and theta-control proofs, and the original rational proof chain. The complete
arithmetic argument in Proposition~\ref{prop:gram-control} and the weighted-Mellin
proof of Corollary~\ref{cor:gram-subpolynomial} each received a targeted check
by an instance which did not write that proof. The fixed-character analytic
input of the latter is classical, and its primary source was reopened.
The revision also states the rational Weil formula in its unconditional form,
corrects the uses of the critical-line theorem and the published
Saias--Weingartner locators, and records the exact arithmetic dependence of
the original route. The inherited numerical tables were retained and were
not recomputed in this revision. These checks are targeted proof checks;
no new human review, complete independent re-proof, or formal verification
of the cutoff arguments is claimed. Version 3 was written on 3 December 2026 by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. It proves the area, derivatives and central asymptotic
of the observed lines, a uniform estimate for moving jets, the
finite prolate comparison and the two principal endpoint profiles and their sharp polar trace coefficient, and
identifies the two numerical Fourier numerators. Numerical records
are in the \href{\workbenchurl}{workbench}, indexed by the
\href{\recordurl}{permanent records}.
To the extent that any rights exist in this text, they are dedicated to the
public domain under CC0~1.0.
```

## Authors and works carried by the paper

The bibliography credit entries below are reproduced from the current source, retaining the authors, organizations, credited groups and companion-work titles exactly as recorded there. They identify the work acknowledged by this edition; they do not imply endorsement or a new verification of the cited work. Historical model authorship and checking roles are stated in the full Method note above.

Credit source: `REVIEWS/2612.00153/next_version/paper.tex`.

```latex
\begin{thebibliography}{99}
\bibitem[Alp\"oge(2026)]{alpoge2026}
Alp\"oge, L. (2026, November 20). Remark announcing a proof, with Claude, of the Riemann hypothesis and of the
generalized Riemann hypothesis for Dirichlet $L$-functions, with a Lean archive.
\url{https://alpo.ge/remark.pdf}.
\bibitem[Andrews et al.(2026)]{acl2026}
Andrews, R., Connes, A., \& La Gatta, A. (2026). The uncertainty
operator, the Weil ground state and the zeros of zeta: A numerical
study and conditional positivity of the Weil quadratic form.
\url{https://arxiv.org/abs/2611.13129}.
\bibitem[Bondarenko et al.(2023)]{bondarenko2023}
Bondarenko, A., Radchenko, D., \& Seip, K. (2023).
Fourier interpolation with zeros of zeta and $L$-functions.
\emph{Constructive Approximation, 57}, 405--461.
\url{https://doi.org/10.1007/s00365-022-09599-w}.
\bibitem[Burnol(2001)]{burnol2000}
Burnol, J.-F. (2001). An adelic causality problem related to abelian
$L$-functions. \emph{Journal of Number Theory, 87}(2), 253--269.
\url{https://arxiv.org/abs/math/0001013}.
\bibitem[Connes's cutoff over number fields(2026)]{cutofffields2026}
Claude Opus 5.5 (Anthropic). (2026, December). \emph{Connes's cutoff trace formula over number fields}.
\url{\recordurl}.
\bibitem[Connes(1999)]{connes1999}
Connes, A. (1999). Trace formula in noncommutative geometry and the
zeros of the Riemann zeta function. \emph{Selecta Mathematica, 5},
29--106. \url{https://arxiv.org/abs/math/9811068}.
\bibitem[Connes(2026)]{connes2026}
Connes, A. (2026). The Riemann hypothesis: Past, present and a letter through time.
\url{https://arxiv.org/abs/2602.04022}.
\bibitem[Connes and Consani(2021)]{cc2020}
Connes, A., \& Consani, C. (2021). Weil positivity and trace formula,
the archimedean place. \emph{Selecta Mathematica, 27}, Article 77.
\url{https://arxiv.org/abs/2006.13771}.
\bibitem[Connes and Consani(2023)]{cc2021}
Connes, A., \& Consani, C. (2023). Spectral triples and zeta-cycles.
\emph{L'Enseignement Math\'ematique, 69}(1--2), 93--148.
\url{https://arxiv.org/abs/2106.01715}.
\bibitem[Connes and Marcolli(2008)]{connesmarcolli2008}
Connes, A., \& Marcolli, M. (2008). \emph{Noncommutative geometry, quantum fields and
motives} (Colloquium Publications, Vol.~55). American Mathematical Society.
\bibitem[Connes and Moscovici(2021)]{cm2021}
Connes, A., \& Moscovici, H. (2021). Prolate spheroidal operator and
Zeta. \url{https://arxiv.org/abs/2112.05500}.
\bibitem[Connes et al.(2024)]{ccm2023}
Connes, A., Consani, C., \& Moscovici, H. (2024). Zeta zeros and
prolate wave operators: Semilocal adelic operators.
\emph{Annals of Functional Analysis, 15}(4), Article 87.
\url{https://arxiv.org/abs/2310.18423}.
\bibitem[Connes et al.(2025)]{ccm2025}
Connes, A., Consani, C., \& Moscovici, H. (2025). Zeta spectral triples.
\url{https://arxiv.org/abs/2511.22755}.
\bibitem[Connes et al.(2007)]{ccm2007}
Connes, A., Consani, C., \& Marcolli, M. (2007). The Weil proof and
the geometry of the adeles class space. \url{https://arxiv.org/abs/math/0703392}.
\bibitem[Davenport and Heilbronn(1936)]{davenportheilbronn1936}
Davenport, H., \& Heilbronn, H. (1936). On the zeros of certain Dirichlet series.
\emph{Journal of the London Mathematical Society, 11}, 181--185, 307--312.
\bibitem[Landau(1985)]{landau1985}
Landau, H. J. (1985). An overview of time and frequency limiting.
In J. F. Price (Ed.), \emph{Fourier techniques and applications}
(pp. 201--220). Plenum Press.
\url{https://doi.org/10.1007/978-1-4613-2525-3_12}.
\bibitem[Landau and Widom(1980)]{landauwidom1980}
Landau, H. J., \& Widom, H. (1980). Eigenvalue distribution of time
and frequency limiting. \emph{Journal of Mathematical Analysis and
Applications, 77}(2), 469--481.
\bibitem[Lean FRO and Mathlib Initiative(2026)]{alpogeverification}
Lean FRO and Mathlib Initiative. (2026, November 21).
Lean verification of the Riemann Hypothesis.
\url{https://leanprover-community.github.io/blog/posts/riemann-hypothesis/}.
\bibitem[Li(2015)]{li2015}
Li, X.-J. (2015). On the explicit formula related to Riemann's zeta-function. \emph{International Journal of Number
Theory, 11}(8), 2451--2486.
\bibitem[Li(2024)]{li2024}
Li, X.-J. (2024). A Hilbert--Schmidt integral operator and the Weil distribution.
\url{https://arxiv.org/abs/2404.13427}.
\bibitem[Li(2012)]{li2012}
Li, X.-J. (2012). Prolate spheroidal wave functions, Sonine spaces,
and the Riemann zeta function. \emph{Journal of Mathematical Analysis
and Applications, 389}(1), 379--393.
\url{https://doi.org/10.1016/j.jmaa.2011.11.068}.
\bibitem[Matom\"aki et al.(2023)]{mstt2023}
Matom\"aki, K., Shao, X., Tao, T., \& Ter\"av\"ainen, J. (2023).
Higher uniformity of arithmetic functions in short intervals I.
All intervals. \emph{Forum of Mathematics, Pi, 11}, Article e29.
\url{https://arxiv.org/abs/2204.03754}.
\bibitem[Meyer(2005)]{meyer2005}
Meyer, R. (2005). On a representation of the idele class group related
to primes and zeros of $L$-functions. \emph{Duke Mathematical Journal,
127}(3), 519--595. \url{https://doi.org/10.1215/S0012-7094-04-12734-4}.
\bibitem[Saias and Weingartner(2009)]{saiasweingartner2009}
Saias, E., \& Weingartner, A. (2009). Zeros of Dirichlet series with periodic
coefficients. \emph{Acta Arithmetica, 140}(4), 335--344.
\url{https://doi.org/10.4064/aa140-4-4}.
\bibitem[Sernau et al.(2026)]{grhlean}
Sernau, L., with colleagues at Anthropic and Claude. (2026, November 25). \emph{GRH for Dirichlet L-functions, in Lean 4}
[Lean library; a shorter version of Alp\"oge's proof].
\url{https://github.com/lsernau/grh-lean}.
\bibitem[Simoni\v{c}(2023)]{simonic2023}
Simoni\v{c}, A. (2023). Estimates for $L$-functions in the critical
strip under GRH with effective applications.
\emph{Mediterranean Journal of Mathematics, 20}, Article 87.
\url{https://doi.org/10.1007/s00009-023-02289-2}.
\bibitem[Sutherland(2026)]{mitverification}
Sutherland, A. V. (2026, November 24). Verification files for the
Lean proof of the Riemann Hypothesis. Massachusetts Institute of
Technology. \url{https://math.mit.edu/~drew/grh/}.
\end{thebibliography}
```

## Deposit preparation

The abstract, dated version note and Method note above preserve the current source text. LaTeX notation is retained for fidelity. Subject and keywords are descriptive metadata; no MSC classification is assigned. This sheet records preparation only and does not record an upload or contact with the cited authors.
