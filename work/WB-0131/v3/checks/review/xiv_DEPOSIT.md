# Exponential accuracy for finite packets of zeros in Connes's cutoff

## Edition and earlier work

Paper XIV. Current 4 December 2026 edition of Paper XIV, consolidating the preceding internal editions of this same manuscript. This sheet assigns no new publication identifier and makes no claim that a separate posted paper has been replaced.

Printed date: 4 December 2026.

Source directory: `papers/14_tapered_packets`. Main source: `SER_CONNES_exponential_packets.tex`.

### Current dated version note — verbatim source

```latex
\paragraph{Version of 4 December 2026.} The complete proofs remain in the main text: each later conclusion uses the same finite packet and its Gram matrix, so separating the proofs would obscure their shared hypotheses. The first section now states all six principal conclusions before the proof overview.
```

## Abstract — verbatim current source

```latex
Connes introduced simultaneous time and frequency cutoffs to recover the arithmetic trace distribution; the number-field trace formula of \cite{NF} approximates any fixed finite packet of simple critical zeros by eigenvalues to every inverse power of the logarithmic window length $L$. With a fixed physical taper and a length-dependent frequency cutoff, we recover cluster centers with exponentially small error in $L$. At a multiple zero the first shifts are simple and strictly interlace those for one lower degree. At even multiplicity every raw eigenvalue misses the ordinate by order $1/L$. At odd multiplicity only the middle eigenvalue is exponentially accurate. Each opposite pair recovers the ordinate exponentially. A common taper schedule matching a fixed seed through order proportional to $\log L$ gives the same accuracy for each ordered eigenvalue from two lengths. A multiple cluster forces an error of order at least $L^{-2}$ in a convergent holomorphic determinant preserving the raw eigenvalues. No location hypothesis on other zeros is needed. GPT-6 Astra Pro (OpenAI, ChatGPT Pro mode, 2--4 December 2026; separate effort setting unavailable) produced the work, separate instances checked it, and no human has verified it.
```

## Subject and keywords

**Subject:** Analytic number theory; spectral theory.

**Keywords:** finite zero packets; exponential approximation; tapered cutoffs; Mellin transforms; projection traces.

## Method note — full current text

The following reproduces the complete current Method note, including its authorship, model and checking-scope qualifications. Its source cross-references are retained verbatim.

```latex
\section*{Method and records}
This section records the production, independent checks and numerical scope.
GPT-6 Astra Pro (OpenAI, ChatGPT Pro mode, 2--3 December 2026; separate effort setting unavailable) produced the proof and exposition. A separate instance of the same model reconstructed the statement and read the full proof. Numerical checks of the convolution taper and of the splitting for two polynomial jets agreed with the estimates. The arithmetic capture and lower bounds used above are the cited results of the number-field cutoff paper. No human has checked this text. It is dedicated to the public domain under CC0~1.0. Workbench: \url{\workbenchurl}. Permanent record index: \url{\recordurl}.
The calibrated physical taper, its two-length reconstruction and the separate numerical pencil comparison were obtained and independently checked on 3 December 2026. On 4 December 2026, separate instances of GPT-6 Astra Pro (OpenAI, ChatGPT Pro mode; separate effort setting unavailable) made a frozen statement-first attempt and a whole-proof referee comparison; a separate whole-text reading examined the exposition, and all eight accompanying calculation programs for this paper and the real-quadratic companion were rerun in initially empty folders. The finite computations test the stated model matrices and counterchecks; the arithmetic capture and uniform analytic estimates are proved in the text and the precisely cited inputs.
```

## Authors and works carried by the paper

The bibliography credit entries below are reproduced from the current source, retaining the authors, organizations, credited groups and companion-work titles exactly as recorded there. They identify the work acknowledged by this edition; they do not imply endorsement or a new verification of the cited work. Historical model authorship and checking roles are stated in the full Method note above.

Credit source: `papers/14_tapered_packets/SER_CONNES_exponential_packets.tex`.

```latex
\begin{thebibliography}{9}
\bibitem{NF} \emph{Connes's cutoff trace formula over number fields}, Hexagon 2612.00155v1, 2 December 2026, Definition 1.1, Theorems 1.3, 1.9, 4.2, 5.3, Lemmas 5.1, 8.1. \url{https://hexagonmath.org/2612.00155}. % verified
\bibitem{Tartakoff} D. S. Tartakoff, Elementary proofs of analytic hypoellipticity for $\square_b$ and the $\overline\partial$-Neumann problem, Ast\'erisque 89--90 (1981), 85--116, Proposition~1.1, p.~86. \url{https://www.numdam.org/item/AST_1981__89-90__85_0/}.
\bibitem{dirzero} L. Alp\"oge with Claude, \emph{Remark}, 20 November 2026, p.~1, primitive Dirichlet zero theorem. \url{https://alpo.ge/remark.pdf}.
\bibitem{FiorilliJouve} D. Fiorilli and F. Jouve, \emph{Distribution of Frobenius elements in families of Galois extensions}, arXiv:2001.05428v2, Example~1.3, pp.~7--8. \url{https://arxiv.org/abs/2001.05428v2}.
\end{thebibliography}
```

## Deposit preparation

The abstract, dated version note and Method note above preserve the current source text. LaTeX notation is retained for fidelity. Subject and keywords are descriptive metadata; no MSC classification is assigned. This sheet records preparation only and does not record an upload or contact with the cited authors.
