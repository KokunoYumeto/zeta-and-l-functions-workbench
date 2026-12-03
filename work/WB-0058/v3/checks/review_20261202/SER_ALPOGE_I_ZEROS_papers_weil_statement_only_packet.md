# Clean statement-only packet: Weil main results

Prepared 2 December 2026. A separate worker should attack and reconstruct these statements without opening the producing paper or its proof-review files. The mathematical input is Alpöge’s announced zero-location theorem for zeta, cited at https://alpo.ge/remark.pdf, p.1. No simplicity assertion is an input.

Let Γ be the distinct signed ordinates of the nontrivial zeta zeros, and m_γ their positive-integer multiplicities. For f∈L²([−L,L]) put f̂(y)=∫f(t)e^(−iyt)dt and q_L(f)=Σ_(γ∈Γ)m_γ|f̂(γ)|², allowing +∞. Let a₁(L) be the infimum of q_L(f)/‖f‖₂² over nonzero smooth functions compactly supported in(−L,L), and μ=e^(2L).

## Admissible tests

```tex
An \emph{admissible test} is an even, continuous, integrable function $W:\R\to\R$ such that $W\ge0$ on $[-1,1]$, $W\le0$ outside $[-1,1]$,
\[
 \widehat W(y)=\int_\R W(v)e^{ivy}\,dv\ge0\quad(y\in\R),\qquad
 \int_\R W=1,\qquad M_2=\int_\R v^2|W(v)|\,dv<\infty.
\]
Put
\begin{equation}\label{eq-weil-constants}
 A=W(0),\qquad B=\int_{-1}^1|v|W(v)\,dv,\qquad d=\frac{3-A-B}2.
\end{equation}
```

## The all-window lower rate

```tex
Let $W$ be an admissible test with $A\le\frac{11}{10}$ and $d\le\frac{43}{50}$. There are constants $C,L_0>0$, depending only on $W$, such that, for every $L\ge L_0$ and every $f\in L^2([-L,L])$,
\begin{equation}\label{eq-weil-main-lower}
 q_L(f)\ge
 \exp\{-C e^{2L/d}L(1+\log L)\}\,\|f\|_2^2.
\end{equation}
```

The multiplicative bound referred to below is a₁((1/2)logμ)≥exp{−C μ^(1/d)logμ(1+loglogμ)} for all sufficiently largeμ.

## Three tests

```tex
The bound \eqref{eq-weil-main-mu} holds with $1/d$ equal to each of the following numbers.
\begin{enumerate}
\item $\frac65$, for the triangular test $W(v)=(1-|v|)_+$. This is Theorem~A of \citet{MoriRH2026}.
\item $1.1958141456\ldots$, the reciprocal of $\frac54-\frac c2\cot c$ with $c=1/\sqrt2$, for the test of Montgomery and Taylor.
\item $1.1910181727\ldots$, for the function of \citet{CGL2020} as corrected and certified by \citet{Wiktorowicz2026}; here $A=1.0038742696\ldots$, $B=0.3168902276\ldots$ and $d=0.8396177513\ldots$. That every exponent larger than this $1/d$ is possible is the theorem of \citet{Wiktorowicz2026}.
\end{enumerate}
```

## The three tests

```tex
The following functions are admissible tests and satisfy $A\le\frac{11}{10}$ and $\frac56\le d\le\frac{43}{50}$.
\begin{enumerate}
\item The triangular test $W_{\mathrm F}(v)=(1-|v|)_+$: $A=1$, $B=\frac13$, $d=\frac56$.
\item The Montgomery--Taylor test $W_{\mathrm{MT}}=f_0*\widetilde f_0$, where
\[
 f_0(v)=\frac{\cos(\sqrt2v)}{\sqrt2\sin c}
                \mathbf1_{[-1/2,1/2]}(v),\qquad c=\frac1{\sqrt2},\qquad
 \widetilde f_0(v)=f_0(-v).
\]
Here
\begin{align}
 A&=\tfrac14\csc^2c+\tfrac c2\cot c,
 &B&=\tfrac12+\tfrac c2\cot c-\tfrac14\csc^2c,\label{eq-weil-energy-exact}\\
 A+B&=\tfrac12+c\cot c,
 &d&=\tfrac54-\tfrac c2\cot c=0.8362503518\ldots.\label{eq-weil-energy-coarse}
\end{align}
\item The function $W_{\mathrm{CGL}}(v)=Rf(Rv)/\int_\R f$, where $f(x)=p(x^2)e^{-\pi x^2}$, $p$ is the polynomial of degree $81$ with rational coefficients obtained from the last row of the certificate \texttt{Z-40.txt} of \citet{CGL2020} by subtracting its value $7.126\ldots\cdot10^{-67}$ at $R^2$ from the constant term, and $R=1.00387426962\ldots$ is the rational number printed there, as in Section~3 of \citet{Wiktorowicz2026}, whose data file contains $R$ and the row. Here $A=1.003874269622423133\ldots$, $B=0.316890227699133785\ldots$ and $d=0.839617751339221540\ldots$.
\end{enumerate}
```

The test polynomials named above are published in CGL ancillary Z-40.txt and Wiktorowicz record https://zenodo.org/records/24416605. An exact derived rational input is available in checks/SER_ALPOGE_I_ZEROS_papers_weil_numeric_input.json; accessing that numerical input does not expose a proof. The primary numerical sources may also be opened independently. No proof, proof outline, pair bound or sampling reduction is provided in this packet.
