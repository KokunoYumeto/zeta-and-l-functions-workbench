# Complete checked proofs for the continuation of the Connes series

Model: GPT-6 Astra Pro. Separate reasoning-effort setting: not exposed by the runtime. Prepared 2 December 2026.

## Purpose and reading order

This is the requested complete proof handoff for results of the 101-page original that are absent from, or quantitatively stronger than, the two revised scalar papers. It contains the definitions, full statements and complete proofs, not a list of claims or proof sketches. The corresponding source modules were checked by separate assigned readers; new mathematical corrections and unconditional specializations received a further check by an instance that did not write them. CHECK_EVENTS.tsv gives the event type for each stable statement identifier.

Read Part I for complex-place normalization and the deep Hecke estimates; Part II for the concrete Hankel geometry, the natural-threshold proof, holomorphic newforms, Artin induction, the programme and exact matrix normalization; Part III for multiplicity, moments/inertia and the unconditional shell counts. Within Part II the raw Hankel modules logically precede applications in Part I. The dependency table at the end resolves every reference, so this editorial order does not introduce an unspoken hypothesis.

This is an annotated proof edition for the series, not a new paper. Existing supplied successor results are used by exact statement and location. The proofs of those external successor theorems are not duplicated or described as re-proved in this run. Some old lemmas that are also contained in a revised scalar paper are retained within a complete quantitative module to make its proof usable; no new novelty is claimed for them.

## Notation and reusable conventions

In the exact LaTeX portions, the macros R, C, Q and Z denote the standard number systems; Tr is the operator trace and supp is support. The following definitions make those portions directly reusable:

```latex
\newcommand{\R}{\mathbb R}
\newcommand{\C}{\mathbb C}
\newcommand{\Q}{\mathbb Q}
\newcommand{\Z}{\mathbb Z}
\newcommand{\Tr}{\operatorname{Tr}}
\newcommand{\supp}{\operatorname{supp}}
```

Logarithmic time is \(t=\log u\), \(U\psi(t)=e^{t/2}\psi(e^t)\), and \(S_L=1_{[-L,L]}\). The Fourier transform is \(\widehat f(\tau)=\int f(t)e^{i\tau t}\,dt\), with Plancherel measure \(d\tau/(2\pi)\). A bounded symbol a defines \(C_a=\mathcal F^{-1}a\mathcal F\). The translate is \((\tau_rf)(t)=f(t-r)\). The symbols \(\mathcal S_1,\mathcal S_2\) denote trace and Hilbert–Schmidt ideals. All conductor, character, form and gamma-parameter constants are fixed unless a displayed result explicitly gives other uniformity.

For a zero \(\rho=1/2+\alpha+i\gamma\), its harmonic measure is
\[
 d\mu_\rho(\tau)=\frac{|\alpha|}{\pi((\tau-\gamma)^2+\alpha^2)}\,d\tau
 \quad(\alpha\ne0),\qquad d\mu_\rho=\delta_\gamma\quad(\alpha=0).
\]
Multiplicity is always retained. The complete finite-packet proof, sign correction and quantitative band theorem are in the revised rational paper under labels thm:finite-packet, prop:sign and thm:band-bound. The full endpoint criterion and its proof are there under thm:endpoint-local-criterion; it is restated, with credit, in the revised number-field paper. These known inputs are cited rather than re-proved.

For \(H(z)=\int h(t)e^{zt}\,dt\), \(\mathfrak B(h)=\sum_\rho m_\rho\int H(i\tau)\,d\mu_\rho(\tau)\), while \(\mathfrak W(h)=\sum_\rho m_\rho H(\rho-1/2)\). The original zero-count hypotheses justify the indicated absolute convergence. When the relevant zero-location theorem puts all zeros on the line, these two distributions coincide term by term.

## Scope of current inputs

Alpöge's supplied theorem covers every Dirichlet modulus and character; the exact four predicates were read in Statements.lean. Public verification records were checked, but this run did not replay the Lean kernels. Abelian norm-descended sectors use the Dirichlet theorem. The totally-real/CM and same-sign assertions use Axiom Math's exact stated three-literature-input standing. General finite-order Hecke characters use the separately specified half-plane theorem; no general Hecke GRH is assumed without being named.

The later supplied Artin and matrix cutoffs are cited at connes_prolate_artin_GLn/main_results.tex, thm:intro-traces, thm:intro-matrix and thm:intro-general-harmonic-traces. Their scopes were read in this run; their whole proofs were not re-audited here. In particular the specified short matrix-ball window has zero local defect, while the calibrated complete-harmonic family has the all-zero limit. Neither statement is substituted for an arbitrary matrix regularizer.


## Part I. Complex-place and quantitative Hecke modules

### Complete retained Hecke proof modules

Model: GPT-6 Astra Pro. Separate effort parameter: not exposed. Check: targeted proof reading by `/root/number_fields`, 2 December 2026.

These are complete retained statements and proofs from the supplied original authored manuscript, assembled here because the series requires the quantitative results absent from the two fixed-threshold papers. LaTeX source notation is retained inside each module so that every equation is exact and the later series can reuse it without transcription. Cross-references between modules refer to the original labels. The Hankel raw/high-concentration lemmas and natural-threshold theorem are carried by the extensions audit; rational finite-packet and endpoint lemmas are carried by the rational audit. Those established inputs are referenced, not re-proved. No third-party paper is reproduced.

The sole textual correction in the modules is the no-zero-location provenance sentence in `prop:hecke-deep-zero-jets`; its mathematical statement is unchanged. The separate unconditional half-plane consequence follows after the modules.


## Complex-place normalization and the band comparison

Source: `pro_original/extensions_sections.tex`, lines 1–235; check events are recorded by original theorem labels. All displayed proof steps below were read in this run.

```latex
\section{Finite-order Hecke characters at a complex place}
\label{sec:complex-place}
The zero-distribution estimate extends directly to Hecke functions, but
the archimedean cutoff changes from a Fourier to a Hankel concentration
problem.

Let $K=\Q(\sqrt{-3})$, let $\mathbb A_K$ denote its adele ring, and let
$C_K=K^\times\backslash\mathbb A_K^\times$ have its idelic norm
$|\cdot|:C_K\to\R_{>0}$. Give the compact norm-one subgroup Haar
measure one and the norm variable measure $dr/r$. The finite-order
test algebra considered here consists of the finite sums
\[
 h(c)=\sum_{\chi\in F}h_\chi(\log|c|)\overline{\chi(c)},
 \qquad h_\chi\in C_c^\infty(\R),
\]
where $F$ is a finite set of continuous finite-order characters of
$C_K$. These characters are trivial on the connected norm subgroup
and at the complex infinite place. This algebra specifies the
finite-order sectors; it is not the full Bruhat algebra with all
infinity types. Write $\mathfrak f_\chi$ for the primitive conductor,
$Q_\chi=3N\mathfrak f_\chi$, and $c_\chi=2\pi/\sqrt{Q_\chi}$.
The completed Hecke function has factor
\[
 \Lambda_K(s,\chi)=c_\chi^{-s}\Gamma(s)L_K(s,\chi),
 \qquad
 \Lambda_K(s,\chi)=\epsilon_\chi
                      \Lambda_K(1-s,\overline\chi),
 \quad |\epsilon_\chi|=1,
\]
up to a fixed nonzero normalization constant. In particular its gamma
factor has argument $s$, rather than a real-place half argument.

\begin{proposition}[The complex-place concentration operator]
\label{prop:complex-concentration}
For $c>0$ define
\[
 (\mathcal H_c\varphi)(y)
      =c\int_0^\infty J_0(2c\sqrt{xy})\varphi(x)\,dx,
 \qquad
 (T_X\varphi)(x)=\mathbf1_{(0,X)}(x)\varphi(x).
\]
Here $J_0$ is the Bessel function of the first kind and order zero.
The operator $\mathcal H_c$ extends to a unitary involution of
$L^2((0,\infty),dx)$. For $\varphi\in C_c^\infty((0,\infty))$ its
Mellin transform satisfies, initially for $0<\Re s<1$ and then
by meromorphic continuation,
\begin{equation}\label{eq:hankel-mellin}
 \mathcal M(\mathcal H_c\varphi)(s)
   =c^{1-2s}\frac{\Gamma(s)}{\Gamma(1-s)}
                       \mathcal M\varphi(1-s),
 \qquad
 \mathcal M\varphi(s)=\int_0^\infty\varphi(x)x^{s-1}\,dx.
\end{equation}
The positive contraction
$A_{X,Y}=T_X\mathcal H_cT_Y\mathcal H_cT_X$ is trace class and, with
$Z=2c\sqrt{XY}$,
\begin{equation}\label{eq:hankel-trace}
 \Tr A_{X,Y}
   =\int_0^Z tJ_0(t)^2\log(Z/t)\,dt
   =\frac Z\pi+O(\log(2+Z))\qquad(Z\to\infty).
\end{equation}
\end{proposition}

\begin{proof}
For the Euclidean Fourier transform on $\R^2$ with kernel
$e^{-2\pi i x\cdot\xi}$, polar coordinates applied to
$f(z)=\varphi(|z|^2)$ give
\[
 \widehat f(\xi)
   =\pi\int_0^\infty J_0(2\pi\sqrt{x|\xi|^2})\varphi(x)\,dx.
\]
Moreover $\|f\|_2^2=\pi\|\varphi\|_2^2$. Fourier unitarity and
Fourier inversion on radial functions prove the assertion for $c=\pi$.
For general $c$, apply the unitary dilation
$g(y)\mapsto(c/\pi)g((c/\pi)^2y)$ after $\mathcal H_\pi$.
The dilation covariance of Fourier inversion shows that its square
is again the identity.

In the Mellin integral substitute $t=2c\sqrt{xy}$ and use
\[
 \int_0^\infty t^{2s-1}J_0(t)\,dt
       =2^{2s-1}\frac{\Gamma(s)}{\Gamma(1-s)}.
\]
The interchange is absolutely justified for $0<\Re s<1/4$; continuation
gives \eqref{eq:hankel-mellin}. The two projections and the unitary
involution show $0\leq A_{X,Y}\leq I$. Its trace is the squared
Hilbert--Schmidt norm of $T_Y\mathcal H_cT_X$, namely
\[
 c^2\int_0^X\int_0^Y J_0(2c\sqrt{xy})^2\,dy\,dx.
\]
Set $x=Xu^2$, $y=Yv^2$, and integrate first with respect to the
product $uv$ to obtain the first equality in \eqref{eq:hankel-trace}.
The identity
$\int_0^ZtJ_0(t)^2dt=\tfrac12Z^2(J_0(Z)^2+J_1(Z)^2)$ gives
\[
 \frac d{dZ}\Tr A_{X,Y}
       =\frac Z2\bigl(J_0(Z)^2+J_1(Z)^2\bigr)
       =\frac1\pi+O(Z^{-1}).
\]
The last equality follows from the Bessel asymptotic expansions.
Integration from a fixed positive value proves the asserted error.
\end{proof}

This is the finite Hankel, or circular prolate, concentration problem;
see \citet[Section~1]{boulsane2017} for its standard radius-variable
normalization. The norm-variable theta map must also be centered:
\[
\Theta_\chi\varphi(x)=\sqrt{x}
       \sum_{\mathfrak a}\chi(\mathfrak a)\varphi(N\mathfrak a\,x).
\]
Initially for $\Re s>1$ the uncorrected sum satisfies
$\int_0^\infty\Theta_\chi\varphi(x)x^{s-1/2}dx/x
=L_K(s,\chi)\mathcal M\varphi(s)$.
The logarithmic map used in the cutoff is
$E_\chi\varphi(t)=\Theta_\chi\varphi(e^t)
-\mathbf1_{\chi=1}r_KI\varphi\,e^{-t/2}$.
Its principal continuation requires the pole subtraction. Formula
\eqref{eq:hankel-mellin} matches the Hecke functional equation; a
one-dimensional sine or cosine transform does not. The concentration
trace \eqref{eq:hankel-trace} is therefore a normalization result,
not a comparison of the Hecke theta-image projection with a zero
distribution.


Theorem~\ref{nh:theorem}, followed by the finite-character sum
above, proves the trace and measure assertions of
Theorem~\ref{thm:main-hecke}. The following comparison proves
its half-plane assertion and makes the conductor dependence explicit.

\subsection{A Hecke half-plane and the cubic example}
\begin{corollary}[What a Hecke half-plane gives]
\label{cor:hecke-band}
Fix a finite-order Hecke character $\chi$ and assume that
$L_K(s,\chi)$ has no zeros for $\Re s>\theta$, where
$1/2\leq\theta<1$. Put $\delta=\theta-1/2$ and
\[
 Z_{2,\chi}=\sum_\rho\frac{m_\rho}{1+(\Im\rho)^2}.
\]
For every logarithmic test $h_\chi\in C_c^\infty(\R)$,
\begin{equation}\label{eq:hecke-band}
 |\mathfrak B_\chi(h_\chi)-\mathfrak W_\chi(h_\chi)|
     \leq2\delta\mathcal N_\delta(h_\chi)Z_{2,\chi}.
\end{equation}
The sum is finite and, for finite-order characters of the fixed field,
$Z_{2,\chi}\ll_K\log(2+Q_\chi)$. By
Theorem~\ref{thm:main-hecke}, $\mathfrak B_\chi$ is the limit of
the trace defect of every fixed-threshold Hankel selection, so the same
inequality bounds that trace limit's deviation from Weil's distribution.
\end{corollary}

\begin{proof}
Conjugation of coefficients followed by the functional equation
reflects the zero divisor by $\rho\mapsto1-\overline\rho$. The
half-plane therefore confines it to $|\Re\rho-1/2|\leq\delta$.
Here is the conductor-uniform zero count needed for the second assertion.
Put $F_\chi(s)=(s-1)^{\mathbf1_{\chi=1}}L_K(s,\chi)$, which is
entire. The absolutely convergent Euler product on $\Re s=2$ gives
$|F_\chi(2+iT)|\geq\zeta_K(2)^{-1}$. The same product bounds
$L_K$ uniformly to the right of this line. The functional equation,
Stirling's formula on the left boundary of a fixed strip, and the
Phragm\'en--Lindel\"of theorem between those boundaries give
\[
 \max_{|s-(2+iT)|\leq4}|F_\chi(s)|
                    \leq C_K\bigl(Q_\chi(3+|T|)^2\bigr)^C,
\]
with a fixed exponent $C$. The removal of the principal pole makes
the same bound valid for bounded $T$; the gamma factors and degree
are fixed throughout this family. Jensen's formula between the
concentric radii three and four therefore bounds the number of zeros
with $0<\Re\rho<1$ and $|\Im\rho-T|\leq1/2$ by
$C_K\log(Q_\chi(3+|T|)^2)$, counting multiplicities. Summing these
unit-interval bounds gives
$N_\chi(T)\ll_K(T+1)\log(Q_\chi(T+3)^2)$. Summation against
$(1+T^2)^{-1}$ now gives
$Z_{2,\chi}\ll_K\log(2+Q_\chi)$.
Apply Theorem~\ref{thm:band-bound} to this divisor and the trace
limit proved in Theorem~\ref{nh:theorem}.
\end{proof}

The external choices of $\theta$ have distinct provenance.
\citet[Theorem~7.33, p.~66]{liu2026} states
\[
 .8733326374459049352<\theta_G<.8733326374459051924
\]
for every continuous unitary Hecke character; \citet[Theorems~1.1--1.2,
pp.~1--2]{hu2026} gives $\theta=7/8$. Formula \eqref{eq:hecke-band}
is a deduction from whichever half-plane is assumed. It involves
$\delta\approx.373332637445905$ in the former case and $3/8$ in
the latter. Both the explicit norm $\mathcal N_\delta$ and the factor
$\delta$ decrease when the band narrows. A conductor-free bound
cannot be inferred from band confinement alone: repeated copies of
an off-line reflected pair scale its contribution arbitrarily.
This observation concerns the logical strength of the hypothesis,
not the existence of arithmetic off-line zeros.

For the cubic character defining
$K(\sqrt[3]{269})/K$, the conductor is $(269)$ and
$Q_\chi=3\cdot269^2=217083$. Its two conjugate characters give the
same $L$-function, namely
$\zeta_{\Q(\sqrt[3]{269})}(s)/\zeta(s)$, by induction and
conjugation of ideals. Thus \eqref{eq:hecke-band} applies to this
particular degree-two function. In an arithmetic reduction whose
content exponent is
\[
 \gamma(\beta,\rho)
       =\frac{\beta-1/2}{2\beta-\rho/2},
\]
the parameters mean that the incomplete cubic Hecke function is
zero-free in $\Re s>\beta$ and zeta is zero-free in $\Re s>\rho$.
The reduction is the ``Joint-content tail'' theorem, with its
``Exact remaining square-root criterion'', in \citet{cubiccontentnotes}.
A Hecke boundary $\beta$ and rational zeta RH give
$\gamma(\beta,1/2)=(\beta-1/2)/(2\beta-1/4)$.
The choices $\beta=7/8$ and $\beta=\theta_G$ yield, respectively,
$1/4$ and $0.249442974129865\ldots$. The derivative with respect
to $\beta$ is $\tfrac34(2\beta-1/4)^{-2}>0$.
These substitutions use the parameterized reduction as an explicit
input; they do not re-prove its arithmetic cancellation assertion.
A balanced ideal convolution and the harmonic trace deviation are
different quantities. Equivalence of their vanishing criteria, when
all comparison theorems are available, supplies no identity between
their numerical values.
For this fixed cubic character, equality of the Hankel cutoff limit
with $\mathfrak W_\chi$ on every compact smooth test is equivalent to
RH by the positivity criterion. The half-plane bound controls its
possible deviation but does not force that deviation to vanish.

```


## Arithmetic graph estimates and the deep selection

Source: `pro_original/hecke_arithmetic_main.tex`, lines 1–464; check events are recorded by original theorem labels. All displayed proof steps below were read in this run.

```latex
\section{Arithmetic estimates for a finite-order Eisenstein-field cutoff}
\label{sec:hecke-arithmetic-attempt}

This section treats the arithmetic part of a radial Hankel cutoff for
$K=\mathbb Q(\sqrt{-3})$.  It distinguishes the selection at concentration
level $1/2$ from the explicitly different selection at level
$1-\Lambda^{-M}$.  The latter admits a crude arithmetic Gram estimate
and a rapidly vanishing normalized theta tail.  These statements do not
by themselves identify the matching local upper limit.
Section~\ref{sec:hecke-original-upper} proves that remaining
local comparison.

Write $\mathcal O=\mathbb Z[\omega]$, with $\omega=e^{2\pi i/3}$,
and let $v=\sqrt3/2$ be its Euclidean covolume.  Fix a primitive
finite-order Hecke character $\chi$ of conductor $\mathfrak f$.  Put
\[
 Q_\chi=3N\mathfrak f,\qquad
 c=\frac{2\pi}{\sqrt{Q_\chi}},\qquad
 r_K=\frac{\pi}{3\sqrt3},\qquad
 \delta_\chi=\mathbf1_{\chi=1}.
\]
All constants may depend on this fixed character.  The raw Hilbert
space is $L^2((0,\infty),du)$, and
\[
 (H_c\phi)(y)=c\int_0^\infty J_0(2c\sqrt{uy})\phi(u)\,du,
 \qquad I\phi=\int_0^\infty\phi(u)\,du,
\]
\[
 E_\chi\phi(x)=\sqrt x\sum_{\mathfrak a}
       \chi(\mathfrak a)\phi(N\mathfrak a\,x)
       -\delta_\chi r_K x^{-1/2}I\phi.
\]
The multiplicative variable $x$ becomes logarithmic time $t=\log x$.
The raw dilation Sobolev space $H_D^s$ is ordinary $H^s(\mathbb R)$
under $U\phi(t)=e^{t/2}\phi(e^t)$.

\subsection{The lattice theta identity and a Riesz estimate}

\begin{proposition}[Finite-order lattice normalization]
\label{prop:hecke-lattice-poisson}
There is a constant $\varepsilon_\chi$ of modulus one such that
\[
 E_\chi\phi(x)=\varepsilon_\chi
                  E_{\bar\chi}(H_c\phi)(x^{-1}).
\]
For the principal character $\varepsilon_1=1$ and
\[
 H_c\phi(0)=cI\phi,\qquad I(H_c\phi)=\phi(0)/c.
\]
Define the norm-counting discrepancy
\[
 A_\chi(X)=\sum_{N\mathfrak a\leq X}\chi(\mathfrak a)
                          -\delta_\chi r_KX.
\]
Its first integral has the absolutely convergent expansion
\begin{equation}\label{eq:hecke-riesz}
 R_\chi(X):=\int_0^X A_\chi(y)\,dy
 =-\frac{\delta_\chi X}{6}
 +\frac{\varepsilon_\chi X}{c}
   \sum_{\mathfrak a}\frac{\bar\chi(\mathfrak a)}{N\mathfrak a}
                  J_2(2c\sqrt{XN\mathfrak a}).
\end{equation}
Consequently
\[
 R_\chi(X)=-\delta_\chi X/6+O_\chi(X^{3/4})\quad(X\geq1).
\]
Also $A_\chi(X)=O_\chi(X^{1/3})$ for $X\geq1$.
\end{proposition}

\begin{proof}
The class number is one, and each nonzero principal ideal has six
generators.  Write $\mathfrak f=(F)$.  The ideal character is represented
by a multiplicative residue character on $\mathcal O/(F)$ which is
trivial on the six units and zero on nonunits.  Hence the ideal theta
sum is one sixth of the corresponding weighted lattice sum.  The dual
lattice of $\mathcal O$ is $(i/v)\mathcal O$; the dual of
$F\mathcal O$ is $(i/(v\bar F))\mathcal O$.
Finite Fourier transformation of a primitive residue character gives
its conjugate times a Gauss sum of modulus $\sqrt{N\mathfrak f}$.
For a radial function $\phi(|z|^2x)$, Euclidean Fourier transformation
gives
\[
 \widehat{\phi(|\cdot|^2x)}(\xi)
   =\frac\pi x\int_0^\infty
             J_0(2\pi|\xi|\sqrt{u/x})\phi(u)\,du.
\]
Since $|\xi|=c\sqrt{N\mathfrak a}/\pi$ on the relevant dual lattice,
the Gauss factor and covolume combine to give
$\varepsilon_\chi x^{-1}H_c\phi(N\mathfrak a/x)$.
This proves the nonprincipal identity.  In the principal case the
two lattice origins give
\[
 6\sum_{\mathfrak a}\phi(N\mathfrak a x)+\phi(0)
 =x^{-1}\left(6\sum_{\mathfrak a}
 H_c\phi(N\mathfrak a/x)+cI\phi\right).
\]
Here $c/6=r_K$.  Subtracting the indicated mean proves the corrected
identity.  The two identities at zero follow from $H_c^2=I$.

Apply the same lattice formula to $(X-|z|^2)_+$.  At a nonzero
frequency $\xi$ its Fourier transform is
\[
 \frac{X}{\pi|\xi|^2}J_2(2\pi\sqrt X|\xi|),
\]
as follows by integrating $2\pi r(X-r^2)J_0(2\pi r|\xi|)$.
At zero the integral is $\pi X^2/2$.  The latter is the main term
$r_KX^2/2$ after division by the six units and the covolume.
Removing the original lattice origin contributes $-X/6$ in the
principal case.  Grouping the remaining dual points into ideals
proves \eqref{eq:hecke-riesz}.  Since
$J_2(z)=O(z^{-1/2})$ for $z\geq1$, each summand is bounded by a
constant times $X^{3/4}(N\mathfrak a)^{-5/4}$.  The latter series
converges, because the number of ideals of norm at most $Y$ is
$O_K(Y)$.

For completeness the weaker pointwise discrepancy estimate follows
from elementary smoothing.  Count points of each of the finitely
many residue-class lattices in a disk of radius $T=\sqrt X$.
Convolve indicators of the disks of radii $T\pm\eta$ with a
nonnegative smooth mollifier supported in a disk of radius $\eta$.
They respectively majorize and minorize the sharp disk indicator.
Their zero Fourier coefficients differ from the disk area by
$O(T\eta+\eta^2)$.  At nonzero dual frequencies the disk transform
is $O(T^{1/2}|\xi|^{-3/2})$.  The mollifier contributes
$O_N((1+\eta|\xi|)^{-N})$, so summation over a two-dimensional
dual lattice gives $O(T^{1/2}\eta^{-1/2})$.
Choose $\eta=T^{-1/3}$.  This proves discrepancy $O(T^{2/3})$
for each translated lattice.  Taking the finite character-weighted
combination proves $A_\chi(X)=O_\chi(X^{1/3})$.
\end{proof}

\begin{proposition}[Improper Mellin integrals at sharp endpoints]
\label{prop:hecke-improper-mellin}
Let $\phi$ be smooth on $[0,A]$ and zero outside that interval; a
jump at $A$ is allowed.  For $0<\Re s<1$,
\begin{equation}\label{eq:hecke-improper-mellin}
 \lim_{\eta\downarrow0}\int_\eta^\infty
 E_\chi\phi(x)x^{s-1/2}\frac{dx}{x}
 =L_K(s,\chi)\int_0^A\phi(u)u^{s-1}\,du.
\end{equation}
The convergence is locally uniform in this strip, and any fixed
number of derivatives in $s$ may be taken.  Absolute convergence at
zero is not asserted.
\end{proposition}

\begin{proof}
First take $\phi=1_{(0,a)}$.  Its corrected theta image is
$\sqrt x A_\chi(a/x)$.  For a nonprincipal character, integration
by parts against $R_\chi$ gives, uniformly on compact subsets of
$\Re s>-1/4$,
\[
 \int_Y^\infty A_\chi(y)y^{-s-1}\,dy
 =-R_\chi(Y)Y^{-s-1}
 +(s+1)\int_Y^\infty R_\chi(y)y^{-s-2}\,dy
 =O(Y^{-\Re s-1/4}).
\]
For the principal character separate the term $-y/6$ in $R_1$;
its contribution to the displayed integral is $O(Y^{-\Re s})$.
Thus the integral converges for every $\Re s>0$.  The same estimates
with fixed powers of $\log y$ prove locally uniform convergence of
its derivatives.  The change of variables $y=a/x$ is legitimate in
each truncated integral.  For a nonprincipal character,
Stieltjes summation first gives
$L_K(s,\chi)/s=\int_1^\infty A_\chi(y)y^{-s-1}\,dy$
when $\Re s>1$.  The preceding locally uniform convergence
continues this identity to $\Re s>0$.  Since $A_\chi(y)=0$
for $0<y<1$, multiplication by $a^s$ proves the disk identity.

For the principal character there is no common region of absolute
convergence for the whole corrected disk integral and the original
Dirichlet series.  Instead, Stieltjes summation for $\Re s>1$ gives
\[
 \frac{L_K(s,1)}s
 =\int_1^\infty A_1(y)y^{-s-1}\,dy+\frac{r_K}{s-1}.
\]
The integral on the right continues holomorphically to $\Re s>0$
by the Riesz estimate already proved.  On $0<\Re s<1$ one has
$A_1(y)=-r_Ky$ for $0<y<1$, and therefore
\[
 \frac{r_K}{s-1}=\int_0^1 A_1(y)y^{-s-1}\,dy.
\]
Combining these identities proves
$L_K(s,1)/s=\int_0^\infty A_1(y)y^{-s-1}\,dy$
in this strip, and hence the principal disk identity after multiplying
by $a^s$.  The restriction $\Re s<1$ is exactly the convergence
condition for the mean-subtraction tail at $x=\infty$.

For a general sharp profile use the exact representation
\[
 \phi(u)=\phi(A)1_{u<A}
                -\int_0^A\phi'(a)1_{u<a}\,da.
\]
The omitted lower Mellin integral for a nonprincipal disk is
$O(\eta^{\Re s+1/4}a^{-1/4})$; the same estimate remains valid
when $a<\eta$ by using the complete disk integral.  The principal
case has in addition $O(\eta^{\Re s})$.  Fixed derivatives only
insert fixed powers of $|\log\eta|$ and $|\log a|$.
Because $a^{-1/4}(1+|\log a|)^j$ is integrable at zero, these bounds
justify integration against $\phi'(a)$, the interchange of the
truncated integrals, and passage to their limits.  They also justify
all fixed Mellin jets.  This proves the proposition.
\end{proof}

The improper Mellin statement must not be replaced by a convergence
claim for the ordinary Dirichlet-series tail.  In fact the exact
analytically regularized tail is
\begin{equation}\label{eq:hecke-tail-endpoint}
 L_K(s,\chi)-\sum_{N\mathfrak a\leq X}
    \frac{\chi(\mathfrak a)}{(N\mathfrak a)^s}
 +\delta_\chi\frac{r_KX^{1-s}}{1-s}
 =-A_\chi(X)X^{-s}
           +s\int_X^\infty A_\chi(y)y^{-s-1}\,dy.
\end{equation}
The endpoint discrepancy survives, even though the integral on the
right has the stronger Riesz bound.

\subsection{A graph domain and the crude Gram estimate}

We use the explicit analytic input
\begin{equation}\label{eq:hecke-subconvex-input}
 |L_K(1/2+i\tau,\chi)|\leq C_\chi(2+|\tau|)^{3/8}.
\end{equation}
For a cuspidal finite-order theta series, including the cubic
character of conductor $(269)$, this follows from the fixed-form
Weyl bound of \citet[Theorem~1.1, p.~2]{booker2019}, which gives
$|\tau|^{1/3}\log|\tau|$ for a primitive holomorphic cusp form of
arbitrary level.  The theorem states no exclusion of weight one.
In a reducible theta sector the $L$-function is a product of two
fixed Dirichlet $L$-functions.  The all-conductor Weyl bound of
\citet[Theorem~1.1, p.~1]{petrowyoung2023} gives exponent
$1/6+\epsilon$ for each factor, hence $1/3+2\epsilon<3/8$
after choosing a fixed sufficiently small $\epsilon$.
Thus it gives the same conclusion.  A proof using this section must retain
this subconvexity input; degree-two convexity alone reaches the
unsuitable endpoint exponent $1/2$.

Plancherel and \eqref{eq:hecke-subconvex-input} give
\begin{equation}\label{eq:hecke-graph}
 \|E_\chi\phi\|_2\leq C_\chi\|\phi\|_{H_D^{3/8}}.
\end{equation}
This defines the closed theta operator on that Sobolev space.
For sharp time-supported smooth profiles it agrees almost
everywhere with the displayed finite theta sum: smooth the endpoint
in $H_D^{3/8}$, use \eqref{eq:hecke-graph} for $L^2$ convergence,
and observe convergence of the finite sum at every $x$ outside the
countable set of endpoint ratios.  The principal means converge by
ordinary $L^2$ approximation on a fixed compact interval.
The preceding improper Mellin proposition gives the full complex
Mellin identity and its jets for these same profiles.

Set
\[
 P_\Lambda=1_{(0,\Lambda)},\qquad
 B_\Lambda=H_cP_\Lambda H_c,\qquad
 A_\Lambda=P_\Lambda B_\Lambda P_\Lambda.
\]
Let $\mathcal R_\Lambda$ be any spectral subspace of $A_\Lambda$
with eigenvalues at least $\nu>0$, with the two constraints
$I\phi=\phi(0)=0$ imposed in the principal sector.  We use the
archimedean mass estimate
\begin{equation}\label{eq:hecke-core-mass}
 \int_{d/(c^2\Lambda)}^\Lambda|\phi(u)|^2du
                         \geq\tfrac12\|\phi\|_2^2
 \qquad(\phi\in\mathcal R_\Lambda).
\end{equation}
It follows directly by extending $\phi$ to a Hankel-band vector
of norm at most $\nu^{-1/2}\|\phi\|$ and using
$|w(u)|^2\leq c^2\Lambda\|w\|^2$ near zero.

\begin{proposition}[Crude Hecke Gram control]
\label{prop:hecke-crude-gram}
For a raw orthonormal basis of $\mathcal R_\Lambda$, let $G_\Lambda$
be the Gram matrix of its theta images.  Then
\[
 \|G_\Lambda^{-1}\|\leq C_{\chi,\nu}\Lambda^2.
\]
No cancellation estimate for the ideal M\"obius function is required.
\end{proposition}

\begin{proof}
Put $a=d/(c^2\Lambda)$ and $N=\lceil\Lambda/a\rceil$.
For $f=U\phi$ and $e=E_\chi\phi$, finite ideal M\"obius inversion
gives exactly, for $\log a\leq t\leq\log\Lambda$,
\[
 f(t)=\sum_{N\mathfrak a\leq N}
  \frac{\mu_K(\mathfrak a)\chi(\mathfrak a)}{\sqrt{N\mathfrak a}}
                         e(t+\log N\mathfrak a).
\]
Expansion groups terms by the product ideal $\mathfrak b$ and uses
$\sum_{\mathfrak a\mid\mathfrak b}\mu_K(\mathfrak a)
=\mathbf1_{\mathfrak b=\mathcal O}$.  The support of $\phi$ removes
all products beyond $\Lambda e^{-t}\leq N$.  In the principal sector
$I\phi=0$ removes the correction term, so the same finite identity
holds.  Its translation operator has $L^2$ norm at most
\[
 \sum_{N\mathfrak a\leq N}\frac1{\sqrt{N\mathfrak a}}
                         \leq C_K\sqrt N\leq C_\chi\Lambda,
\]
by the elementary ideal count $O_K(Y)$ and partial summation.
The core mass estimate therefore yields
$\|\phi\|_2\leq C_\chi\Lambda\|E_\chi\phi\|_2$.
Squaring is precisely the asserted Gram inequality.
\end{proof}

\subsection{Deep concentration and unconditional lower estimates}

For a fixed $M>0$ make the explicit choice
\[
 \Pi_{\Lambda,M}
       =\mathbf1_{[1-\Lambda^{-M},1]}(A_\Lambda).
\]
The principal raw column space is its intersection with
$\ker I\cap\ker\operatorname{ev}_0$.  This is a different cutoff
from $\mathbf1_{[1/2,1]}(A_\Lambda)$.  Let $E_\Lambda$ denote the
theta column operator, $Z_\Lambda=E_\Lambda G_\Lambda^{-1/2}$,
$Q_\Lambda=Z_\Lambda Z_\Lambda^*$, and
$S_L=1_{[-L,L]}$, $L=\log\Lambda$.

\begin{theorem}[Deep-cut theta leakage]
\label{thm:hecke-deep-leakage}
Assume the graph bound \eqref{eq:hecke-graph} and the archimedean
bound $\|\psi\|_{H_D^s}\leq C_s\Lambda^s\|\psi\|_2$ on the
selected raw space for $s<1/2$.  More generally let the graph exponent
be $\sigma<s<1/2$.  Then
\begin{equation}\label{eq:hecke-deep-leakage}
 \|(1-S_L)Z_\Lambda\|_2
 \leq C\Lambda^{3/2+\sigma-(M/2)(1-\sigma/s)}.
\end{equation}
In particular, $\sigma=3/8$, $s=7/16$, and $M=56$ give
$O(\Lambda^{-17/8})$.  For this choice,
\[
 \operatorname{Tr}((Q_\Lambda-S_LQ_\Lambda S_L)V(h))\longrightarrow0
 \qquad(h\in C_c^\infty(\mathbb R)).
\]
\end{theorem}

\begin{proof}
Write $F_\Lambda=P_\Lambda H_cP_\Lambda$, so $A_\Lambda=F_\Lambda^2$.
On the unconstrained deep selected span put
$W=B_\Lambda A_\Lambda^{-1}$, so $P_\Lambda W=I$.  Spectral calculus
gives
\[
 \|(1-P_\Lambda)W\psi\|_2^2
 =\langle\psi,(A_\Lambda^{-1}-I)\psi\rangle
 \leq C\Lambda^{-M}\|\psi\|_2^2.
\]
Furthermore $H_cW\psi=F_\Lambda^{-1}\psi$ belongs to the same
selected time-supported span.  Hankel transformation reverses the
dilation generator and preserves its Sobolev norms.  Thus both
$W\psi$ and $\psi$ have $H_D^s$ norm $O(\Lambda^s)\|\psi\|$.
Interpolation gives
\[
 \|(1-P_\Lambda)W\psi\|_{H_D^\sigma}
 \leq C\Lambda^{\sigma-(M/2)(1-\sigma/s)}\|\psi\|_2.
\]
The selected dimension is $O(\Lambda)$, since it is bounded by
twice $\operatorname{Tr}A_\Lambda$ for large $\Lambda$.  Sum the
squared estimate over a raw orthonormal basis and apply the graph
bound.  The identity $E_\chi H_c=\varepsilon_\chi J E_{\bar\chi}$,
where $(Jf)(t)=f(-t)$, extends to $H_D^\sigma$ because $H_c$
preserves that space and both theta maps satisfy the graph bound.
Apply it to $H_cW\psi=F_\Lambda^{-1}\psi$, which is time supported.
In the principal case its mean is
$I(H_cW\psi)=W\psi(0)/c=\psi(0)/c=0$.
It follows directly that the lower theta tail of $W\psi$ is zero.
The upper theta tail of $\psi$ is zero,
using $I\psi=0$ in the principal case.  Consequently
$\|(1-S_L)E_\Lambda\|_2$ is bounded by the theta norm just estimated.
Finally $\|G_\Lambda^{-1/2}\|=O(\Lambda)$ proves
\eqref{eq:hecke-deep-leakage}.

For the trace statement use
$Q-S_LQS_L=(1-S_L)Q+S_LQ(1-S_L)$ and Hilbert--Schmidt
Cauchy--Schwarz.  Since $\|Z_\Lambda\|_2=O(\Lambda^{1/2})$,
the absolute trace difference is
$O(\|V(h)\|\Lambda^{1/2}\|(1-S_L)Z_\Lambda\|_2)=o(1)$.
\end{proof}

\begin{proposition}[All zero jets for the deep cutoff]
\label{prop:hecke-deep-zero-jets}
Let $M>4/3$ and let $\mathcal V_L$ be the span of the truncated
exponential-polynomial jets associated with any fixed finite packet
of nontrivial zeros of $L_K(s,\chi)$, including their multiplicities.
Then, for some fixed exponent $C$ depending on the packet,
\[
 \|Q_\Lambda P_{\mathcal V_L}\|_2^2
                       =O(\Lambda^{4/3-M}(1+L)^C)=o(1).
\]
The resulting finite-packet lower bound is the harmonic-measure
bound: a zero $\rho=\beta+i\gamma$ contributes multiplicity times
the point mass at $\gamma$ when $\beta=1/2$, and otherwise the
Poisson measure of width $|\beta-1/2|$.  No hypothesis about zero location is imposed; the graph and arithmetic
inputs are the ones specified above.
\end{proposition}

\begin{proof}
For a zero $s_0=\beta+i\gamma$ and $j<m_{s_0}$, define the lower
Mellin tail with weight $(\log x+L)^j$.  Proposition
\ref{prop:hecke-improper-mellin} justifies this improper integral.
Its raw kernel is
\[
 H_{s_0,j,\Lambda}(u)=
 \left.(\partial_s+L)^j\left[
 u^{s-1}\left(L_K(s,\chi)
       -\sum_{N\mathfrak a\leq\Lambda u}
            \frac{\chi(\mathfrak a)}{(N\mathfrak a)^s}\right)
 +\delta_\chi\frac{r_K\Lambda^{1-s}}{1-s}
 \right]\right|_{s=s_0}.
\]
The formula follows on a truncated compact raw core by Stieltjes
summation; the Riesz bounds in the preceding proof justify its
limit and all fixed derivatives.  For $u<\Lambda^{-1}$, the zero
and its jets remove the $L$-term.  Thus the kernel is zero there
in a nonprincipal sector, and bounded there in the principal
sector.  For $u\geq\Lambda^{-1}$, apply
\eqref{eq:hecke-tail-endpoint}, using the pointwise bound
$A_\chi(X)=O(X^{1/3})$ for its endpoint term and the Riesz estimate
for its conditionally convergent integral.  The latter use is
necessary when $\beta\leq1/3$.  The derivatives involve scale-free
logarithms, so for every fixed jet
\[
 |H_{s_0,j,\Lambda}(u)|
       \leq C\Lambda^{1/3-\beta}u^{-2/3},
 \qquad
 \|1_{u>\Lambda}H_{s_0,j,\Lambda}\|_2^2
       \leq C\Lambda^{1/3-2\beta}.
\]
The global kernel belongs to raw $L^2$.  First apply its identity
to inverse Hankel transforms of smooth compact band profiles.
These are radial Schwartz functions; the disk-superposition proof
extends to them because their derivatives have rapid decay, so all
the same Riesz majorants remain integrable over $0<a<\infty$.
Poisson makes their lower theta tail zero, with the value constraint
in the principal case.  Such vectors are dense in the fixed band
space, and the principal value constraint can be retained because
evaluation there is continuous.  Continuity of the $L^2$ kernel
therefore proves annihilation on $W\psi$, without an assertion of
absolute Mellin convergence.
Therefore, for a raw orthonormal selected basis,
\[
 \sum_i|\ell_{s_0,j,\Lambda}(\psi_i)|^2
 \leq\|(1-P_\Lambda)W\|^2
         \|1_{u>\Lambda}H_{s_0,j,\Lambda}\|_2^2
 \leq C\Lambda^{-M+1/3-2\beta}.
\]
The inverse Gram bound changes this to
$O(\Lambda^{7/3-M-2\beta})$ for normalized theta columns.
The full Mellin jet vanishes and the upper theta tail is zero.
For $\alpha=\beta-1/2<0$, use endpoint vectors
$1_{[-L,L]}e^{(\alpha-i\gamma)(t+L)}(t+L)^j$; their extra squared
factor $\Lambda^{2\alpha}$ leaves $\Lambda^{4/3-M}$.
For $\alpha>0$, use the right-endpoint normalization and expand
$(t-L)^j$ in powers of $(t+L)$; the power is
$\Lambda^{10/3-M-4\beta}\leq\Lambda^{4/3-M}$, with fixed
logarithmic factors.  Central-line polynomial jets have their
usual polynomial $L$ normalization and satisfy the same bound.
The finite endpoint Gram matrices have nondegenerate limits, so
the estimate passes to the orthogonal projection onto their span.
The finite exponential-packet trace calculation then gives the
stated harmonic measures.  Increasing finite packets gives the
corresponding all-zero lower bound whenever the ordinary zero-count
bound is used to sum the resulting positive measures.
\end{proof}
```


## Complete local and moving-window argument

Source: `pro_original/hecke_local_upper.tex`, lines 1–855; check events are recorded by original theorem labels. All displayed proof steps below were read in this run.

```latex
\section{Local equality and uniform frequency bounds over the complex field}
\label{sec:hecke-original-upper}

Let $K=\mathbb Q(\sqrt{-3})$, let $\chi$ be a fixed primitive finite
Hecke character of conductor $\mathfrak f$, and put
\[
 c=\frac{2\pi}{\sqrt{3N\mathfrak f}},\qquad
 (\mathcal H_cf)(u)=c\int_0^\infty
                   J_0(2c\sqrt{uv})f(v)\,dv.
\]
The raw Hilbert space is $L^2((0,\infty),du)$.
The transform $\mathcal H_c$ is a unitary involution. Write
\[
 (Uf)(t)=e^{t/2}f(e^t),\qquad H_D^s=U^{-1}H^s(\mathbb R),
 \qquad (D_rf)(u)=r^{-1/2}f(u/r).
\]
Our Fourier convention on logarithmic space is
$\widehat g(\tau)=\int g(t)e^{i\tau t}dt$, with Plancherel measure
$d\tau/(2\pi)$. Let $C_a$ be the multiplier with symbol $a$.
The theta map has the closed multiplier realization
\[
 \widehat{E_\chi f}(\tau)
       =L_K(1/2+i\tau,\chi)\widehat{Uf}(\tau),
 \qquad
 E_\chi\mathcal H_c=\varepsilon_\chi J E_{\bar\chi},
 \quad (Jg)(t)=g(-t),\quad |\varepsilon_\chi|=1.
\]

Put $L=\log\Lambda$, $P_\Lambda=1_{[0,\Lambda]}$,
$B_\Lambda=\mathcal H_cP_\Lambda\mathcal H_c$, and
\[
 \Pi_\Lambda=
 1_{[1-\Lambda^{-56},1]}
       (P_\Lambda\mathcal H_cP_\Lambda\mathcal H_cP_\Lambda).
\]
For the principal character use
$\operatorname{Ran}\Pi_\Lambda\cap\ker I\cap\ker\operatorname{ev}_0$,
where $If=\int_0^\infty f(u)du$. Let $Q_\Lambda$ be the orthogonal
projection onto the corresponding theta image, with its full Gram
normalization, and set
\[
 S_L=1_{[-L,L]},\qquad D_L=S_L-S_LQ_\Lambda S_L.
\]
If $z_i$ is any orthonormal basis of that image, define
\[
 d\mu_\Lambda(\tau)=
 \left(2L-\sum_i|\widehat{S_Lz_i}(\tau)|^2\right)
                                      \frac{d\tau}{2\pi}.
\]

\paragraph{The estimates already established.}
The preceding sections give the following fixed-character estimates.
\begin{enumerate}
\item Proposition~\ref{prop:hankel-high-cutoff} gives selected rank
$O(\Lambda)$, and Proposition~\ref{prop:hecke-crude-gram} gives
arithmetic image Gram inverse $O(\Lambda^2)$.
\item Theorem~\ref{thm:hecke-deep-leakage} bounds the normalized theta
column outside $[-L,L]$ in Hilbert--Schmidt norm by $O(\Lambda^{-17/8})$.
\item Every fixed finite packet of nontrivial zero jets is asymptotically
annihilated by $Q_\Lambda$. More precisely, the consequence used here is
$\|Q_\Lambda P_{F,L}\|=O_{F,N}(L^{-N})$ for every fixed packet $F$
and every $N$, where $P_{F,L}$ projects onto its window jets. At a zero
$\rho=1/2+\alpha+i\gamma$, the jet generators are
\[
 \begin{cases}
 1_{[-L,L]}e^{(\alpha-i\gamma)(t-L)}(t-L)^j,&\alpha>0,\\
 1_{[-L,L]}e^{(\alpha-i\gamma)(t+L)}(t+L)^j,&\alpha<0,\\
 (2L)^{-1/2}1_{[-L,L]}e^{-i\gamma t}
                  ((t+L)/(2L))^j,&\alpha=0,
 \end{cases}
 \qquad 0\le j<m_\rho.
\]
Proposition~\ref{prop:hecke-deep-zero-jets} gives the squared
Hilbert--Schmidt bound $O(\Lambda^{4/3-56}(1+L)^C)$. Taking its
square root gives the assertion above, since every fixed negative
power of $\Lambda$ dominates every negative power of $L$.
\item For every fixed smooth strict-margin cutoff $p$, equal to one near
zero and supported in $[0,b]$ for some $b<1$, put
\[
 M_\Lambda=p(u/\Lambda),\qquad
 B_\Lambda^p=\mathcal H_cM_\Lambda\mathcal H_c,
 \qquad K_\Lambda^p=M_\Lambda B_\Lambda^pM_\Lambda.
\]
Proposition~\ref{prop:hankel-high-interior} gives, for every fixed
$N$, uniformly as an operator on the raw Hilbert space,
\begin{equation}\label{eq:hi-strict-margin-input}
 \|(1-\Pi_\Lambda)K_\Lambda^p\|_{L^2\to H_D^{3/8}}
                                      \le C_{p,N}\Lambda^{-N}.
\end{equation}
The two principal constraints can be restored exactly with the same
arbitrary-power graph accuracy. A concrete normalization of the correction
profiles and the elementary coordinate estimates are given below.
\item The Hankel transform preserves every $H_D^s$. On the critical line,
$|L_K(1/2+i\tau,\chi)|\ll(2+|\tau|)^{3/8}$, so
\begin{equation}\label{eq:hi-theta-graph}
       \|E_\chi f\|_2\le C_\chi\|f\|_{H_D^{3/8}}.
\end{equation}
The fixed-strip polynomial growth estimate, the Euler-product lower bound
at a fixed point to the right of one, and the zero count
$O_\chi(\log(2+|T|))$ per unit height are available.
\end{enumerate}
Only the strict-margin estimate, the fixed-packet annihilation, and the
analytic inputs are needed for the upper bounds. The rank, Gram, and
outside-window bounds explain their relation to the complete cutoff
construction and provide a trace-transfer corollary at the end.

\subsection{Support, scaling, and the principal constants}

For a nonprincipal character the raw time support gives
$E_\chi f(t)=0$ for $t>\log\Lambda$. The Poisson identity gives the
opposite support gap for a Hankel-band vector:
\[
 f\in\operatorname{Ran}B_\Lambda
       \quad\Longrightarrow\quad E_\chi f(t)=0\quad(t<-L).
\]
Indeed $\mathcal H_cf$ is time supported in $[0,\Lambda]$ and
$E_\chi f=\varepsilon_\chi J E_{\bar\chi}\mathcal H_cf$.
There is no conductor translation: the factor $c$ has already been
incorporated into the self-dual Hankel transform.

In the principal case let $r_K=\operatorname{Res}_{s=1}\zeta_K(s)$.
The theta multiplier normalization fixes the subtraction as
\[
 E_1f(t)=e^{t/2}\sum_{\mathfrak a\ne0}
                  f(N\mathfrak a\,e^t)-r_KIf\,e^{-t/2}.
\]
Here the ideal sum includes the unit ideal. The Euler factors give
$\zeta_K(s)=\zeta(s)L(s,\chi_{-3})$, and
\[
 L(1,\chi_{-3})
 =\int_0^1\frac{1-x}{1-x^3}\,dx
 =\int_0^1\frac{dx}{1+x+x^2}
 =\frac{\pi}{3\sqrt3}.
\]
Thus, for the primitive principal character, $c=2\pi/\sqrt3$ and
\begin{equation}\label{eq:hi-principal-residue}
                         r_K=\frac c6.
\end{equation}
The kernel at zero and involutivity give, on the smooth cores in use,
\begin{equation}\label{eq:hi-hankel-coordinates}
        (\mathcal H_cf)(0)=cIf,
        \qquad I(\mathcal H_cf)=\frac{f(0)}c.
\end{equation}
The principal root number is one. Consequently the two exact polar tails
are
\begin{align}
 E_1f(t)&=-r_KIf\,e^{-t/2} &&(t>L, P_\Lambda f=f),
 \label{eq:hi-upper-polar}\\
 E_1f(t)&=-\frac{r_K}{c}f(0)e^{t/2}
          =-\frac{f(0)}6e^{t/2}
                         &&(t<-L, B_\Lambda f=f).
 \label{eq:hi-lower-polar}
\end{align}
These support and polar identities extend to the graph domains by smooth
approximation preserving the indicated support and continuous coordinate.

The transform reverses raw scaling:
\[
 \mathcal H_cD_r=D_{1/r}\mathcal H_c,
 \qquad E_\chi D_r=\tau_{\log r}E_\chi,
 \quad (\tau_xg)(t)=g(t-x).
\]
Choose a fixed $\beta\in C_c^\infty((1/4,1/2))$ with $I\beta=1$,
and define the principal correction profiles
\begin{equation}\label{eq:hi-principal-profiles}
 b_{\Lambda,+}=D_\Lambda\beta,
 \qquad b_{\Lambda,-}=c^{-1}\mathcal H_cD_\Lambda\beta.
\end{equation}
For the normalized coordinates $I/\sqrt\Lambda$ and
$\operatorname{ev}_0/\sqrt\Lambda$, their coordinate matrix is exactly
the identity. Their theta images are fixed profiles after the appropriate
endpoint translation:
\[
 E_1b_{\Lambda,+}=\tau_LE_1\beta,
 \qquad E_1b_{\Lambda,-}=c^{-1}\tau_{-L}J E_1\beta.
\]
The factor $c^{-1}$ replaces the factor $1/2$ of the one-dimensional
even Fourier normalization.

\subsection{The Hankel cross-boundary estimate}

The only new localization calculation needed for the upper argument is
the replacement of ordinary Fourier tail estimates by Hankel tail
estimates. Set
\[
                  \mathcal D=-\partial_u(u\partial_u).
\]
The Bessel equation and integration by parts give
\begin{equation}\label{eq:hi-radial-diagonalization}
 \mathcal H_c\mathcal D f(v)=c^2v\mathcal H_cf(v),
 \qquad
 U\mathcal DU^{-1}=-e^{-t}(\partial_t-1/2)^2.
\end{equation}
Initially one may take $f\in C_c^\infty((0,\infty))$. The identity
extends whenever its displayed graph norms are finite, by truncation.
For the cutoff profiles flat near raw zero the boundary terms there also
vanish, so the same identity applies to them.

\begin{lemma}\label{lem:hi-hankel-cross}
Suppose a raw column operator $V$ has logarithmic output supported in
$t\ge-A$, and all fixed logarithmic output derivatives have finite
Hilbert--Schmidt norm. For every fixed $j,N$, its Hankel tail beyond a
spectral radius $Y$ satisfies
\[
 \|(1-p(v/Y))\mathcal H_cV\|_{2,H_D^j}
 \le C_{j,N,A}Y^{-N}
       \sum_{r\le j+2N}\|\partial_t^rUV\|_2.
\]
An enlargement of the finite derivative budget is harmless if $j$ is
not an integer. After translating a raw upper endpoint of radius
$\Lambda$ to radius one, the opposite cutoff has $Y=\Lambda^2$.
In particular, for the endpoint columns constructed below,
\begin{equation}\label{eq:hi-cross-errors}
 \|(1-B_\Lambda^p)(1-M_\Lambda)T\|_{2,H_D^{3/8}}
 +\|(1-M_\Lambda)(1-B_\Lambda^p)T\|_{2,H_D^{3/8}}
                         \le C_N\Lambda^{-N}.
\end{equation}
At height $H$, the right side becomes $H^{C_N}\Lambda^{-N}$ when
the endpoint derivative budgets are bounded by fixed powers of $H$.
\end{lemma}
\begin{proof}
For integer output derivative order, commute logarithmic differentiation
through the smooth spectral cutoff and use the reversal of the dilation
generator by $\mathcal H_c$. On the support of the spectral tail,
$v\gg Y$. Insert $v^{-N}$ and use
\eqref{eq:hi-radial-diagonalization} to transfer $v^N$ to
$c^{-2N}\mathcal D^N$ on the raw side. In logarithmic coordinates
$\mathcal D^N$ is $e^{-Nt}$ times a fixed differential polynomial of
order $2N$. The factors $e^{-Nt}$ are bounded on $t\ge-A$.
This proves the asserted estimate, column by column and then in
Hilbert--Schmidt norm. An integer derivative bound controls the required
fractional one.

By $\mathcal H_cD_\Lambda=D_{1/\Lambda}\mathcal H_c$, a cutoff at
the physical dual radius $\Lambda$ becomes a cutoff at
$Y=\Lambda^2$ after raw upper-endpoint scaling. This proves the first
term of \eqref{eq:hi-cross-errors}. Apply $\mathcal H_c$ to the second
term and use
\[
 \mathcal H_c(1-M_\Lambda)(1-B_\Lambda^p)
       =(1-B_\Lambda^p)(1-M_\Lambda)\mathcal H_c
\]
to reduce it to the same estimate for the Fourier-dual endpoint column.
\end{proof}

For later use, every fixed smooth raw profile supported strictly inside
$(0,1)$, dilated by $D_\Lambda$, is approximated in theta graph norm
by the selected image with arbitrary powers of $\Lambda^{-1}$.
Choose $p$ equal to one on its support. The preceding tail estimate
shows that $K_\Lambda^pD_\Lambda\phi-D_\Lambda\phi$ is arbitrarily
small in $H_D^{3/8}$; now use \eqref{eq:hi-strict-margin-input} and
\eqref{eq:hi-theta-graph}. The dual assertion follows by
$\mathcal H_c$ and the Poisson identity. It is enough to approximate
$\Pi_\Lambda K_\Lambda^pD_\Lambda\phi$; no estimate for
$\Pi_\Lambda$ on arbitrary fractional Sobolev vectors is required.

\paragraph{Restoring the principal coordinates.}
The profiles in \eqref{eq:hi-principal-profiles} admit the same graph
approximations. Their normalized coordinate matrix after selection tends
to the identity with arbitrary-power accuracy. Here point evaluation is
not inferred from $H_D^{3/8}$. For a selected vector $\psi$, its band
extension $w=B_\Lambda(P_\Lambda B_\Lambda P_\Lambda)^{-1}\psi$
satisfies $P_\Lambda w=\psi$ and $\|w\|\ll\|\psi\|$.
From the Bessel kernel and $|J_1(x)|\le x/2$,
\[
 |w(0)|\ll\Lambda^{1/2}\|\psi\|,
 \qquad \|w'\|_{L^2(0,1)}\ll\Lambda^{3/2}\|\psi\|.
\]
The smooth-cutoff columns have the same coarse derivative bound.
For their raw projection error $F$, use
\[
 |F(0)|^2\le C\|F\|_{L^2(0,1)}
                (\|F'\|_{L^2(0,1)}+\|F\|_{L^2(0,1)}).
\]
Cauchy--Schwarz over columns gives arbitrary-power smallness of the
normalized evaluation row. The mean row follows by Cauchy--Schwarz on
$[0,\Lambda]$; the exterior tail of the fixed dual profile is arbitrarily
small by \eqref{eq:hi-radial-diagonalization}. Subtracting the selected
profiles times the inverse of their two-by-two coordinate matrix restores
both constraints exactly. All constants depend on fixed derivative
budgets, not on the number of columns. This also records the uniformity
needed when the column norm grows with frequency height.

\subsection{Local equality}

For a nontrivial zero $\rho=\beta+i\gamma$ put
$\alpha=\beta-1/2$ and let $m_\rho$ be its multiplicity. Define
\begin{equation}\label{eq:hi-zero-measure}
 d\mathfrak b_\chi(\tau)=
 \sum_{\alpha=0}m_\rho\delta_\gamma(d\tau)
 +\sum_{\alpha\ne0}m_\rho
       \frac{|\alpha|\,d\tau}{\pi((\tau-\gamma)^2+\alpha^2)}.
\end{equation}
The unit-height zero count and $|\alpha|<1/2$ show that this is a
positive locally finite measure, with mass $O_\chi(\log(3+|T|))$ on
each unit interval. For distant ordinates, sum the inverse-square Cauchy
tails against the zero count. In particular it is integrable against
every Schwartz function.

\begin{lemma}[The one-sided Hecke closure]
\label{lem:hecke-halfline-closure}
The closure of the theta images of smooth raw profiles compactly
supported in $(0,1)$ is the inner multiple of the negative-half-line
Hardy space whose inner factor is the Blaschke product of the zeros
of $L_K(s,\chi)$ in $\Re s>1/2$, with their multiplicities.
For the principal character impose $I\psi=\psi(0)=0$.
The reflected Hankel-dual closure at the other endpoint has model
space given by the zeros in $\Re s<1/2$.
\end{lemma}
\begin{proof}
The theta--Poisson identity makes every smooth core image square
integrable, and raw support makes its logarithmic support nonpositive.
Raw contractions preserve the core and become left translations.
The closed image is therefore a nonzero translation-invariant subspace
of the half-line Hardy space. The invariant-subspace theorem writes it
as an inner multiple of that space, as in
Lemma~\ref{lem:local-halfline-closure}.

For a nonprincipal character the Mellin transforms of the generators
are $L_K(s,\chi)\mathcal M\phi(s)$. For the principal character take
$\psi=(u\partial_u+1)\phi$ with $\phi\in C_c^\infty((0,1))$.
Then $I\psi=\psi(0)=0$, and the transform is
$(1-s)\zeta_K(s)\mathcal M\phi(s)$. The factor at $s=1$ is regular
and has nonzero value $-r_K$. At any other prescribed point, a
sufficiently narrow bump has nonzero Mellin transform. Thus the common
zeros in the Hardy half-plane are exactly the nontrivial zeros, with
their orders.

Every generator continues analytically across each finite boundary
point. A common singular inner measure on that boundary is consequently
excluded: on a small interval where one generator is nonzero its inner
factor has no singular measure, while at its isolated boundary zeros
analytic finite-order vanishing also excludes a singular atom.
A remaining exponential inner factor would make every image vanish on
a fixed interval immediately below logarithmic zero. This is impossible.
Choose a bump supported arbitrarily close to raw $u=1$; for $e^t>1/2$
the theta sum has only the unit-ideal term. The same holds for the
principal differentiated bump, whose subtracted mean is zero.
There is no common delay, and the inner factor is precisely the stated
Blaschke product. Finally the functional equation and
$E_\chi\mathcal H_c=\varepsilon_\chi J E_{\bar\chi}$ identify the
dual right-half-plane divisor with the original left-half-plane divisor.
\end{proof}

\begin{theorem}\label{thm:hi-local-limit}
For the Hankel cutoff with the fixed exponent $M=56$, for every
$a\in C_c^\infty(\mathbb R)$,
\[
 \lim_{\Lambda\to\infty}\operatorname{Tr}(D_LC_aC_a^*)
                   =\int |a(\tau)|^2d\mathfrak b_\chi(\tau).
\]
The conclusion holds in the constrained principal sector, with the
constants in \eqref{eq:hi-principal-residue}--\eqref{eq:hi-lower-polar}.
No hypothesis on zero location, simplicity, or separation is imposed.
\end{theorem}
\begin{proof}
Write $F_\chi(\tau)=L_K(1/2+i\tau,\chi)$. Choose a fixed compact
interval containing $\operatorname{supp}a$ in its interior, with endpoints
away from critical zero ordinates. Let $P_{0,L}$ project onto the span of
the window jets of all critical-line zeros in that interval, and put
$W_L=S_L-P_{0,L}$.

Give every real pole of $b=a/F_\chi$ the negative-time prescription
$(\tau-\gamma-i0)^{-j}$. Its inverse transform $\kappa$ is smooth;
at positive infinity it and its derivatives are Schwartz, and at negative
infinity it is a finite exponential polynomial plus a Schwartz remainder.
This follows by subtracting the finitely many compactly cut off principal
parts: the inverse transform of a prescribed pole is a constant times
$1_{t<0}t^{j-1}e^{-i\gamma t}$.

Set $T_L=U^{-1}C_bW_L$. The input jet conditions annihilate every whole
exponential polynomial in its far negative output tail. The remaining
two exterior quadrant kernels are Hilbert--Schmidt, while the middle
kernel has polynomial growth in $L$. Thus for every fixed $j$,
\begin{equation}\label{eq:hi-fixed-bulk}
 \|UT_L\|_{\mathcal S_2(L^2,H^j)}\le C_j(1+L)^{d_j},
 \qquad E_\chi T_L=C_aW_L.
\end{equation}
The latter identity is exact in the closed multiplier realization.

The Mellin action of the Hankel transform is
\[
 \mathcal M(\mathcal H_cf)(s)
 =g_c(s)\mathcal Mf(1-s),
 \qquad g_c(s)=c^{1-2s}\frac{\Gamma(s)}{\Gamma(1-s)}.
\]
On the critical line the multiplier is smooth and unimodular.
Reflection changes the real-pole prescriptions; changing them back adds
only delta derivatives, which vanish on the reflected jet constraints.
Hence the dual column has the same kernel descriptions and polynomial
bounds. Equivalently one may use the exact Poisson identity and the dual
reciprocal multiplier.

After translating the upper endpoint to zero, the raw upper error has,
before its finite input-jet correction, kernel
\[
                 (1-p(e^t))\kappa(t-s)1_{[-2L,0]}(s).
\]
The output is bounded below by a fixed number and the input is
nonpositive. The positive Schwartz tail of $\kappa$ therefore gives a
fixed Hilbert--Schmidt limit, including every fixed logarithmic derivative
and output polynomial weight. The translated jet projections tend strongly
to zero. To check this directly, scale their normalized polynomial
amplitudes by $L^{-1/2}$; their fixed Gram matrices converge to nonsingular
Hilbert matrices, while distinct ordinates decouple by integration by
parts. Composition with the fixed Hilbert--Schmidt quadrant kernel then
removes their correction in Hilbert--Schmidt norm. The dual endpoint has
the identical property.

Lemma~\ref{lem:hi-hankel-cross} supplies the two cross errors with
arbitrary powers of $\Lambda^{-1}$. In a nonprincipal sector set
$A=M_\Lambda$, $B=B_\Lambda^p$, and $P_+=1_{t\le L}$. The exact
identity is
\begin{align*}
 S_LE_\chi T_L-E_\chi ABA T_L
   ={}&S_LE_\chi(1-A)T_L
      +S_LE_\chi(1-B)AT_L\\
     &+P_+E_\chi(1-A)BAT_L.
\end{align*}
Indeed expansion gives an extra $(P_+-S_L)E_\chi BAT_L$, which vanishes
by the band support gap, and the final time-supported image has no
component above $L$. The cross estimates replace $AT_L$ by $T_L$ in
the second term and $BAT_L$ by $AT_L$ in the last, with vanishing
Hilbert--Schmidt error after applying \eqref{eq:hi-theta-graph}.
The residual therefore has two fixed translated Hilbert--Schmidt limits.
Include also $S_LC_a(1-S_L)$, whose two outside-input quadrants have
fixed Hilbert--Schmidt limits because $\check a$ is Schwartz.

For the principal sector put $g=ABA T_L$,
$r_+=Ig/\sqrt\Lambda$, $r_-=g(0)/\sqrt\Lambda$, and
\[
 g^0=g-b_{\Lambda,+}r_+-b_{\Lambda,-}r_-.
\]
Its two coordinates vanish. Expansion of the preceding identity now has
the following exact form. If $R_0$ denotes its three-term right side,
\[
 R_0=S_LE_1T_L+(P_+-S_L)E_1BAT_L-P_+E_1g,
\]
so that
\[
 S_LE_1T_L-E_1g
 =R_0+r_KIg\,e^{-t/2}1_{t>L}
       +(r_K/c)g(0)e^{t/2}1_{t<-L}.
\]
The value of $BAT_L$ at zero equals that of $g$ because $A$ is
one there; the band-side polar tail is consequently expressed by
the same $g(0)$ as the constraint row.
Adding back the two correction profiles cancels these tails exactly,
leaving only
\begin{equation}\label{eq:hi-principal-boundaries}
 1_{t\le L}E_1b_{\Lambda,+}r_+
       +1_{t\ge-L}E_1b_{\Lambda,-}r_-.
\end{equation}

The two rows have fixed translated $L^2$ limits. For the mean row, move
$B-1$ to the normalized smooth integration test; its Hankel tail is
arbitrarily small. The main row is
$\Lambda^{-1/2}I(A^2T_L)$, whose translated kernel is the integral of
$\kappa(t-s)$ against $e^{t/2}p(e^t)^2$. For the value row use
$(\mathcal H_cf)(0)=cIf$ and move the first time cutoff to the smooth
Hankel integration test. The main dual row has weight
$c e^{t/2}p(e^t)$. These weights have exponential negative tails and
bounded upper support, so their row kernels have all fixed integrable
moments on $s\le0$. Their finite jet corrections vanish as above.
The output profiles in \eqref{eq:hi-principal-boundaries} are fixed after
translation and belong to $L^2$. Thus they are legitimate fixed
Hilbert--Schmidt boundary terms.

In both sectors we have constructed
\begin{equation}\label{eq:hi-endpoint-decomposition}
 S_LC_a(1-P_{0,L})
   =F_L+\tau_LB_+\tau_{-L}
          +\tau_{-L}B_-\tau_L+o_{\mathcal S_2}(1),
\end{equation}
where $B_+$ has range in $L^2(( -\infty,0])$, $B_-$ has range in
$L^2([0,\infty))$, and $\|F_L\|_2\le C(1+L)^d$.
The bulk is $E_\chi ABA T_L$ or $E_1g^0$, respectively.
The strict-margin input and exact constraint restoration give
\begin{equation}\label{eq:hi-bulk-distance}
                         \|(1-Q_\Lambda)F_L\|_2\longrightarrow0.
\end{equation}
This is a direct graph approximation by columns in the theta image;
it does not infer image-projection closeness from raw-projection closeness.

Let $M_+\subset L^2(( -\infty,0])$ be the one-sided theta closure and
$M_-\subset L^2([0,\infty))$ its dual reflected version.
Lemma~\ref{lem:hecke-halfline-closure} identifies their complements
$K_\pm$ as the pure Blaschke model spaces for the right and left
half-strip zeros of the original character.

The fixed-profile graph approximation proves
$\|(1-Q_\Lambda)\tau_{\pm L}v\|\to0$ for each $v\in M_\pm$.
Finite exponential-jet packets are dense in $K_\pm$. Their annihilation rate, and the exponentially small truncation of a fixed
off-line packet beyond the opposite endpoint, give for every fixed
packet projection $P_{K_{\pm,n}}$ and every $N$,
\[
 \|Q_\Lambda\tau_{\pm L}P_{K_{\pm,n}}\|
                                      =O_{n,N}(L^{-N}).
\]
Here $4/3-56=-164/3<0$ is more than sufficient; no height-uniform
packet Gram estimate is required.

For clarity, the endpoint Hilbert-space conclusion can be verified
directly from \eqref{eq:hi-endpoint-decomposition}. Strong convergence
on $M_\pm\oplus K_\pm$, followed by composition with the fixed
Hilbert--Schmidt boundaries, gives
\[
 (1-Q_\Lambda)S_LC_a(1-P_{0,L})
 =\tau_LP_{K_+}B_+\tau_{-L}
  +\tau_{-L}P_{K_-}B_-\tau_L+o_{\mathcal S_2}(1).
\]
Project the original decomposition onto a fixed endpoint packet.
Its bulk tends to zero since
\[
 \|P_{K_{+,n}}\tau_{-L}F_L\tau_L\|_2
 \le \|Q_\Lambda\tau_LP_{K_{+,n}}\|\,\|F_L\|_2
           +\|(1-Q_\Lambda)F_L\|_2\longrightarrow0.
\]
The opposite boundary tends to zero by compactness and weak convergence
of translations. The translated input projection tends strongly to zero.
Thus $P_{K_{+,n}}B_+=P_{K_{+,n}}C_a$, and exhaustion gives
$P_{K_+}B_+=P_{K_+}C_a$; the lower endpoint is identical.
The two translated boundaries are asymptotically Hilbert--Schmidt
orthogonal, by truncating their output ranges to fixed bounded intervals.

Lemma~\ref{lem:critical-window-packet} gives the critical contribution
$\sum_{\Re\rho=1/2}m_\rho|a(\Im\rho)|^2$ from the fixed-packet
annihilation. Its inverse-Gram calculation also accounts for repeated
critical zeros without commuting the multiplier and packet projection.
The critical input and its orthogonal complement add exactly in squared
Hilbert--Schmidt norm. Finally a Malmquist basis of each finite Blaschke
packet has squared Fourier diagonal equal to the sum
$2|\alpha|/((\tau-\gamma)^2+\alpha^2)$, including repeated zeros.
Increasing packets and the zero count give
\[
 \|P_{K_+}C_a\|_2^2+\|P_{K_-}C_a\|_2^2
 =\sum_{\alpha\ne0}m_\rho
       \int |a(\tau)|^2
             \frac{|\alpha|d\tau}{\pi((\tau-\gamma)^2+\alpha^2)}.
\]
The identity
$\|(1-Q_\Lambda)S_LC_a\|_2^2=\operatorname{Tr}(D_LC_aC_a^*)$
completes the proof.
\end{proof}

Polarization gives convergence on smooth compact frequency tests. A
smooth squared test equal to one on a fixed compact set bounds its masses;
uniform approximation then gives vague convergence of $\mu_\Lambda$ to
$\mathfrak b_\chi$. No noncompact test has yet been used.

\subsection{A reciprocal parametrix uniform in zero clusters}

Put $F_\chi(z)=L_K(1/2+iz,\chi)$ and $H=2+|T|$. A zero
$\rho=\beta+i\gamma$ corresponds to
$z_\rho=\gamma-i(\beta-1/2)$, so all nontrivial zeros lie in
$|\Im z|<1/2$.

\begin{lemma}\label{lem:hi-rectangle}
For sufficiently large $|T|$, there are a real bump
$a_T\in C_c^\infty((T-2,T+2))$, with $0\le a_T\le1$ and equal
to one on $[T-1/2,T+1/2]$, and a packet of $N\le C\log H$ zeros
$z_1,\ldots,z_N$, counted with multiplicity, with these properties.
Every zero projected into the support of $a_T$ belongs to the packet,
and $a_T$ is one near each such projection. If $R_{T,j}$ is the proper
rational sum of the principal parts of $z^j/F_\chi(z)$ at the packet
zeros, with negative-time prescriptions at real poles, then
\[
 r_{T,j}(\tau)=\frac{\tau^j a_T(\tau)}{F_\chi(\tau)}-R_{T,j}(\tau)
\]
is an ordinary smooth function and, for every fixed $j,m$,
\begin{equation}\label{eq:hi-remainder}
                  \|r_{T,j}^{(m)}\|_2\le H^{C_{j,m}}.
\end{equation}
If $R_{T,j,\pm}(t)$ are the inverse-transform exponential polynomials
on the positive and negative half-lines, extended as whole exponential
polynomials, then for each fixed $A$,
\begin{equation}\label{eq:hi-residue-difference}
 \sup_{-A\le t\le0}|R_{T,j,-}(t)-R_{T,j,+}(t)|
                                         \le H^{C_{j,A}}.
\end{equation}
The same assertions hold with an analytic numerator polynomially bounded
on a fixed neighborhood of the rectangle used in the proof. Constants
do not depend on distances between zeros or their distances to the axis.
\end{lemma}
\begin{proof}
Use a large fixed disk centered at $2+iT$ in the $s$-plane. The
fixed-strip bound is polynomial in $H$, the center value is bounded
below by the Euler product, and the number of zeros in a smaller disk
is $O(\log H)$. Divide by the disk Blaschke product of those zeros.
The quotient is zero free. The maximum principle bounds it above;
Harnack's inequality applied to a constant minus its logarithmic modulus
bounds its reciprocal on a fixed inner disk containing the required
rectangle in the $z$-coordinate. Fixed radii eight, between six and seven,
and five suffice. Large $|T|$ excludes trivial zeros and the principal
pole from these disks.

Let $\gamma_k$ be the real projections of the zeros in the Blaschke
disk, with multiplicity. On each of
$[T-3/2,T-1]$ and $[T+1,T+3/2]$, the integral of
$\log\min(1,|x-\gamma_k|)$ is bounded below uniformly. Summing and
averaging therefore gives $x_-,x_+$ with
\[
       \prod_k\min(1,|x_\pm-\gamma_k|)\ge e^{-CN_0}.
\]
Every factor is at most one, so each individual distance is at least
$e^{-CN_0}$. Choose a width $\varepsilon\ge H^{-C}$ small enough
that comparable product bounds hold within $4\varepsilon$ of the two
chosen lines. The vertical strips are zero free and have polynomial
reciprocal bounds. The horizontal sides at $\Im z=\pm3/4$ stay a
fixed distance from all nontrivial zeros. The resulting rectangle
$\Gamma$ has polynomial reciprocal bounds on its contour and suitable
side neighborhoods.

Take all zeros inside $\Gamma$ as the packet. Choose $a_T$ equal to
one between $x_-+\varepsilon$ and $x_+-\varepsilon$, and zero outside
$[x_--\varepsilon,x_++\varepsilon]$, with transitions in the zero-free
strips. Its fixed derivatives cost at most fixed powers of $H$.

Inside $\Gamma$, subtracting the principal parts leaves the Cauchy
integral of $z^j/F_\chi(z)$ on the contour. It and its fixed derivatives
are polynomially bounded away from a side. Within a transition strip,
move the vertical side to the other side of that strip without crossing
a zero. Cauchy's estimate, with distance comparable to $\varepsilon$,
gives the same bounds. This controls the real remainder and cancels every
real distributional pole, since the cutoff is one there.

For the tails, let $P(z)=\prod_{k=1}^N(z-z_k)$. Multiplying the contour
formula for the combined principal parts by $P$ gives a numerator of
degree less than $N$, with coefficients in powers of $z-T$ bounded by
$H^{C_j}C^N$. This follows by polynomial division on a fixed-size contour;
it involves no division by a root gap. Since $N=O(\log H)$, this is a
polynomial bound. Outside $|\tau-T|\le3$ the roots lie in a fixed
smaller rectangle, so
\[
 |R_{T,j}^{(m)}(\tau)|
       \le H^{C_{j,m}}(1+|\tau-T|)^{-m-1}.
\]
The remainder there is $-R_{T,j}$. This proves
\eqref{eq:hi-remainder}.

Closing the inverse-transform contour in the appropriate half-plane
shows
\[
 R_{T,j,-}(t)-R_{T,j,+}(t)
    =\frac1{2\pi}\int_\Gamma
                    \frac{z^j e^{-izt}}{F_\chi(z)}\,dz.
\]
On the fixed interval $-A\le t\le0$ the exponential is bounded by
$e^{3A/4}$, and the contour length is bounded. This proves
\eqref{eq:hi-residue-difference}. The analytic-numerator version uses
the same contour estimates.
\end{proof}

\begin{lemma}\label{lem:hi-allpole-boundaries}
Let $W_{L,T}$ be the orthogonal projection in $S_LL^2$ onto functions
whose entire Fourier transforms vanish at every packet zero $z_k$ to
its indicated multiplicity. Thus it removes the span of
$1_{[-L,L]}t^j e^{-i\overline z_k t}$. Put
\[
 b_T=a_T/F_\chi,
 \qquad T_{L,T}=U^{-1}C_{b_T}W_{L,T}.
\]
For every fixed $j$,
\begin{equation}\label{eq:hi-allpole-bulk}
 \|UT_{L,T}\|_{\mathcal S_2(L^2,H^j)}
             \le H^{C_j}(1+L)^{N+C_j},\qquad L\ge1.
\end{equation}
For a fixed smooth multiplier $m(t)$ supported in $t\ge-A$, with
bounded derivatives, the upper-translated boundary
$m(t)\tau_{-L}UT_{L,T}\tau_L$ has Hilbert--Schmidt norm at most
$H^C$, uniformly in $L$, after any fixed output derivative and polynomial
output weight. The dual endpoint has the same property.
\end{lemma}
\begin{proof}
The combined proper rational part admits a Newton expansion
\[
 R_{T,0}(z)=\sum_{j=1}^Nd_j\prod_{k=1}^j(z-z_k)^{-1},
 \qquad |d_j|\le H^C.
\]
The coefficient bound follows from the polynomial numerator in the
preceding proof, expressed in $z-T$; divided differences of a polynomial
use only bounded shifted roots and factors $C^N$, not root-gap
denominators.

On an input supported in $[-L,L]$ and with zero moment at $z_k$, divide
by $z-z_k$ using the decaying first-order exponential integration kernel.
Its modulus is at most one. The zero moment forces the result to vanish
beyond the opposite endpoint, so it remains supported in $[-L,L]$.
Its operator and Hilbert--Schmidt norms on that interval are at most
$2L$. Division removes one zero and preserves all remaining conditions,
including multiplicities. A product of $j$ inverse factors therefore
costs at most $(2L)^j$ in Hilbert--Schmidt norm. This also handles real
poles with the prescribed boundary value. The smooth remainder contributes
at most $(2L/(2\pi))^{1/2}\|r_{T,0}\|_2$. This proves
\eqref{eq:hi-allpole-bulk}; fixed derivatives cost only fixed powers of
$H$ because the output frequency support is $[T-2,T+2]$.

After upper-endpoint translation the input lies in $[-2L,0]$ and retains
all its exponential-jet moment conditions. For each output derivative,
use the decomposition with $R_{T,j}$ and $r_{T,j}$. The whole
exponential polynomial $R_{T,j,+}(t-s)$ annihilates the input projection
exactly. Subtract it first. The rational contribution left over is
\[
 1_{t-s<0}\bigl(R_{T,j,-}(t-s)-R_{T,j,+}(t-s)\bigr).
\]
On $t\ge-A$, $s\le0$, its support is the bounded triangle
$-A\le t\le s\le0$. Equation~\eqref{eq:hi-residue-difference}
therefore gives a polynomial Hilbert--Schmidt bound with every fixed
output weight. This is a bound on the combined residue polynomial,
even if individual residues become large.

For the smooth remainder, Plancherel and \eqref{eq:hi-remainder} give
all fixed weighted time norms. In particular
\[
 \int_{t\ge-A,\ s\le0}(1+|t|)^{2J}
              |\check r_{T,j}(t-s)|^2\,dt\,ds
 \le C_{J,A}\int_{u\ge-A}(1+|u|)^{2J+1}
              |\check r_{T,j}(u)|^2du\le H^{C_{J,j,A}}.
\]
Input restriction and right multiplication by an orthogonal projection
cannot increase the norm. Leibniz's rule handles $m$. Using the principal
part of $z^j/F_\chi$ at each derivative stage also includes correctly
any time-zero distribution produced by differentiation.

The exact Poisson identity identifies the dual inverse with the reflected
dual-character reciprocal. More explicitly,
$L_K(s,\bar\chi)g_c(s)=\varepsilon_{\bar\chi}L_K(1-s,\chi)$,
so
\[
        \frac{g_c(s)}{L_K(1-s,\chi)}
                    =\frac{\varepsilon_{\bar\chi}}{L_K(s,\bar\chi)}.
\]
Reflection sends the input zero conditions to exactly that dual packet.
Thus the dual boundary has the same estimates, with no gamma growth or
conductor displacement left over. Lemma~\ref{lem:hi-hankel-cross}
then gives the required ordinary radial derivative budgets as well.
\end{proof}

\subsection{Uniform local mass and Schwartz convergence}

\begin{theorem}\label{thm:hi-uniform-mass}
For the fixed exponent $M=56$ and the stated Hankel cutoff, there are
constants $C,A$ depending on the fixed character such that
\[
              \mu_\Lambda([T,T+1])\le C(2+|T|)^A
                     \qquad(\Lambda\ge2,\ T\in\mathbb R).
\]
The conclusion includes the constrained principal sector and requires no
zero-location or zero-separation assumption. Consequently
$\mu_\Lambda\to\mathfrak b_\chi$ against every Schwartz frequency
test.
\end{theorem}
\begin{proof}
Use the preceding bump centered at $T+1/2$. Let
$P_{L,T}=S_L-W_{L,T}$, which has rank at most $N\le C\log H$.
The local construction applies to $T_{L,T}$ with these additional
off-line zero conditions: the exact identity
$E_\chi T_{L,T}=C_{a_T}W_{L,T}$ is unchanged. By
Lemma~\ref{lem:hi-allpole-boundaries}, all boundary derivative and moment
budgets are bounded by fixed powers of $H$, uniformly in $L$. Their
theta images obey the same bounds by \eqref{eq:hi-theta-graph}.
The outside-input boundary $S_LC_{a_T}(1-S_L)$ is controlled by the
fixed derivative bounds of the bump.

In the principal sector the two constraint rows have the same polynomial
bound. Here are the details that avoid estimating individual residues.
For $k=1,2$, put $\theta_k(t)=e^{t/2}p(e^t)^k$. Then
$(\partial_t-1/2)\theta_k$ is smooth and compactly supported, and
\[
 \widehat\theta_k(z)
 =-\frac{\widehat{(\partial_t-1/2)\theta_k}(z)}{1/2+iz}.
\]
This continuation has only a possible pole at $z=i/2$. On the large-height
rectangles it is analytic with polynomial bounds. The normalized mean
row, up to an arbitrary-power cross error, is the restriction to $s\le0$
of
\[
       \check{(b_T\widehat\theta_2(-\cdot))}(-s)
\]
followed by the translated input projection. The whole reflected
positive-time residue polynomial is annihilated by that projection.
The analytic-numerator form of Lemma~\ref{lem:hi-rectangle} bounds the
remaining smooth part in $L^2$ by a fixed power of $H$. The value row
is the identical dual calculation with numerator
$c\widehat\theta_1(-\cdot)$. Only the unweighted $L^2$ norm of these
input rows is needed; orthogonal projection does not preserve uniform
polynomial input moments. The two output polar profiles in
\eqref{eq:hi-principal-boundaries} have fixed translated $L^2$ norms,
so the additional boundaries are bounded by $H^C$.

The strict-margin estimate is an operator estimate, with constants
independent of the column operator. Combining it with
\eqref{eq:hi-allpole-bulk}, and retaining the column norm explicitly,
bounds the bulk graph error after a fixed derivative budget by
\begin{equation}\label{eq:hi-uniform-bulk-error}
                 H^C(1+L)^{C\log H+C}e^{-\eta L}
\end{equation}
for a fixed $\eta>0$. Exact principal constraint restoration has the
same form by the coordinate estimates above. The cross errors are bounded
by this expression or by the stronger $H^Ce^{-\eta L}$.
Here the derivative budgets are fixed once; they do not grow with the
number of packet zeros. The fixed choice $M=56$ is unchanged.

Choose a fixed $D$ so large that all these errors are at most one when
$L\ge H^D$. Indeed the logarithm of \eqref{eq:hi-uniform-bulk-error}
is at most $C\log H+(C\log H+C)\log(1+L)-\eta L$, which is negative
uniformly above this threshold for sufficiently large $H$.
No approximation of the boundary ranges by the theta image is needed
for this upper bound; contractivity gives
\[
       \|(1-Q_\Lambda)S_LC_{a_T}(1-P_{L,T})\|_2\le H^C.
\]
The complementary input has squared norm at most
$\operatorname{rank}P_{L,T}\le C\log H$, since $\|a_T\|_\infty\le1$.
The input spaces are orthogonal, so their squared Hilbert--Schmidt norms
add exactly. Since $a_T=1$ on $[T,T+1]$, the distance identity proves the
desired mass bound for $L\ge H^D$.

For $L<H^D$, Bessel's inequality gives
\[
 0\le\frac{d\mu_\Lambda}{d\tau}\le\frac L\pi,
 \qquad \mu_\Lambda([T,T+1])\le H^D/\pi.
\]
Bounded heights follow from Theorem~\ref{thm:hi-local-limit} and the
same elementary estimate on the remaining bounded cutoff range.
This proves the uniform polynomial local mass bound.

For a Schwartz test, sum its rapidly decreasing supremum over unit
intervals against that polynomial mass bound. The tails are uniformly
summable. Vague convergence on the compact part therefore extends to
convergence against the full Schwartz test.
\end{proof}

\paragraph{Relation to the uncompressed trace.}
Theorem~\ref{thm:hecke-deep-leakage} also permits passage to the
uncompressed trace. If $Z_\Lambda$ is
the orthonormal theta column, then
$\|(1-S_L)Z_\Lambda\|_2=O(\Lambda^{-17/8})$ and its rank is
$O(\Lambda)$. Consequently
\[
 \|Q_\Lambda-S_LQ_\Lambda S_L\|_1
 \le2\sqrt{\operatorname{rank}Q_\Lambda}
                 \|(1-S_L)Z_\Lambda\|_2
                      =O(\Lambda^{-13/8}).
\]
Thus every bounded convolution operator has vanishing compression trace
error. For $h\in C_c^\infty(\mathbb R)$ and
$H(z)=\int h(t)e^{zt}dt$, the exact compressed identity and the preceding
Schwartz convergence give
\[
 2\log\Lambda\,h(0)-\operatorname{Tr}(Q_\Lambda V(h))
       \longrightarrow\int H(i\tau)\,d\mathfrak b_\chi(\tau).
\]
This proves the trace limit for the constrained principal image.
The next section supplies the two polar coordinates.
```


## Principal polar graph, deep assembly, and comparison

Source: `pro_original/hecke_assembly.tex`, lines 1–244; check events are recorded by original theorem labels. All displayed proof steps below were read in this run.

```latex
\section{The Hecke trace limit and the principal polar coordinates}
\label{sec:hecke-assembly}
The local limit and the uniform frequency bound now give the trace
formula for the deep Hankel selection. This section completes its
principal sector by proving that the two missing coordinates become
vertical in the enlarged Hilbert space.

\begin{proposition}[The principal Hecke graph]
\label{prop:hecke-principal-graph}
Let $\Pi_\Lambda=\Pi_{\Lambda,56}$ for the principal character of
$K=\Q(\sqrt{-3})$. Let $Q_\Lambda$ project onto
$E_1(\operatorname{Ran}\Pi_\Lambda\cap\ker I\cap\ker\operatorname{ev}_0)$.
On $L^2(\R)\oplus\C^2$ define
\[
 J\psi=(E_1\psi,\psi(0),I\psi),\qquad
 \mathcal Q_\Lambda=P_{J\operatorname{Ran}\Pi_\Lambda}.
\]
For all sufficiently large $\Lambda$, the constraint map has rank two,
and
\begin{equation}\label{eq:hecke-vertical-graph}
 \bigl\|\mathcal Q_\Lambda-(Q_\Lambda\oplus0)
                         -P_{\C^2}\bigr\|_1
                         =O(\Lambda^{-1/4}).
\end{equation}
For $H(z)=\int h(t)e^{zt}dt$ and
$R(h)=V(h)\oplus H(-1/2)\oplus H(1/2)$, it follows that
\[
 \Tr(\mathcal Q_\Lambda R(h))-
           \Tr(Q_\Lambda V(h))
                  \longrightarrow H(-1/2)+H(1/2).
\]
No hypothesis on the zeros is used.
\end{proposition}
\begin{proof}
Choose $q,r\in C_c^\infty([0,\infty))$ with
\[
 q(0)=1,\quad Iq=0,\qquad r(0)=0,\quad Ir=1.
\]
Take $r$ to be a normalized bump away from zero, and obtain $q$
by subtracting a multiple of $r$ from a bump equal to one near zero.
The functions $q(|z|^2)$ and $r(|z|^2)$ are smooth and compactly
supported on $\R^2$; hence their radial Fourier transforms, and thus
$\mathcal H_cq$ and $\mathcal H_cr$, decrease faster than every power.
Set
\[
 a=\Lambda^{-1/2},\qquad b=\Lambda^{1/2},\qquad
 q_\Lambda(u)=q(u/a),\qquad r_\Lambda(u)=b^{-1}r(u/b).
\]
For large $\Lambda$ these functions are supported inside $(0,\Lambda)$,
with their prescribed coordinates exactly equal to $(1,0)$ and $(0,1)$.
Their raw norms are $O(\Lambda^{-1/4})$. The exact scaling identities
\[
 E_1[f(\cdot/a)]=a^{1/2}\tau_{\log a}E_1f,
 \qquad
 \mathcal H_c[f(\cdot/a)](v)=a(\mathcal H_cf)(av)
\]
show that their theta norms are also $O(\Lambda^{-1/4})$ and that,
for every $N$,
\begin{equation}\label{eq:hecke-lift-tail}
 \|(1-P_\Lambda)\mathcal H_cq_\Lambda\|_2+
 \|(1-P_\Lambda)\mathcal H_cr_\Lambda\|_2
                                  =O_N(\Lambda^{-N}).
\end{equation}
The corresponding absolute tail integrals have the same property.
Indeed the scaled lower integration limits are respectively
$a\Lambda=\Lambda^{1/2}$ and $b\Lambda=\Lambda^{3/2}$.

Put $A=P_\Lambda\mathcal H_cP_\Lambda\mathcal H_cP_\Lambda$
and $F=P_\Lambda\mathcal H_cP_\Lambda$, so $A=F^2$. For either
seed $f=P_\Lambda f$, the spectral theorem gives
\[
 \|(1-\Pi_\Lambda)f\|_2^2
 \leq\Lambda^{56}\langle(1-A)f,f\rangle
 =\Lambda^{56}\|(1-P_\Lambda)\mathcal H_cf\|_2^2.
\]
The fixed loss $\Lambda^{28}$ in norm is absorbed by
\eqref{eq:hecke-lift-tail}. Thus
$\|\Pi_\Lambda f-f\|_2=O_N(\Lambda^{-N})$ for every $N$.
The mean error is bounded by $\sqrt\Lambda$ times this norm.

Point evaluation needs a separate estimate. Hankel inversion for the
smooth seed gives
\[
 f(0)-(Af)(0)=c\int_\Lambda^\infty(\mathcal H_cf)(v)dv
                                           =O_N(\Lambda^{-N}).
\]
Since $(Fg)(0)=c\int_0^\Lambda g(u)du$ and $F$ is invertible on
the selected subspace,
\[
 |(Af)(0)-(\Pi_\Lambda f)(0)|
 \leq c\sqrt\Lambda\,
                 \|Ff-F^{-1}\Pi_\Lambda f\|_2.
\]
Commutation of $F$, $A$, and $\Pi_\Lambda$ bounds the last norm by
\[
 \|(1-\Pi_\Lambda)f\|_2+
 (1-\Lambda^{-56})^{-1/2}\|(A-1)f\|_2.
\]
Also $(1-A)f=P_\Lambda\mathcal H_c(1-P_\Lambda)\mathcal H_cf$.
Consequently the value error, as well as the mean error, is
$O_N(\Lambda^{-N})$. This uses the explicit band kernel rather than
an invalid point-evaluation estimate in fractional logarithmic Sobolev
space.

For any fixed $3/8<s<1/2$, the projected seeds have at most polynomial
$H_D^s$ norm by Proposition~\ref{prop:hankel-raw-estimates}; the
unprojected seeds have $H_D^s$ norms $O(\Lambda^{-1/4})$ by scaling.
Interpolation with the arbitrary-power raw error gives
\[
 \|\Pi_\Lambda f-f\|_{H_D^{3/8}}=O_N(\Lambda^{-N}).
\]
The graph bound \eqref{eq:hecke-graph} gives the same theta error.
The two projected coordinate columns form a matrix
$M_\Lambda=I_2+O_N(\Lambda^{-N})$. Multiplication by its inverse
produces $w_{1,\Lambda},w_{2,\Lambda}\in\operatorname{Ran}\Pi_\Lambda$
with coordinates exactly $(1,0)$ and $(0,1)$ and
\[
                  \|E_1w_{j,\Lambda}\|_2=O(\Lambda^{-1/4}).
\]
The constraint map therefore has rank two.

Since $J(\operatorname{Ran}\Pi_\Lambda\cap\ker I\cap\ker\operatorname{ev}_0)
=\operatorname{Ran}Q_\Lambda\oplus0$, the difference
$\mathcal Q_\Lambda-(Q_\Lambda\oplus0)$ is an orthogonal projection
of rank two. Its range is the graph over $\C^2$ of the operator
$X_\Lambda$ whose columns are $(1-Q_\Lambda)E_1w_{j,\Lambda}$.
Hence $\|X_\Lambda\|=O(\Lambda^{-1/4})$. The graph-projection
formula
\[
 P_{\operatorname{graph}X}=
 \begin{pmatrix}X\\I_2\end{pmatrix}
 (I_2+X^*X)^{-1}
 \begin{pmatrix}X^*&I_2\end{pmatrix}
\]
gives \eqref{eq:hecke-vertical-graph}; the difference from the vertical
projection has rank at most four and operator norm $O(\|X_\Lambda\|)$.
Finally raw unitary dilation by $e^t$ acts on the two coordinates by
$e^{-t/2}$ and $e^{t/2}$. Its theta action is $V(e^t)$, so its
integrated action is exactly the stated $R(h)$. Trace-norm convergence
against this bounded operator proves the last assertion.
\end{proof}

\subsection{Assembly for the auxiliary deep selection}
For each fixed character, Theorem~\ref{thm:hi-local-limit} identifies
the limit on compact frequency tests, and
Theorem~\ref{thm:hi-uniform-mass} extends it to every Schwartz test.
For $h\in C_c^\infty(\R)$ the function $H(i\tau)$ is Schwartz.
The exact compressed trace identity therefore gives
\[
 2Lh(0)-\Tr(S_LQ_{\chi,\Lambda}S_LV(h))
                   \longrightarrow\mathfrak B_\chi(h).
\]
The rank bound and Theorem~\ref{thm:hecke-deep-leakage} imply
\[
 \|Q_{\chi,\Lambda}-S_LQ_{\chi,\Lambda}S_L\|_1
 \leq2\sqrt{\operatorname{rank}Q_{\chi,\Lambda}}
              \|(1-S_L)Z_{\chi,\Lambda}\|_2
                         =O(\Lambda^{-13/8}).
\]
Thus the same limit holds for the uncompressed image projection.
Proposition~\ref{prop:hecke-principal-graph} proves the principal
polar correction. This completes the auxiliary deep-cutoff trace
formula. Theorem~\ref{nh:theorem} uses its upper bound and uniform
mass estimate to prove the fixed-threshold statement.

For the finite-order test algebra of Section~\ref{sec:complex-place},
only finitely many character blocks occur. Summing the sector identities
gives
\[
 \lim_{\Lambda\to\infty}
 \left(2\log\Lambda\,h(1)-\Tr(\mathcal Q_\Lambda R(h))
       +\int_\R h_1(t)(e^{-t/2}+e^{t/2})dt\right)
                 =\sum_{\chi\in F}\mathfrak B_\chi(h_\chi).
\]
Here $\mathcal Q_\Lambda$ is the direct sum of the sector projections;
its product with a finite-order test has finite rank. The limit is a
positive distribution on convolution squares. By the Hecke form of
Weil's criterion, it equals Weil's distribution on every test in these
sectors if and only if every finite-order Hecke function of $K$ has
its nontrivial zeros on the critical line. This implication uses neither
simple zeros nor a faithful representation of their full nilpotent jets.

\subsection{Comparison with a fixed concentration threshold}
\begin{proposition}[Comparison with the threshold $1/2$]
\label{prop:hecke-natural-upper}
Let $Q_\Lambda^{\mathrm{nat}}$ be the full-Gram theta-image projection
for $1_{[1/2,1]}(A_\Lambda)$, with the same principal constraints,
and let $Q_\Lambda^{\mathrm{deep}}$ denote the selection used above.
Let $\mu_\Lambda^{\mathrm{nat}}$ and $\mu_\Lambda^{\mathrm{deep}}$
be their compressed defect measures. Then
\[
 0\leq\mu_\Lambda^{\mathrm{nat}}\leq
                     \mu_\Lambda^{\mathrm{deep}}.
\]
In particular the natural measures have a uniform polynomial local-mass
bound, and for every nonnegative Schwartz function $\varphi$,
\[
 \limsup_{\Lambda\to\infty}\int\varphi\,d\mu_\Lambda^{\mathrm{nat}}
                              \leq\int\varphi\,d\mathfrak b_\chi.
\]
Writing $R_\Lambda=Q_\Lambda^{\mathrm{nat}}-Q_\Lambda^{\mathrm{deep}}$,
the natural compressed measures converge to $\mathfrak b_\chi$ on
Schwartz tests if and only if
\begin{equation}\label{eq:hecke-natural-extra-image}
 \|R_\Lambda S_LC_a\|_2\longrightarrow0
                           \qquad(a\in C_c^\infty(\R)).
\end{equation}
\end{proposition}
\begin{proof}
The deep raw subspace is contained in the natural one, also after
intersection with the two principal kernels. Their theta-image
subspaces are therefore nested, so $R_\Lambda$ is an orthogonal
projection and
\[
 0\leq S_L-S_LQ_\Lambda^{\mathrm{nat}}S_L
       \leq S_L-S_LQ_\Lambda^{\mathrm{deep}}S_L.
\]
Taking the Fourier diagonal gives the measure inequalities. The
uniform mass bound and the stated upper limit follow from the deep
theorem. Furthermore the exact trace identity gives
\[
 \int |a|^2\,d(\mu_\Lambda^{\mathrm{deep}}-
                          \mu_\Lambda^{\mathrm{nat}})
                 =\|R_\Lambda S_LC_a\|_2^2.
\]
Thus equality of the limits implies \eqref{eq:hecke-natural-extra-image}.
Conversely, that condition gives convergence on squared smooth compact
tests. Polarization gives all smooth compact tests, and the common
polynomial local-mass bound then gives every Schwartz test.
\end{proof}

This identifies the contribution of the additional theta-image
directions. Passing from the compression to the uncompressed trace
also requires
\[
 \Tr\bigl((Q_\Lambda^{\mathrm{nat}}-
                 S_LQ_\Lambda^{\mathrm{nat}}S_L)V(h)\bigr)\longrightarrow0.
\]
Neither assertion follows merely from the equality of the leading raw
ranks. The concentration calculation before arithmetic Gram normalization
does not by itself control these two image-space quantities.
Section~\ref{nh:section} proves the needed estimates by arithmetic
duality and mean-square summation.
```


## Unconditional Hecke band consequence (NF-BAND-2026)

Let χ be a primitive finite-order Hecke character of K=Q(√−3), Qχ=3Nfχ, and let Bχ and Wχ be respectively its harmonic-measure distribution and its completed-zero evaluation distribution. Put

\[
Z_{2,\chi}=\sum_\rho\frac{m_\rho}{1+\gamma_\rho^2},\qquad
\mathcal N_\delta(h)=|h(0)|+\int_{\mathbb R}e^{\delta|t|}
\bigl(|t||h''(t)|+2|h'(t)|+(1+\delta^2)|t||h(t)|\bigr)\,dt.
\]

Then, using Cureton and Thorner (2026), Corollary 1.2, the unconditional estimate is

\[
|\mathfrak B_\chi(h)-\mathfrak W_\chi(h)|
\le\frac{15}{16}\mathcal N_{15/32}(h)Z_{2,\chi},
\qquad Z_{2,\chi}\ll_K\log(2+Q_\chi).
\]

For a primitive Hecke character induced by a Dirichlet norm pullback, including the principal character, Bχ(h)=Wχ(h) for every compact smooth h. Thus in those sectors the proved cutoff limit is ordinary completed-zero evaluation, and the principal graph supplies the two polar evaluations. This conclusion is unconditional under the supplied Alpöge theorem, without using the broader totally-real/CM result.

**Proof.** Cureton–Thorner's Corollary 1.2 states nonvanishing for Re(s)>31/32 for every finite-order Hecke character over every number field. Coefficient conjugation and the functional equation reflect the completed zero divisor by ρ↦1−bar(ρ). Hence |Re(ρ)−1/2|≤15/32. Apply the already-proved quantitative band estimate (`thm:band-bound`) with δ=15/32; its conductor-weighted zero count is proved in `cor:hecke-band` above. The coefficient is 2δ=15/16. For a norm pullback to the abelian field K, Artin formalism factors the primitive Hecke L-function into primitive Dirichlet L-functions. Alpöge's theorem puts each nontrivial zero on the critical line. Every harmonic measure is then its Dirac mass, proving Bχ=Wχ term by term; summation is justified by the weighted zero count. The existing natural Hankel trace theorem identifies Bχ with the cutoff limit. This proves all assertions. □

**Check status.** The substitution, factorization scope and proof have been written here after the targeted reading. The parent performed a separate targeted proof check on 2 December 2026 and passed the strip confinement, factorization scope and constants. The core theorem used is supplied at `RH_AND_AFTER/generalizations/2610.00200/DedekindZeta.tex`, Corollary `cor:Hecke`; the abelian factorization is also spelled out in Axiom Math, Proposition `prop:abelian-norm`, `sections/scope.tex`. These source statements were opened in this run.

**Place in the series.** This is the unconditional specialization of the original Hecke band corollary; it is not a second proof of the general half-plane theorem or of Dirichlet GRH. For the cubic 269 content reduction, β=31/32 and ρ=1/2 give (β−1/2)/(2β−ρ/2)=5/18. The balanced-convolution reduction is an earlier result and is not re-proved here; the supplied cubic paper's `remaining.tex`, “The estimate still required”, distinguishes it from the missing arithmetic cancellation.


## Part II. Natural Hankel, newform, Artin and matrix modules

### Complete checked proofs for the continuation of the Connes series

Model: GPT-6 Astra Pro. Reasoning effort: not exposed by the runtime.
Reviewer: /root/extensions. Check date: 2 December 2026.

## What this handoff contains

This is the complete proof text of the retained results in the seven assigned
mathematical modules, adapted from the supplied 101-page manuscript after a
targeted check. All definitions, statements, proofs and explanatory domain
arguments in those modules are retained. The mathematical text is not replaced
by an audit summary. The accompanying audit.md records the checks and the exact
source applications. Check records use targeted proof check, not independent
re-proof, because the reviewer read the original proofs.

Every displayed label is a stable original identifier. A reference to a label
outside these seven modules has its exact source-file and line locator in
external_dependencies.tsv. In the combined PROOFS_FOR_THE_SERIES.md, these are
the rational/harmonic and Hecke modules supplied by the other reviewers; their
statements are mathematical prerequisites, not additional unspoken conjectures.
Classical source theorems are cited rather than re-proved.

The retained results serve three purposes in the series: concrete Bessel and
theta estimates beyond the general gamma-factor theorem; complete scalar
newform and Artin realizations; and exact matrix normalization and spectral
obstructions. The trace-limit portion of the scalar Hecke/newform theorems also
follows from 2612.00155, Theorems 1.2–1.3. The raw rank, explicit Gram bounds,
weighted Riesz identity and row-functional proofs remain useful detailed inputs.

### Revisions applied before this handoff

1. The derivative-count parameters in the cross-operator statement are explicitly
   nonnegative integers. Arbitrary real decay powers follow by increasing the
   integer.
2. Statements that a proof imposes no zero-location hypothesis are retained with
   their literal meaning. Classical zero-free-region theorems enter the
   reciprocal-coefficient lemmas. No assertion of independence from all
   zero-location theorems is made.
3. The original matrix and Artin open-status paragraphs are replaced by the
   exact current distinctions below and after the relevant modules.
4. The integral-order angular Bessel argument is unchanged mathematically;
   bounded ordinary derivatives at zero are asserted only in order zero.
5. The archimedean Godement–Jacquet test-vector citation is corrected to
   Humphries (2025), Theorem 4.23, in the published article. The older locator
   4.22 in the supplied manuscript now denotes a remark.

### Current status beyond the original construction

The supplied successor connes_prolate_artin_GLn/main_results.tex,
thm:intro-traces (lines 41–68), proves even degree-two and arbitrary degree-three
Artin cutoffs under entireness of the individual Artin L-function. Its following
holomorphy results identify unconditional cases. This does not establish
unrestricted Artin holomorphy or RH.

For regularized matrix balls and the original example L=log Lambda, the same
source, thm:intro-matrix (lines 202–224), gives zero local defect for n>=2.
The successful all-zero family is instead thm:intro-general-harmonic-traces
(lines 383–416): a fixed complete harmonic degree, the calibrated determinant
window and specified radial regularization, with both full and windowed Gram
normalization. Its proof is the exact successor reference, not a result
re-proved in this handoff. The normalization identities and counterexamples
proved below remain valid and explain why these specifications matter.


## Source module: hankel_cutoff_estimates.tex

**Check and destination.** All three propositions pass the targeted check:
the Bessel transition trace, band extension and strict-margin approximation,
including the principal two-profile repair. Retain as concrete geometry in the
series; no zero-location result enters these geometric proofs.


### A finite Hankel selection and its interior approximation


**Label: sec:hankel-selection**


This section constructs a complex-place concentration cutoff without
using a zero-location theorem and proves its archimedean approximation
estimates. It does not estimate the inverse Gram matrix of its Hecke
theta images.

Fix $c>0$ and use the unitary involution $\mathcal H_c$ of
Proposition [prop:complex-concentration]. On $L^2((0,\infty),dx)$
put

$$
P_\Lambda=1_{(0,\Lambda)},\qquad
 B_\Lambda=\mathcal H_cP_\Lambda\mathcal H_c,\qquad
 A_\Lambda=P_\Lambda B_\Lambda P_\Lambda,
 \qquad \Pi_\Lambda=1_{[1/2,1]}(A_\Lambda).
$$

The last expression is the spectral projection. It defines a finite
Hankel, or circular prolate, selection by concentration, rather than
by an arbitrarily rounded index. It depends on $c$ and $\Lambda$ and
not on the zeros of an $L$-function.
Let $(Uf)(t)=e^{t/2}f(e^t)$, and write $H_D^s$ for the pullback
of the ordinary Sobolev space $H^s(\mathbb{R},dt)$ by $U$.


#### Proposition — Size of the Hankel selection


**Label: prop:hankel-selection-size**


The selected concentration eigenvalues are at least $1/2$, while
every omitted positive eigenvalue is less than $1/2$. With $c$ fixed,

$$
\operatorname{rank}\Pi_\Lambda
     =\frac{2c\Lambda}{\pi}+O_c(\log(2+\Lambda)).
$$

More precisely,

$$
\operatorname{Tr}(A_\Lambda-A_\Lambda^2)=O_c(\log(2+\Lambda)),
 \qquad
 |\operatorname{rank}\Pi_\Lambda-\operatorname{Tr} A_\Lambda|
          \leq2\operatorname{Tr}(A_\Lambda-A_\Lambda^2).
$$


**Proof.**

The concentration operator is positive, compact, and at most the
identity. Its trace is finite by
Proposition [prop:complex-concentration], so the spectral
selection is finite dimensional. The assertions about selected and
omitted eigenvalues follow from its definition.

Here is a direct estimate of the transition mass. Change variables
$r=2c\sqrt{\Lambda x}$ by the unitary map

$$
(J_\Lambda f)(r)
    =\left(\frac{r}{2c^2\Lambda}\right)^{1/2}
                        f\left(\frac{r^2}{4c^2\Lambda}\right).
$$

Under this map $B_\Lambda$ becomes the Bessel projection with kernel

$$
K(r,s)=\sqrt{rs}\int_0^1vJ_0(rv)J_0(sv)\,dv,
$$

and $P_\Lambda$ becomes restriction to $(0,Z)$, where $Z=2c\Lambda$.
The Bessel differential equation, integrated once, gives for $r\ne s$

$$
K(r,s)=\frac{\sqrt{rs}}{s^2-r^2}
       \bigl(sJ_1(s)J_0(r)-rJ_1(r)J_0(s)\bigr),
 \qquad
 K(r,r)=\frac r2\bigl(J_0(r)^2+J_1(r)^2\bigr).
$$

The standard bounds $|J_0(t)|+|J_1(t)|\leq C(1+t)^{-1/2}$
follow, for example, by splitting their trigonometric integral
representations at distance $t^{-1/2}$ from the stationary points
and integrating by parts on the complement. Their power series
give $J_0(t)=O(1)$ and $J_1(t)=O(t)$ near zero.
For $r,s\geq1$, the displayed off-diagonal formula gives
$|K(r,s)|\leq C|r-s|^{-1}$, while Cauchy--Schwarz in its integral
formula and the diagonal bound give $|K(r,s)|\leq C$.
For $0<r<1$ and $s\geq2$, the same formula gives
$|K(r,s)|\leq C\sqrt r/s$.

Since $B_\Lambda$ is a projection, its kernel therefore yields,
for $Z\geq2$,

$$
\begin{split}
 \operatorname{Tr}(A_\Lambda-A_\Lambda^2)
 &=\int_0^Z\int_Z^\infty|K(r,s)|^2\,ds\,dr\\
 &\leq C\int_1^Z\int_Z^\infty
          \min(1,|s-r|^{-2})\,ds\,dr+C/Z\\
 &\leq C\log(2+Z).
 \end{split}
$$

The final inequality follows by putting $u=Z-r$ and $v=s-Z$:
the inner integral is at most $C/(1+u)$.
For each $0\leq\nu\leq1$,
$|1_{\nu\geq1/2}-\nu|\leq2\nu(1-\nu)$.
Sum over the eigenvalues and use
$\operatorname{Tr} A_\Lambda=Z/\pi+O(\log(2+Z))$ from
[eq:hankel-trace]. This proves all assertions.

$\square$


#### Proposition — Band extensions and dilation regularity


**Label: prop:hankel-raw-estimates**


There is $d>0$ such that, for all sufficiently large $\Lambda$ and
every $\psi\in\operatorname{Ran}\Pi_\Lambda$,

$$
\int_{d/(c^2\Lambda)}^\Lambda|\psi(x)|^2dx
       \geq\tfrac12\|\psi\|_2^2,
 \qquad
 \|\psi\|_{H_D^s}\leq C_{c,s}(1+\Lambda)^s\|\psi\|_2,
                   \quad0<s<1/2.
$$

The band extension
$W_\Lambda\psi=B_\Lambda(A_\Lambda|_{\operatorname{Ran}\Pi_\Lambda})^{-1}\psi$
satisfies $P_\Lambda W_\Lambda\psi=\psi$ and
$\|W_\Lambda\|\leq\sqrt2$.
Its ordinary raw derivatives obey

$$
\sup_{x\geq0}|(W_\Lambda\psi)^{(j)}(x)|
             \leq C_{c,j}\Lambda^{j+1/2}\|\psi\|_2
                 \qquad(j=0,1,\ldots).
$$


**Proof.**

On the selected space the inverse of $A_\Lambda$ has norm at most
two, and

$$
\|W_\Lambda\psi\|_2^2
     =\langle\psi,A_\Lambda^{-1}\psi\rangle\leq2\|\psi\|_2^2.
$$

The equality after restriction is the definition of $A_\Lambda$.
Write $w=W_\Lambda\psi$. Its Hankel transform is supported in
$(0,\Lambda)$. The bound $|J_0|\leq1$ and Cauchy--Schwarz give
$|w(x)|\leq c\sqrt\Lambda\|w\|_2$.
Thus the squared mass in $(0,d/(c^2\Lambda))$ is at most
$2d\|\psi\|_2^2$. Choose $d\leq1/4$.
For the derivatives, the identity

$$
\partial_x^jJ_0(2c\sqrt{xy})
       =(-c)^j(y/x)^{j/2}J_j(2c\sqrt{xy})
$$

and $|J_j(t)|\leq(t/2)^j/j!$ imply
$|\partial_x^jJ_0(2c\sqrt{xy})|\leq c^{2j}y^j/j!$.
The latter Bessel bound follows directly from its Poisson integral
representation. Integrate the squared bound over $0<y<\Lambda$
and apply Cauchy--Schwarz. The formula extends continuously to
$x=0$ by the Bessel series.

To estimate the dilation derivative, put $F(z)=w(|z|^2)$ on
$\mathbb{R}^2$. The radial Fourier formula shows that $\widehat F$ is
supported in $|\xi|\leq(c/\pi)\sqrt\Lambda$, and
$\|F\|_2^2=\pi\|w\|_2^2$. Plancherel gives
$\|\nabla F\|_2\leq2c\sqrt\Lambda\|F\|_2$.
Since $x\partial_xw$ corresponds to $\tfrac12z\cdot\nabla F$,

$$
\|xw'(x)\|_{L^2(0,\Lambda)}
             \leq c\Lambda\|w\|_2.
$$

Consequently $f=U\psi$, on $(-\infty,L)$ with $L=\log\Lambda$,
has interior derivative norm at most
$C_c(1+\Lambda)\|\psi\|_2$. Its value tends to zero at the lower
end, since $w$ is bounded near zero. The elementary trace estimate
$|f(L-)|^2\leq2\|f\|_2\|f'\|_2$ and the distributional Fourier
identity for its zero extension show that, for $M\geq1$,

$$
\|f\|_{H^s}^2\leq C_s\bigl(
 M^{2s}\|f\|_2^2+M^{2s-2}\|f'\|_2^2
                         +M^{2s-1}|f(L-)|^2\bigr).
$$

The last frequency integral converges exactly when $s<1/2$.
Take $M=1+\Lambda$ to obtain the stated estimate.

$\square$


#### Proposition — Strict-margin Hankel approximation


**Label: prop:hankel-interior-approximation**


Let $p\in C_c^\infty([0,1))$ equal one near zero, with
$0\leq p\leq1$, and set

$$
P^p_\Lambda=p(x/\Lambda),\qquad
 B^p_\Lambda=\mathcal H_cp(x/\Lambda)\mathcal H_c.
$$

For every $0\leq\sigma<1/2$ and $A>0$,

$$
\|(1-\Pi_\Lambda)P^p_\Lambda B^p_\Lambda P^p_\Lambda
                         \|_{L^2\to H_D^\sigma}
                   \leq C_{c,p,\sigma,A}\Lambda^{-A}.
$$

The same conclusion holds for each fixed smooth profile supported
strictly inside $(0,1)$, dilated in the norm variable by $\Lambda$,
and for the Hankel transforms of such dilates. For a family already
satisfying $I\psi=\psi(0)=0$, with the stated superpolynomial
projection error and polynomial ordinary local derivative bounds,
the principal constraints can be restored with the same arbitrarily
strong rate, using two projected profiles.


**Proof.**

On radial $L^2(\mathbb{R}^2)$ the two soft operators are multiplication by
$p(|z|^2/\Lambda)$ and the Fourier multiplier
$p((\pi/c)^2|\xi|^2/\Lambda)$. Choose $b<1$ containing the support
of $p$. The latter multiplier is supported in the disk of radius
$(c/\pi)\sqrt{b\Lambda}$, while the hard band has radius
$(c/\pi)\sqrt\Lambda$. The Fourier transform of the former
multiplier is
$\Lambda\widehat{p(|\cdot|^2)}(\sqrt\Lambda\,\xi)$.
Its Schwartz decay and the fixed relative gap between these disks
give, by Schur's test,

$$
\|(1-B_\Lambda)P^p_\Lambda B^p_\Lambda\|_{2\to2}
                                  =O_{c,p,M}(\Lambda^{-M})
$$

for every fixed $M$. The final soft time multiplication gives
zero hard time tail.
For a vector $f$ supported in $(0,\Lambda)$, the omitted-eigenvalue
bound gives directly

$$
\|(1-\Pi_\Lambda)f\|_2^2
       \leq2\langle f,(1-A_\Lambda)f\rangle
       =2\|(1-B_\Lambda)f\|_2^2.
$$

This proves the raw superpolynomial estimate.

For any fixed $s<1/2$, the preceding proposition bounds the selected
part in $H_D^s$ by $C\Lambda^s$ times the raw input norm. The soft
part has the same bound: its first dilation derivative costs
$O(1+\Lambda)$ by the radial band estimate, and it vanishes before
the hard endpoint. Interpolate this coarse $H_D^s$ bound with the
raw estimate, taking $\sigma<s<1/2$ and then taking $M$ large.
This proves the operator estimate for every $A$.

Let $(D_r f)(x)=r^{-1/2}f(x/r)$. Direct substitution gives
$\mathcal H_cD_r=D_{1/r}\mathcal H_c$, so the Hankel transform
reverses the dilation generator and preserves every $H_D^s$ norm.
For a fixed smooth profile $\beta$ in the statement,
$\mathcal H_c\beta$ is Schwartz in the radial variable, hence has
every polynomial decay rate in the norm variable. The identity
$\mathcal H_cD_\Lambda\beta=D_{1/\Lambda}\mathcal H_c\beta$
therefore gives every polynomially small hard band tail, while
the raw time tail is zero. For its Hankel dual the roles reverse.
For a profile with a small raw time tail, first restrict it by
$P_\Lambda$; the resulting band tail increases by at most that time
tail. Thus the preceding projection bound is at most a fixed
constant times the sum of both raw tails. The same interpolation
proves the claimed fixed-profile conclusions.

Choose $\beta$ supported away from zero with $I\beta=1$.
The two profiles

$$
b_{\Lambda,+}=D_\Lambda\beta,\qquad
 b_{\Lambda,-}=c^{-1}\mathcal H_cD_\Lambda\beta
$$

have identity matrix for the normalized constraints
$I/\sqrt\Lambda$ and $\operatorname{ev}_0/\sqrt\Lambda$:
indeed $(\mathcal H_cf)(0)=cIf$ and
$I\mathcal H_cf=f(0)/c$ for these Schwartz profiles.
Their projected constraint matrix tends to the identity with
every polynomial rate. For the mean, use Cauchy--Schwarz on the
time interval and the Schwartz exterior tail of the dual profile.
For evaluation, the projection error has every raw $L^2$ rate,
whereas its ordinary derivative on $(0,1)$ has polynomial growth
by the preceding band-extension estimate. The one-dimensional
trace inequality

$$
|F(0)|^2\leq C\|F\|_{L^2(0,1)}
          \bigl(\|F'\|_{L^2(0,1)}+\|F\|_{L^2(0,1)}\bigr)
$$

proves the evaluation assertion. Subtracting the two projected
profiles multiplied by the inverse constraint matrix restores
the constraints exactly. The correction has every prescribed
$H_D^\sigma$ rate whenever the original constraint errors do.

$\square$


If a Hecke theta multiplier satisfies a fixed bound
$|L_K(1/2+i\tau,\chi)|\leq C(1+|\tau|)^\sigma$ for some
$\sigma<1/2$, the last proposition immediately gives theta graph
approximation, by Plancherel. Such a subconvex estimate is a
separate arithmetic input. Neither that estimate nor the purely
archimedean propositions prove the inverse theta Gram inequality
or the smoothed theta-tail estimate needed for a Hecke trace limit.
Proposition [prop:hecke-crude-gram],
Theorem [thm:hecke-deep-leakage], and
Theorem [thm:hi-local-limit] establish those arithmetic and
local-limit comparisons for the deeper selection below.


## Source module: hankel_high_concentration.tex

**Check and destination.** All three statements pass.
The rank lower bound is the soft-compression argument, not an inference from
variance alone. The graph-tail exponent and the numerical substitution in the
abstract criterion were recalculated. Retain the complete deep-cutoff mechanism.


### A high-concentration Hankel cutoff


**Label: sec:hankel-high-concentration**


The following selection is different from the fixed threshold
$1/2$ used in Section [sec:hankel-selection]. This difference is
part of the definition: the present cutoff retains only modes whose
concentration error is at most a prescribed negative power of
$\Lambda$. All constants in this section may depend on the fixed
Hankel parameter $c>0$.

On $L^2((0,\infty),dx)$ let

$$
P_\Lambda=1_{(0,\Lambda)},\qquad
 B_\Lambda=\mathcal H_cP_\Lambda\mathcal H_c,\qquad
 A_\Lambda=P_\Lambda B_\Lambda P_\Lambda,
 \qquad F_\Lambda=P_\Lambda\mathcal H_cP_\Lambda.
$$

Thus $A_\Lambda=F_\Lambda^2$. Fix $M>0$, put
$\delta_\Lambda=\Lambda^{-M}$, and, for sufficiently large $\Lambda$,
define


**Label: eq:hankel-high-cutoff**

$$
\Pi_{\Lambda,M}=1_{[1-\delta_\Lambda,1]}(A_\Lambda),
 \qquad
 W_{\Lambda,M}=B_\Lambda
       (A_\Lambda|_{\operatorname{Ran}\Pi_{\Lambda,M}})^{-1}.
$$

The inverse in the last expression acts only on the selected space.
As before, $H_D^s$ denotes the Sobolev norm after the unitary change
of variables $Uf(t)=e^{t/2}f(e^t)$.


#### Proposition — Size, extension, and graph tail


**Label: prop:hankel-high-cutoff**


The selection in [eq:hankel-high-cutoff] is finite and


**Label: eq:hankel-high-rank**

$$
\operatorname{rank}\Pi_{\Lambda,M}
                 \sim\frac{2c\Lambda}{\pi}.
$$

Its selected eigenvalues are at least $1-\Lambda^{-M}>0$;
every omitted positive eigenvalue is strictly less than
$1-\Lambda^{-M}<1$. For $\psi$ in its range,


**Label: eq:high-right-inverse**

**Label: eq:high-extension-norm**

**Label: eq:high-raw-tail**

$$
\begin{aligned}

 P_\Lambda W_{\Lambda,M}\psi&=\psi,


\\
 \|W_{\Lambda,M}\psi\|_2^2
        &\leq(1-\delta_\Lambda)^{-1}\|\psi\|_2^2,


\\
 \|(1-P_\Lambda)W_{\Lambda,M}\psi\|_2^2
        &\leq\frac{\delta_\Lambda}{1-\delta_\Lambda}
                                      \|\psi\|_2^2.


\end{aligned}
$$

For every fixed $0\leq\sigma<s<1/2$,


**Label: eq:high-graph-tail**

$$
\|(1-P_\Lambda)W_{\Lambda,M}\psi\|_{H_D^\sigma}
 \leq C_{c,M,s,\sigma}
       \Lambda^{\sigma-\frac M2(1-\sigma/s)}\|\psi\|_2.
$$

In particular, any prescribed negative power on the right is
obtained by choosing a sufficiently large fixed $M$.


**Proof.**

Finiteness follows from $\operatorname{Tr} A_\Lambda<\infty$. Since
$\Pi_{\Lambda,M}\leq1_{[1/2,1]}(A_\Lambda)$ for large $\Lambda$,
all the raw estimates in
Proposition [prop:hankel-raw-estimates] apply uniformly to this
smaller space. Directly,

$$
\|W_{\Lambda,M}\psi\|_2^2
     =\langle\psi,A_\Lambda^{-1}\psi\rangle,
 \qquad P_\Lambda W_{\Lambda,M}\psi=\psi.
$$

Subtract $\|\psi\|_2^2$ from the first identity to obtain
[eq:high-raw-tail].

For the global Sobolev bound, the finite Hankel transform commutes
with its square and therefore preserves every spectral subspace
used here. It is invertible on the selected space and

$$
\|F_\Lambda^{-1}\Pi_{\Lambda,M}\|
                       \leq(1-\delta_\Lambda)^{-1/2}.
$$

Moreover


**Label: eq:high-extension-hankel**

$$
W_{\Lambda,M}\psi
            =\mathcal H_cP_\Lambda F_\Lambda^{-1}\psi.
$$

Indeed, $F_\Lambda A_\Lambda^{-1}=F_\Lambda^{-1}$ on this
subspace. The identity
$\mathcal H_cD_r=D_{1/r}\mathcal H_c$ shows that $\mathcal H_c$
is an isometry on every $H_D^s$. Apply the earlier raw estimate
to $F_\Lambda^{-1}\psi$ to get

$$
\|W_{\Lambda,M}\psi\|_{H_D^s}
                         \leq C_{c,s}\Lambda^s\|\psi\|_2.
$$

Multiplication by $1_{(\log\Lambda,\infty)}$ is bounded on
$H^s(\mathbb R)$, uniformly in the endpoint, for $0<s<1/2$.
One direct proof uses the fractional difference quotient formula:
the cross-boundary contribution is a constant multiple of
$\int_0^\infty |f(L+u)|^2u^{-2s}du$, which is bounded by the
$H^s$ norm by the one-dimensional fractional Hardy inequality.
For completeness, apply the difference quotient formula on
$I_j=(2^{-j-1},2^{-j})$, $j\geq0$, and let $m_j$ be the mean
of $f(L+\cdot)$ on $I_j$. The oscillation terms satisfy

$$
\sum_{j\geq0}|I_j|^{-2s}
       \int_{I_j}|f(L+u)-m_j|^2du
                    \leq C_s[f]_{\dot H^s}^2.
$$

The difference of two adjacent means is bounded by their
cross-interval difference quotient integral times
$C_s|I_j|^{2s-1}$. Put $\rho=2^{-(1-2s)}<1$.
The elementary discrete inequality

$$
\sum_{j\geq0}\rho^j|m_j|^2
 \leq C_\rho\left(|m_0|^2+
                \sum_{j\geq0}\rho^j|m_{j+1}-m_j|^2\right)
$$

follows by writing each $m_j$ as a partial sum and applying
the $\ell^1*\ell^2$ convolution bound to the sequence
$\rho^{j/2}$. This controls the mean terms by the same
fractional seminorm and an $L^2$ term. The region $u\geq1$
is controlled directly by $\|f\|_2^2$. These estimates prove
the asserted Hardy inequality, and explain the restriction
$2s<1$.
Consequently the exterior part also has $H_D^s$ norm
$O_{c,s}(\Lambda^s\|\psi\|_2)$. Interpolate this estimate with
[eq:high-raw-tail], using the Fourier definition of the
Sobolev norms and Hölder's inequality. The resulting powers are
$\Lambda^{-M(1-\sigma/s)/2}\Lambda^\sigma$, as asserted.

It remains to prove the lower rank asymptotic; a transition-width
theorem is unnecessary. Fix $0<a<1$, and choose a smooth function
$h$, equal to one on $[0,a]$, supported in $[0,b]$ for some $b<1$,
with $0\leq h\leq1$. Put $p=h^2$ and

$$
K^p_\Lambda=P^p_\Lambda B^p_\Lambda P^p_\Lambda,
 \quad P^p_\Lambda=p(x/\Lambda),
 \quad B^p_\Lambda=\mathcal H_cp(x/\Lambda)\mathcal H_c.
$$

Then $0\leq K^p_\Lambda\leq1$. The strict-margin Fourier argument
in Proposition [prop:hankel-interior-approximation] gives

$$
\|(1-B_\Lambda)P^p_\Lambda(B^p_\Lambda)^{1/2}\|_{2\to2}
                                         =O_N(\Lambda^{-N})
$$

for every $N$, since $(B^p_\Lambda)^{1/2}
=\mathcal H_ch(x/\Lambda)\mathcal H_c$ has the same strict
frequency margin. In addition,

$$
\|(B^p_\Lambda)^{1/2}P^p_\Lambda\|_{\rm HS}^2
    =\operatorname{Tr}(P^p_\Lambda B^p_\Lambda P^p_\Lambda)
    \leq\operatorname{Tr} A_\Lambda=O_c(\Lambda).
$$

The inequality follows from the diagonal kernel, since both
soft factors lie between zero and their corresponding hard
cutoffs. Hence
$\|(1-B_\Lambda)K^p_\Lambda\|_{\rm HS}=O_N(\Lambda^{-N})$
after relabelling $N$.

For every vector $f$ supported in $(0,\Lambda)$ the omitted
spectral gap gives


**Label: eq:high-projection-gap**

$$
\|(1-\Pi_{\Lambda,M})f\|_2^2
 \leq\delta_\Lambda^{-1}\langle f,(1-A_\Lambda)f\rangle
 =\delta_\Lambda^{-1}\|(1-B_\Lambda)f\|_2^2.
$$

Apply this to the columns of $K^p_\Lambda$ and sum. Thus


**Label: eq:high-soft-HS**

$$
\|(1-\Pi_{\Lambda,M})K^p_\Lambda\|_{\rm HS}
                                      =O_N(\Lambda^{-N})
$$

for every fixed $N$. Since $K^p_\Lambda$ is a contraction,

$$
\operatorname{rank}\Pi_{\Lambda,M}
 \geq\|\Pi_{\Lambda,M}K^p_\Lambda\|_{\rm HS}^2
 =\|K^p_\Lambda\|_{\rm HS}^2-o(1).
$$

Compress $K^p_\Lambda$ to $(0,a\Lambda)$. The time multiplier is
then the identity and its band multiplier is at least
$B_{a\Lambda}$, so this compression is at least $A_{a\Lambda}$.
For positive Hilbert--Schmidt operators, order implies order of
their squared traces: if $T=S+D$ with $S,D\geq0$, then
$\operatorname{Tr} T^2-\operatorname{Tr} S^2=2\operatorname{Tr}(SD)+\operatorname{Tr} D^2\geq0$.
It follows that

$$
\operatorname{rank}\Pi_{\Lambda,M}
 \geq\operatorname{Tr}(A_{a\Lambda}^2)-o(1)
 =\frac{2ca\Lambda}{\pi}+O_{c,a}(\log\Lambda).
$$

Here the last equality uses the trace and variance estimates in
Proposition [prop:hankel-selection-size].
On the other hand,

$$
\operatorname{rank}\Pi_{\Lambda,M}
       \leq\frac{\operatorname{Tr} A_\Lambda}{1-\delta_\Lambda}
       =\frac{2c\Lambda}{\pi}+o(\Lambda).
$$

Let $a$ increase to one after taking the lower limit. This proves
[eq:hankel-high-rank].

$\square$


#### Proposition — Interior approximation for the new cutoff


**Label: prop:hankel-high-interior**


For fixed $M>0$, the strict-margin and fixed-profile conclusions
of Proposition [prop:hankel-interior-approximation] remain
valid with $\Pi_{\Lambda,M}$ in place of $\Pi_\Lambda$:
for every $\sigma<1/2$ and every $N>0$,

$$
\|(1-\Pi_{\Lambda,M})P^p_\Lambda B^p_\Lambda P^p_\Lambda
                          \|_{L^2\to H_D^\sigma}
                                  =O_{c,p,M,\sigma,N}(\Lambda^{-N}).
$$

The projected two-profile repair of the principal mean and value
constraints is also valid. Imposing these constraints changes
the rank by at most two, so it preserves
[eq:hankel-high-rank].


**Proof.**

The only change in the raw approximation proof is that the
omitted spectral gap $1/2$ is replaced by $\delta_\Lambda$.
Equation [eq:high-projection-gap] therefore costs
$\Lambda^{M/2}$ in norm. Every strict-margin and fixed-profile
raw error has an arbitrarily large polynomial decay rate, so
this fixed loss is absorbed by choosing that rate larger.
The coarse $H_D^s$ bound remains $O(\Lambda^s)$, since the new
selected space is contained in the old one. The same interpolation
argument proves the stated graph estimate. The mean and value
of the projected repair profiles converge to their original
normalized values with every polynomial rate, by the same
Cauchy--Schwarz and ordinary trace estimates as before. Their
constraint matrix is consequently invertible for large $\Lambda$.

$\square$


#### Corollary — An abstract theta-tail criterion


**Label: cor:hankel-high-theta-tail**


Suppose a fixed theta multiplier $E$ obeys

$$
\|Ef\|_2\leq C\|f\|_{H_D^\sigma},\qquad 0\leq\sigma<1/2.
$$

Let $\Pi^0_{\Lambda,M}$ be either the full high-concentration
selection or its subspace satisfying the two principal
constraints. Suppose that a lower-tail operator $T_{\Lambda,g}$
has the exact identity

$$
T_{\Lambda,g}\psi
 =-V(g)1_{(-\infty,-\log\Lambda)}
                   E(1-P_\Lambda)W_{\Lambda,M}\psi
       \qquad(\psi\in\operatorname{Ran}\Pi^0_{\Lambda,M}),
$$

where $V(g)$ is bounded on the output $L^2$ space, uniformly in
$\Lambda$. If the theta Gram operator on the selected space
satisfies $\|G_\Lambda^{-1}\|=O(\Lambda^a)$ for some fixed
$a\geq0$, then


**Label: eq:high-normalized-tail**

$$
\|T_{\Lambda,g}\Pi^0_{\Lambda,M}G_\Lambda^{-1/2}\|_{\rm HS}^2
 \ll\Lambda^{a+1+2\sigma-M(1-\sigma/s)},
                 \qquad \sigma<s<1/2.
$$

In particular the normalized tail tends to zero whenever
$M(1-\sigma/s)>a+1+2\sigma$. With the crude exponent $a=2$,
it is enough to take $M>(3+2\sigma)/(1-\sigma/s)$.
For example, the choices

$$
\sigma=3/8,\qquad s=7/16,\qquad M=28,
$$

give an $O(\Lambda^{-1/4})$ bound in
[eq:high-normalized-tail] when $a=2$.


**Proof.**

The assumed identity and [eq:high-graph-tail] bound the
operator norm of $T_{\Lambda,g}$ on the selected space by
$C\Lambda^{\sigma-M(1-\sigma/s)/2}$. Its dimension is
$O(\Lambda)$. Multiply the squared operator bound by this
dimension and by $\|G_\Lambda^{-1}\|$.

$\square$


The corollary isolates the arithmetic inputs: a fixed exponent
$\sigma<1/2$, an exact band-tail identity, and a polynomial inverse
Gram bound. It makes no cancellation assumption for ordinary
Möbius sums. It proves no estimate for the fixed-threshold
$1/2$ selection, which is a different cutoff. That selection, and
every other fixed threshold in $(0,1)$, will be treated in
Theorem [nh:theorem].



## Source module: natural_hankel_proof.tex

**Check and destination.** All nine statements pass,
subject to the checked Hecke antecedents identified in external_dependencies.tsv.
The reciprocal-coefficient lemma uses a classical fixed-character zero-free
region. The row estimate preserves the exact (1-A) energy. Retain this entire
alternative fixed-threshold proof in the series; its trace conclusion overlaps
2612.00155, Theorems 1.2–1.3, after condition (M).


### Every fixed Hankel concentration threshold


**Label: nh:section**


Fix a primitive finite-order Hecke character $\chi$ of
$K=\mathbb Q(\sqrt{-3})$, and retain the normalization
$c=2\pi/\sqrt{3N\mathfrak f_\chi}$ and the corrected theta map
$E_\chi$ from Section [sec:hecke-arithmetic-attempt].
In positive variables, $E_\chi\psi(x)$ denotes
$(E_\chi\psi)(\log x)$.
Every fixed concentration threshold $0<\nu<1$ gives the same
all-zero trace limit as the deep selection. The estimate needed
for this assertion concerns exterior linear functionals in the
theta norm; it does not require a stronger bound for the whole
inverse Gram matrix.

On the raw space $L^2((0,\infty),du)$ write

$$
P=P_\Lambda=1_{(0,\Lambda)},\quad
 B=H_cPH_c,\quad A=PBP,\quad F=PH_cP,\quad
 \Pi=\mathbf1_{[\nu,1]}(A).
$$

Thus $A=F^2$. Inverses of $A$ and $F$ below act only on
$\operatorname{Ran}\Pi$. Let $\mathcal R_\Lambda^\circ$ be this
range in a nonprincipal sector, and let

$$
\mathcal R_\Lambda^\circ
 =\operatorname{Ran}\Pi\cap\ker I\cap\ker\operatorname{ev}_0
$$

in the principal sector. Denote its raw isometric inclusion by
$j_\Lambda$, and set

$$
G_\Lambda=(E_\chi j_\Lambda)^*E_\chi j_\Lambda,\qquad
 Z_\Lambda=E_\chi j_\Lambda G_\Lambda^{-1/2},\qquad
 Q_\Lambda=Z_\Lambda Z_\Lambda^*.
$$

The Gram matrix is positive definite by the Mellin identity.
The fixed-threshold versions of
Proposition [prop:hankel-raw-estimates] follow from its proof
with $2$ replaced by $\nu^{-1}$. In particular the selected
profiles belong to the theta graph domain, are smooth up to zero
before their sharp endpoint, and admit the band extension


**Label: nh:extension**

$$
W_\Lambda=H_cPF^{-1}\Pi=BA^{-1}\Pi,\qquad
 PW_\Lambda=\Pi,\qquad \|F^{-1}\Pi\|\leq\nu^{-1/2}.
$$

The rank also has the full leading asymptotic. Indeed

$$
|\operatorname{rank}\Pi-\operatorname{Tr} A|
 \leq\max\{\nu^{-1},(1-\nu)^{-1}\}\operatorname{Tr}(A-A^2)
 =O_{c,\nu}(\log(2+\Lambda)),
$$

by Proposition [prop:hankel-selection-size] and its variance proof.
Thus $\operatorname{rank}\Pi\sim2c\Lambda/\pi$.
All constants in this section may depend on the fixed character,
$c$, and $\nu$. Inner products are linear in their first argument.


### The two classical arithmetic estimates


#### Lemma — Fixed-character reciprocal coefficients


**Label: nh:mertens**


Put

$$
b_\chi(n)=\sum_{N\mathfrak a=n}
               \mu_K(\mathfrak a)\chi(\mathfrak a).
$$

There are constants $a_\chi,C_\chi>0$ such that


**Label: nh:mertens-bound**

$$
\left|\sum_{n\leq X}b_\chi(n)\right|
 \leq C_\chi X\exp\{-a_\chi\sqrt{\log(2+X)}\}
 \qquad(X\geq1).
$$


**Proof.**

Apply the classical region of
Thorner and Zaman (2019), Theorem 3.1, p. 1051 to a fixed abelian
class field through which $\chi$ factors. Its Dedekind zeta
function is the product of the associated primitive Hecke
functions. A zero of the chosen factor cannot be cancelled by
another factor away from the principal pole at one. The possible
exceptional zero is real, simple, and strictly less than one.
Since the character is fixed, decreasing a positive constant
excludes that one point. We obtain a zero-free region

$$
\sigma\geq1-\frac{a_0}{\log(3+|t|)}
 \quad(s=\sigma+it).
$$

Nonprincipal Hecke factors are nonzero at one. In the principal
case $1/L_K(s,1)$ is holomorphic and zero there.

We record the reciprocal bound needed on the contour. For
$|t|\geq2$, put $\ell=\log(3+|t|)$ and choose $a>0$ sufficiently
small compared with $a_0$. On the disk centered at
$1+2a/\ell+it$ with radius $4a/\ell$, the analytic branch of
$\log L_K(s,\chi)$ exists. Convexity in this shrinking strip,
obtained from the functional equation and the line
$1+1/\ell$, gives
$\log|L_K(s,\chi)|=O_\chi(\log\ell)$ from above.
At the center the Euler logarithm is bounded in modulus by
$\log\zeta_K(1+2a/\ell)=O_\chi(\log\ell)$.
Borel--Carathéodory on the concentric radius $3a/\ell$ disk,
and the Euler product further to the right, yield

$$
|L_K(\sigma+it,\chi)^{-1}|
       \ll_\chi(\log(3+|t|))^{C_\chi},
 \qquad 1-\frac a{\log(3+|t|)}\leq\sigma\leq2.
$$

Bounded heights follow by compactness and removability of the
principal reciprocal. The use of fixed constants here makes
no conductor-uniform assertion.

The quadratic-field ideal count gives $|b_\chi(n)|\leq d(n)$.
The divisor hyperbola argument gives, for $1\leq H\leq X$,

$$
\sum_{X<n\leq X+H}d(n)\ll H\log(2X)+\sqrt X.
$$

Indeed, in every factor pair at least one factor is at most
$\sqrt{2X}$; sum the bounds $H/a+1$ for the other factor.
The same estimate holds for an interval immediately to the left
of $X$.

Take $X$ to be a half-integer,
$\kappa=1+1/\log X$, and $2\leq T\leq\sqrt X$.
The truncated Perron error is bounded by

$$
\sum_{n\geq1}d(n)(X/n)^\kappa
       \min\{1,(T|\log(X/n)|)^{-1}\}.
$$

Outside $[X/2,2X]$, this is $O(X(\log X)^2/T)$.
Within that interval, first use the preceding short-interval
bound for $|n-X|\leq X/T$, then sum it over the doubled ranges
$2^jX/T<|n-X|\leq2^{j+1}X/T$.
Their total is $O(X(\log X)^2/T+\sqrt X)$. Hence

$$
\sum_{n\leq X}b_\chi(n)
 =\frac1{2\pi i}\int_{\kappa-iT}^{\kappa+iT}
          \frac{X^s}{sL_K(s,\chi)}\,ds
 +O_\chi\left(\frac{X(\log X)^2}{T}+\sqrt X\right).
$$

Move the contour to $\sigma_0=1-a/\log(3+T)$, decreasing $a$
once more if necessary. The whole rectangle is zero-free and
there are no residues. The vertical integral is

$$
O_\chi\left(
 X^{1-a/\log(3+T)}(\log(3+T))^{C_\chi+1}\right),
$$

and the horizontal integrals are
$O_\chi(X(\log(3+T))^{C_\chi}/T)$.
Set $T=\exp(b\sqrt{\log X})$ with a fixed $b>0$, and absorb
the logarithmic factors by decreasing the final positive
constant. This proves [nh:mertens-bound].
Replacing an arbitrary $X$ by $\lfloor X\rfloor+1/2$ preserves
the summatory function and changes the bound by a fixed factor.

$\square$


#### Lemma — Mean square of the ideal discrepancy


**Label: nh:mean-square**


For

$$
A_\chi(X)=\sum_{N\mathfrak a\leq X}\chi(\mathfrak a)
                        -\delta_\chi r_KX,
$$

one has


**Label: nh:mean-square-bound**

$$
\int_1^X|A_\chi(y)|^2\,dy\ll_\chi X^{3/2},
 \qquad
 \int_Y^\infty\frac{|A_\chi(y)|^2}{y^2}\,dy
                                      \ll_\chi Y^{-1/2}.
$$


**Proof.**

We apply the established theorem of
Chandrasekharan and Narasimhan (1964), Theorem 1, p. 62, equation (57).
Its setup on pp. 43--44 permits complex coefficient sequences.
In its notation put

$$
\varphi(s)=c^{-s}L_K(s,\chi),\qquad
 \psi(s)=\varepsilon_\chi c^{-s}L_K(s,\bar\chi),\qquad
 \Delta(s)=\Gamma(s),\qquad \delta=1.
$$

The functional equation is then
$\Delta(s)\varphi(s)=\Delta(1-s)\psi(1-s)$.
Thus its gamma parameter is $A=1$, and its two Dirichlet
scales are $\lambda_n=\mu_n=cn$. Absolute convergence and
the completed vertical-strip decay have the required form.
The only singularities are the usual finite set of poles.

Writing $a_\chi(n)=\sum_{N\mathfrak a=n}\chi(\mathfrak a)$,
we have $|a_\chi(n)|\leq d(n)$ and

$$
\sum_{n\leq X}|a_\chi(n)|^2
 \leq\sum_{n\leq X}d_4(n)\ll X\log^3(2X).
$$

Here $d(n)^2\leq d_4(n)$ follows at each prime from
$(j+1)^2\leq\binom{j+3}{3}$.
The dual coefficients obey the same estimate.
Choose the theorem's parameters $\beta=1$, $\beta'=3$.
Its first branch explicitly includes
$2\beta-\delta-1/A=0$; the resulting parameter is
$\omega_0=1/4$. It gives

$$
\int_1^X|E(y)|^2\,dy=C X^{3/2}+O(X\log^5X).
$$

Its residue convention gives
$E(y)=A_\chi(y/c)-L_K(0,\chi)$ away from the summation
jumps. The constant is bounded, and half weighting at the
discrete jumps changes no Lebesgue integral. Scaling back
and applying Cauchy--Schwarz proves the first assertion of
[nh:mean-square-bound]. Partial integration proves the
second assertion.

$\square$


### An exterior functional in the full theta norm


#### Lemma — Exterior row estimate


**Label: nh:row**


Let $q\in L^2((\Lambda,\infty),du)$ be extended by zero,
and put

$$
k_q=F^{-1}\Pi PH_cq.
$$

Then $\|k_q\|_2\leq\nu^{-1/2}\|q\|_2$. For
$0<u\leq\Lambda/2$,


**Label: nh:pointwise**

**Label: nh:derivative**

$$
\begin{aligned}

 |k_q(u)|&\leq C\|q\|_2(1+\Lambda u)^{-1/4},
       


\\
 |u k_q'(u)|&\leq C\|q\|_2(1+\Lambda u)^{1/4}.
       


\end{aligned}
$$


**Proof.**

Let $J_u(v)=1_{(0,\Lambda)}(v)J_0(2c\sqrt{uv})$.
Since $F^{-1}\Pi=FA^{-1}\Pi$, evaluation of the finite
Hankel transform, followed by Cauchy--Schwarz, gives

$$
|k_q(u)|^2
 \leq c^2\|q\|_2^2
       \langle J_u,A^{-2}\Pi(1-A)J_u\rangle
 \leq c^2\nu^{-2}\|q\|_2^2
       \langle J_u,(1-A)J_u\rangle.
$$

The use of $1-A$ is exact: $q$ is outside $P$ and
$P H_c(1-P)H_cP=P-A$.
Since $H_cPJ_u(v)=B_\Lambda(v,u)/c$,


**Label: nh:row-energy**

$$
|k_q(u)|^2\leq\nu^{-2}\|q\|_2^2
                 \int_\Lambda^\infty|B_\Lambda(v,u)|^2\,dv.
$$

Replacing $J_u$ by $u\partial_uJ_u$ gives the analogous
bound with $u\partial_uB_\Lambda(v,u)$.

The exact Lommel formula is

$$
B_\Lambda(v,u)=\frac{c\sqrt\Lambda}{v-u}
 \left[
 \sqrt v J_1(2c\sqrt{\Lambda v})J_0(2c\sqrt{\Lambda u})
 -\sqrt u J_1(2c\sqrt{\Lambda u})J_0(2c\sqrt{\Lambda v})
 \right].
$$

For $v>\Lambda$ and $u\leq\Lambda/2$, the denominator is
at least $v/2$. The standard bounds for $J_0,J_1$ give

$$
|B_\Lambda(v,u)|
 \leq C_c\Lambda^{1/4}v^{-3/4}(1+\Lambda u)^{-1/4}.
$$

Use

$$
u\partial_uJ_0(2c\sqrt{\Lambda u})
       =-c\sqrt{\Lambda u}\,J_1(2c\sqrt{\Lambda u}),\qquad
 u\partial_u\{\sqrt u J_1(2c\sqrt{\Lambda u})\}
       =c\sqrt\Lambda\,uJ_0(2c\sqrt{\Lambda u})
$$

to obtain

$$
|u\partial_uB_\Lambda(v,u)|
 \leq C_c\Lambda^{1/4}v^{-3/4}(1+\Lambda u)^{1/4}.
$$

The integral of $\Lambda^{1/2}v^{-3/2}$ over
$v>\Lambda$ is bounded. Substitution in
[nh:row-energy] proves both assertions.

$\square$


#### Proposition — Exterior functionals after Gram normalization


**Label: nh:functional**


For every $N>0$ and every $q$ supported in $(\Lambda,\infty)$,


**Label: nh:functional-bound**

$$
\sup_{0\ne\psi\in\mathcal R_\Lambda^\circ}
 \frac{|\langle W_\Lambda\psi,q\rangle|^2}
      {\|E_\chi\psi\|_2^2}
 \leq C_N\Lambda(\log\Lambda)^{-N}\|q\|_2^2.
$$

Equivalently, after relabelling $N$,


**Label: nh:normalized-extension**

$$
\|(1-P)W_\Lambda j_\Lambda G_\Lambda^{-1/2}\|
          \leq C_N\Lambda^{1/2}(\log\Lambda)^{-N}.
$$


**Proof.**

Put $k=k_q$ from Lemma [nh:row].
For $\psi\in\mathcal R_\Lambda^\circ$,
$\langle W_\Lambda\psi,q\rangle=\langle\psi,k\rangle$.
Write $b(\mathfrak a)=\mu_K(\mathfrak a)\chi(\mathfrak a)$.
Finite ideal inversion gives the exact pointwise identity

$$
\psi(u)=\sum_{N\mathfrak a\leq\Lambda/u}
       \frac{b(\mathfrak a)}{\sqrt{N\mathfrak a\,u}}
                    (E_\chi\psi)(N\mathfrak a\,u).
$$

In the principal case the imposed mean condition makes the
corrected theta map equal to the ordinary theta sum here.
Define, for $0<v<\Lambda$,


**Label: nh:dual-representative**

$$
\beta_k(v)=\sqrt v\sum_{\mathfrak a}
       \frac{\overline{b(\mathfrak a)}}{N\mathfrak a}
                                      k(v/N\mathfrak a),
$$

and set $\beta_k=0$ above $\Lambda$.
We will prove


**Label: nh:dual-bound**

$$
\|\beta_k\|_{L^2(d^\times v)}^2
       \leq C_N\Lambda(\log\Lambda)^{-N}\|q\|_2^2.
$$


Separate the ideal of norm one. Its term is $\sqrt v\,k(v)$
and has squared $L^2(d^\times v)$ norm $\|k\|_2^2$.
For every remaining ideal, $v/N\mathfrak a\leq\Lambda/2$,
so [nh:pointwise]--[nh:derivative] apply.
Put $X=\Lambda v$. For large $X$ split the remaining sum at
$Y=X/(\log X)^D$, with $D$ a fixed number to be chosen.
The absolute ideal count is $O(y)$, and hence

$$
\sum_{2\leq N\mathfrak a\leq Y}
     \frac{|k(v/N\mathfrak a)|}{N\mathfrak a}
 \ll\|q\|_2 X^{-1/4}Y^{1/4}
 =\|q\|_2(\log X)^{-D/4}.
$$

For the other terms apply Lemma [nh:mertens] and Abel
summation to $w(y)=y^{-1}k(v/y)$. Its derivative satisfies

$$
|w'(y)|\leq C\|q\|_2y^{-2}(1+X/y)^{1/4}.
$$

The integral contribution is therefore bounded by

$$
C\|q\|_2\int_Y^\infty
 e^{-a_\chi\sqrt{\log(2+y)}}(1+X/y)^{1/4}\frac{dy}{y},
$$

with a smaller boundary term. Since $X/Y=(\log X)^D$,
this is smaller than every fixed power of $(\log X)^{-1}$.
For bounded $X$, the same Abel argument gives $O(\|q\|_2)$.
Consequently the part of [nh:dual-representative]
from ideals of norm at least two obeys

$$
|\beta_{k,\geq2}(v)|
 \leq C_N\|q\|_2\sqrt v\,
               [\log(2+\Lambda v)]^{-N}.
$$

Integrate its square against $dv/v$. The part
$v\leq\sqrt\Lambda$ is $O(\sqrt\Lambda\|q\|_2^2)$;
on the rest, $\log(2+\Lambda v)\asymp\log\Lambda$.
Adding the norm-one term and relabelling $N$ proves
[nh:dual-bound].

We justify the dual identity without an exchange of
conditionally convergent sums. First integrate
$\langle\psi,k\rangle$ only over $u\geq\epsilon$.
Finite inversion and the substitution $v=N\mathfrak a\,u$
then give

$$
\int_\epsilon^\Lambda\psi(u)\overline{k(u)}\,du
 =\int_0^\Lambda E_\chi\psi(v)\,
       \overline{\sqrt v
          \sum_{N\mathfrak a\leq v/\epsilon}
          \frac{\overline{b(\mathfrak a)}}{N\mathfrak a}
                         k(v/N\mathfrak a)}\,\frac{dv}{v}.
$$

The sum is finite. For fixed $\Lambda$, the truncated dual
functions converge to $\beta_k$ in $L^2(d^\times v)$.
Indeed, on $v\geq\delta>0$, Abel summation and
[nh:mertens-bound] make the reciprocal-coefficient
tail tend uniformly to zero. On $v<\delta$, smoothness of
$k$ at zero and the same Abel estimate give a uniform
$O_\Lambda(\sqrt v)$ bound. Its squared integral tends to
zero with $\delta$. The raw left side converges by
Cauchy--Schwarz. We have proved

$$
\langle\psi,k\rangle_{L^2(du)}
       =\langle E_\chi\psi,\beta_k\rangle_{L^2(d^\times v)}.
$$

The estimate [nh:functional-bound] now follows from
[nh:dual-bound]. Duality gives
[nh:normalized-extension].

$\square$


### The full smoothed theta tail


#### Lemma — A raw Hilbert--Schmidt kernel


**Label: nh:raw-tail**


Let $L=\log\Lambda$ and $g\in C_c^\infty(\mathbb R)$.
The operator

$$
T_{\Lambda,g}=V(g)1_{t<-L}E_\chi(1-P)
$$

extends from the raw graph core to a Hilbert--Schmidt operator,
and


**Label: nh:raw-tail-bound**

$$
\|T_{\Lambda,g}\|_{\mathrm{HS}}
             \leq C_\chi\Lambda^{-1/2}
                             (\|g\|_2+\|g'\|_2).
$$

The same estimate holds for $g\in L^1(\mathbb R)\cap H^1(\mathbb R)$.


**Proof.**

Use output coordinate $r=t+L$. For $u>\Lambda$, the raw
kernel is the Stieltjes integral

$$
K_g(r,u)=u^{-1/2}\int_{\Lambda u}^\infty
        y^{-1/2}g(r+\log(y/(\Lambda u)))\,dA_\chi(y).
$$

For compact smooth $g$, the original sum is finite at each
fixed $(r,u)$. The principal density subtraction gives exactly
the discrepancy $A_\chi$ in this formula.
Integration by parts gives an endpoint

$$
-\Lambda^{-1/2}u^{-1}A_\chi(\Lambda u)g(r)
$$

and an integral term

$$
-\Lambda^{-1/2}u^{-1}
       \int_1^\infty A_\chi(\Lambda u z)z^{-3/2}
                    (g'-g/2)(r+\log z)\,dz.
$$

By Lemma [nh:mean-square], the squared norm of the
endpoint is

$$
\|g\|_2^2\int_{\Lambda^2}^\infty
                  |A_\chi(y)|^2y^{-2}\,dy
                       \ll_\chi\Lambda^{-1}\|g\|_2^2.
$$

Minkowski's inequality bounds the norm of the integral term by

$$
\|g'-g/2\|_2
 \int_1^\infty z^{-3/2}
 \left(z\int_{z\Lambda^2}^\infty
                       |A_\chi(y)|^2y^{-2}\,dy\right)^{1/2}dz
 \ll_\chi\Lambda^{-1/2}\|g'-g/2\|_2
                         \int_1^\infty z^{-5/4}dz.
$$

This proves [nh:raw-tail-bound].
The raw-kernel extension agrees with the theta graph
operator by approximation in $H_D^{3/8}$ on the exterior
half-line and the graph bound [eq:hecke-graph].
Approximation of $g$ in $L^1\cap H^1$ gives the last assertion.
The $L^1$ condition ensures that convolution is bounded on
theta space; no such assertion is needed for an arbitrary
$H^1$ function.

$\square$


#### Proposition — Smoothed leakage at a fixed threshold


**Label: nh:leakage**


For every $N>0$ and every
$g\in C_c^\infty(\mathbb R)+\mathbb C\,(\tfrac12e^{-|t|})$,


**Label: nh:leakage-bound**

$$
\|V(g)(1-S_L)Z_\Lambda\|_{\mathrm{HS}}
                         \ll_{N,g}L^{-N}.
$$


**Proof.**

The upper theta tail of a selected raw profile is zero.
In the principal case this uses $I\psi=0$.
By [nh:extension], $H_cW_\Lambda\psi=F^{-1}\psi$
is supported in $(0,\Lambda)$; in the principal case

$$
I(H_cW_\Lambda\psi)=W_\Lambda\psi(0)/c=\psi(0)/c=0.
$$

The graph-domain Poisson identity
$E_\chi H_c=\varepsilon_\chi J E_{\bar\chi}$ therefore
makes the lower theta tail of $W_\Lambda\psi$ zero.
Consequently

$$
V(g)1_{t<-L}E_\chi\psi
       =-T_{\Lambda,g}(1-P)W_\Lambda\psi.
$$

Apply the Hilbert--Schmidt bound [nh:raw-tail-bound]
and the operator bound [nh:normalized-extension].
Their factors $\Lambda^{-1/2}$ and $\Lambda^{1/2}$ cancel.
The stated Green kernel belongs to $L^1\cap H^1$,
so Lemma [nh:raw-tail] covers it as well.

$\square$


### All zero jets and the trace limit


#### Proposition — Fixed zero packets


**Label: nh:zero-packets**


Let $\mathcal V_{\mathcal F,L}$ be the truncated
exponential-polynomial space associated with a fixed finite
packet $\mathcal F$ of nontrivial zeros of $L_K(s,\chi)$,
including their full multiplicities. Then, for every $N>0$,


**Label: nh:zero-packet-bound**

$$
\|Q_\Lambda P_{\mathcal V_{\mathcal F,L}}\|_{\mathrm{HS}}^2
                                  \ll_{\mathcal F,N}L^{-N}.
$$


**Proof.**

Fix $\rho=\beta+i\gamma$ in the packet and $0\leq j<m_\rho$.
The lower Mellin-tail kernel is

$$
H_{\rho,j,\Lambda}(u)=
 \left.(\partial_s+L)^j\left[
 u^{s-1}\left(L_K(s,\chi)
       -\sum_{N\mathfrak a\leq\Lambda u}
                   \chi(\mathfrak a)(N\mathfrak a)^{-s}\right)
 +\delta_\chi\frac{r_K\Lambda^{1-s}}{1-s}
 \right]\right|_{s=\rho}.
$$

Proposition [prop:hecke-improper-mellin] justifies its
improper integral and all fixed derivatives. The kernel is in
raw $L^2$: below $\Lambda^{-1}$ its $L$-terms vanish at the
zero and its jets; above that point the endpoint discrepancy
and the Riesz estimate give the bounds used in
Proposition [prop:hecke-deep-zero-jets].

We improve its exterior norm using
Lemma [nh:mean-square]. At $j=0$,

$$
H_{\rho,0,\Lambda}(u)
 =-\Lambda^{-\rho}u^{-1}A_\chi(\Lambda u)
 +\rho u^{\rho-1}\int_{\Lambda u}^\infty
                             A_\chi(y)y^{-\rho-1}\,dy.
$$

The first term has squared exterior norm

$$
\Lambda^{1-2\beta}\int_{\Lambda^2}^\infty
                         |A_\chi(y)|^2y^{-2}\,dy
                                      \ll\Lambda^{-2\beta}.
$$

For the integral use [eq:hecke-riesz]. One integration
by parts, valid for every fixed $\beta>0$, gives

$$
\int_X^\infty A_\chi(y)y^{-\rho-1}\,dy
 =-\frac{\delta_\chi}{6\rho}X^{-\rho}
                         +O_{\chi,\rho}(X^{-\beta-1/4}).
$$

After multiplication by $\rho u^{\rho-1}$, the principal
term has squared exterior norm $O(\Lambda^{-2\beta-1})$.
The remainder has squared norm

$$
O\left(\Lambda^{-2\beta-1/2}
                      \int_\Lambda^\infty u^{-5/2}\,du\right)
                         =O(\Lambda^{-2\beta-2}).
$$

For $j\geq1$, the operator $(\partial_s+L)^j$ kills the
endpoint factor $\Lambda^{-s}$ and the principal constant
term. Substitute $y=(\Lambda u)z$ in the Riesz remainder;
the remaining derivatives introduce only fixed powers of
$\log z$, integrable since $\beta+1/4>0$. In particular


**Label: nh:zero-tail-norm**

$$
\|1_{u>\Lambda}H_{\rho,j,\Lambda}\|_2^2
                                  \ll_{\rho,j}\Lambda^{-2\beta}.
$$


These kernels annihilate the fixed Hankel band, with value
zero at the origin in the principal case. Indeed, first use
inverse Hankel transforms of smooth compact band profiles;
Poisson makes their lower theta tail zero, and the disk
superposition proof of the improper Mellin formula applies
to these rapidly decreasing profiles. Such vectors are dense
in the band space. Evaluation at zero is continuous on that
space, so the principal value condition can be preserved.
The raw $L^2$ kernel extends the annihilation by continuity.
In particular its pairing with $W_\Lambda\psi$ is zero.
Its pairing with $\psi$ is therefore the negative of its
exterior pairing with $(1-P)W_\Lambda\psi$.

Apply Proposition [nh:functional] with
$q=1_{u>\Lambda}H_{\rho,j,\Lambda}$, taking conjugates
according to the Mellin pairing. The squared theta-dual norm
of the lower Mellin jet is

$$
O_{\rho,j,N}\bigl(\Lambda^{1-2\beta}L^{-N}\bigr).
$$

The full Mellin jet vanishes at $\rho$, and the upper theta
tail is zero. Thus the same functional, with opposite sign,
is its window integral.

Put $\alpha=\beta-1/2$. For $\alpha<0$, use
$1_{[-L,L]}e^{(\alpha-i\gamma)(t+L)}(t+L)^j$.
The additional squared factor $\Lambda^{2\beta-1}$
cancels the displayed power. For $\alpha>0$, use the
right-endpoint normalization
$1_{[-L,L]}e^{(\alpha-i\gamma)(t-L)}(t-L)^j$.
Expand $(t-L)^j=((t+L)-2L)^j$; the additional factor is
$\Lambda^{1-2\beta}$, giving
$\Lambda^{2-4\beta}L^{O(j)-N}$.
On the central line, normalized polynomial jets introduce
only powers of $L$.
The finite endpoint Gram matrices have nonsingular limits;
opposite endpoints decouple, and the central polynomial blocks
have their nonsingular limiting Gram matrices.
Since $N$ is arbitrary, these fixed changes of basis prove
[nh:zero-packet-bound].

$\square$


#### Proposition — Transfer to the uncompressed trace


**Label: nh:trace-transfer**


For every $h\in C_c^\infty(\mathbb R)$,

$$
\operatorname{Tr}((Q_\Lambda-S_LQ_\Lambda S_L)V(h))\longrightarrow0.
$$


**Proof.**

Let $\kappa(t)=\tfrac12e^{-|t|}$ and
$b=(1-\partial_t^2)h$. Then $h=b*\kappa$.
The isometry of $Z_\Lambda$ gives, for $g\in L^2$,

$$
\|V(g)S_LZ_\Lambda\|_{\mathrm{HS}}
 \leq\|V(g)S_L\|_{\mathrm{HS}}
                         =\sqrt{2L}\,\|g\|_2.
$$

For $g$ in the class of Proposition [nh:leakage],
the same bound for $V(g)Z_\Lambda$ has an additional
$O_N(L^{-N})$ term.
Write $P_o=1-S_L$ and $b^*(t)=\overline{b(-t)}$.
Cyclicity of the finite-rank trace and
$Q-S_LQS_L=P_oQ+S_LQP_o$ give

$$
\begin{aligned}

 |\operatorname{Tr}((Q-S_LQS_L)V(h))|
 &\leq\|V(b^*)Z_\Lambda\|_{\mathrm{HS}}\,
                  \|V(\kappa)P_oZ_\Lambda\|_{\mathrm{HS}}\\
 &\quad+\|V(b^*)P_oZ_\Lambda\|_{\mathrm{HS}}\,
                  \|V(\kappa)S_LZ_\Lambda\|_{\mathrm{HS}}\\
 &\ll_{N,h}L^{1/2-N}+L^{-2N}.

\end{aligned}
$$

Here the two trace pairings are respectively
$Z_\Lambda^*V(b)V(\kappa)P_oZ_\Lambda$ and
$Z_\Lambda^*P_oV(b)V(\kappa)S_LZ_\Lambda$.
This proves the assertion without a square-root rank loss.

$\square$


#### Theorem — The fixed-threshold Hecke trace formula


**Label: nh:theorem**


For every fixed $0<\nu<1$, the compressed defect measures
associated with $\Pi=\mathbf1_{[\nu,1]}(A_\Lambda)$ converge
on all Schwartz frequency tests to the all-zero harmonic
measure $\mathfrak b_\chi$, with full zero multiplicities.
For every $h\in C_c^\infty(\mathbb R)$,


**Label: nh:trace-limit**

$$
2\log\Lambda\,h(0)-\operatorname{Tr}(Q_\Lambda V(h))
                              \longrightarrow\mathfrak B_\chi(h).
$$

The natural threshold $\nu=1/2$ is included.
In the principal full completion, the same rank-two polar
correction as in Proposition [prop:hecke-principal-graph]
must be added. No hypothesis on the positions or
multiplicities of the nontrivial zeros is used.


**Proof.**

For a fixed finite zero packet put
$P_V=P_{\mathcal V_{\mathcal F,L}}$ and
$D_\Lambda=S_L-S_LQ_\Lambda S_L$.
Then $0\leq D_\Lambda\leq1$, $P_V\leq S_L$, and

$$
\|(1-D_\Lambda^{1/2})P_V\|_{\mathrm{HS}}^2
 \leq\operatorname{Tr}(P_V(1-D_\Lambda)P_V)
                    =\|Q_\Lambda P_V\|_{\mathrm{HS}}^2=o(1)
$$

by Proposition [nh:zero-packets].
For any nonnegative compactly supported continuous frequency test $\varphi$,

$$
\operatorname{Tr}(D_\Lambda C_\varphi)
 =\|D_\Lambda^{1/2}C_\varphi^{1/2}\|_{\mathrm{HS}}^2
 \geq\|P_VD_\Lambda^{1/2}C_\varphi^{1/2}\|_{\mathrm{HS}}^2
 =\operatorname{Tr}(P_VC_\varphi)+o(1).
$$

Theorem [thm:finite-packet] identifies the last limit
with the harmonic measure of that packet. Increase the finite
packet and use positivity and the zero-count summability to
obtain the all-zero lower bound.

For large $\Lambda$, the deep raw selected space is contained
in the present fixed-threshold space, also after the principal
constraints. Their theta-image projections are therefore
nested, and

$$
0\leq D_\Lambda^{(\nu)}\leq D_\Lambda^{\mathrm{deep}}.
$$

Theorem [thm:hi-local-limit] gives the matching compact
frequency upper bound. The uniform polynomial mass estimate
of Theorem [thm:hi-uniform-mass] passes through the same
order inequality. Equality of the compact limits, polarization,
and this uniform mass bound give convergence on every Schwartz
frequency test.
The compressed trace identity and
Proposition [nh:trace-transfer] prove
[nh:trace-limit].

Finally take the two raw principal coordinate-repair vectors
already used for the deep cutoff in
Proposition [prop:hecke-principal-graph].
They also belong to the present raw selected space. Let
$Y_\Lambda:\mathbb C^2\to L^2$ be their normalized theta
columns. The two graph maps are

$$
X_\Lambda^{\mathrm{deep}}
       =(1-Q_\Lambda^{\mathrm{deep}})Y_\Lambda,\qquad
 X_\Lambda^{(\nu)}=(1-Q_\Lambda^{(\nu)})Y_\Lambda.
$$

Nesting gives
$\|X_\Lambda^{(\nu)}\|\leq
\|X_\Lambda^{\mathrm{deep}}\|\to0$.
The rank-two graph-projection formula consequently gives
trace-norm convergence of the full-principal correction to
the vertical $\mathbb C^2$ projection. Its integrated trace is

$$
\int_{\mathbb R}h(t)(e^{-t/2}+e^{t/2})\,dt
$$

in the stated principal coordinate normalization. This proves
the full-sector assertion.

$\square$



## Source module: holomorphic_newform_cutoff.tex

**Check and destination.** All thirteen
statements pass. The primary-source scope checks include weight one in the
Weyl bound, bad-prime coefficients, the exact GL(2) zero-free region and the
odd-Artin modularity theorem. The weighted tent and the L_f(0) residue were
checked separately. The Hecke reviewer checked the abstract endpoint-local and
height-uniform prerequisites. Retain the explicit newform proof and all its
quantitative statements; the trace-limit portion agrees with the sharp-edge
specialization of 2612.00155.


### Cutoffs for primitive holomorphic newforms


**Label: hnew:section**


The angular Fourier transform gives the corresponding cutoff for every
fixed primitive holomorphic cuspidal newform.  Weight one then gives
a cutoff for every odd irreducible two-dimensional Artin representation
over $\mathbb Q$ through the classical modularity theorem.

Fix a normalized primitive holomorphic cuspidal newform
$f\in S_k(\Gamma_0(N),\xi)$, where $k\ge1$ is an integer,
$N\ge1$, and $\xi$ is the nebentypus, extended by zero at integers
not coprime to $N$.  Write

$$
f(z)=\sum_{n\ge1}\lambda_f(n)n^{(k-1)/2}e^{2\pi inz},
 \qquad \lambda_f(1)=1,\qquad
 a=\frac{k-1}{2},\quad \nu=k-1,\quad c=\frac{2\pi}{\sqrt N}.
$$

The coefficients may be complex.  Denote by $\bar f$ the primitive
dual form, with $\lambda_{\bar f}(n)=\overline{\lambda_f(n)}$,
the same weight and level, and nebentypus $\bar\xi$.
All constants below may depend on the fixed form and, where applicable,
the fixed concentration threshold; no uniformity
in its weight, level, or nebentypus is asserted.  Put


**Label: hnew:completed**

$$
L_f(s)=\sum_{n\ge1}\lambda_f(n)n^{-s},\qquad
 \Lambda_f(s)=c^{-s}\Gamma(s+a)L_f(s).
$$

Both $L_f$ and the completed function are entire, and

$$
\Lambda_f(s)=\varepsilon_f\Lambda_{\bar f}(1-s),\qquad
 |\varepsilon_f|=1,\qquad
 \varepsilon_{\bar f}=\overline{\varepsilon_f}.
$$

The standard completed normalization
$N^{s/2}\Gamma_{\mathbb C}(s+a)L_f(s)$ differs from
$\Lambda_f(s)$ by the constant $2(2\pi)^{-a}$, which cancels
from the functional equation; see
Booker et al. (2019), pp. 1--3 of the author preprint.

On the raw space $\mathcal H=L^2((0,\infty),du)$ define

$$
(\mathcal H_{c,\nu}\psi)(v)
   =c\int_0^\infty J_\nu(2c\sqrt{uv})\psi(u)\,du,\qquad
 (U\psi)(t)=e^{t/2}\psi(e^t),\qquad H_D^s=U^{-1}H^s(\mathbb R).
$$

The transform is a unitary involution, as verified below.
Set

$$
P_\Lambda=1_{(0,\Lambda)},\quad
 B_\Lambda=\mathcal H_{c,\nu}P_\Lambda\mathcal H_{c,\nu},\quad
 A_\Lambda=P_\Lambda B_\Lambda P_\Lambda,\quad L=\log\Lambda.
$$

For a fixed $0<\vartheta<1$ and for the auxiliary deep cutoff put


**Label: hnew:selections**

$$
\Pi_\Lambda^{(\vartheta)}=1_{[\vartheta,1]}(A_\Lambda),
 \qquad
 \Pi_\Lambda^{\mathrm d}=1_{[1-\Lambda^{-56},1]}(A_\Lambda).
$$

Define the theta operator first on smooth compact profiles by


**Label: hnew:theta**

$$
(E_f\psi)(t)=e^{t/2}\sum_{n\ge1}\lambda_f(n)\psi(ne^t).
$$

Its closed multiplier realization on the graph domain used below is
$\widehat{E_f\psi}(\tau)=L_f(1/2+i\tau)\widehat{U\psi}(\tau)$.
Here $\widehat g(\tau)=\int_{\mathbb R}g(t)e^{i\tau t}dt$,
with Plancherel measure $d\tau/(2\pi)$.

For either selection let $j_\Lambda:\mathbb C^{r_\Lambda}\to\mathcal H$
be any raw orthonormal column onto its range.  The full image Gram
matrix, orthonormal theta column, and image projection are


**Label: hnew:gram-definition**

$$
G_\Lambda=(E_fj_\Lambda)^*E_fj_\Lambda,\qquad
 Z_\Lambda=E_fj_\Lambda G_\Lambda^{-1/2},\qquad
 Q_\Lambda=Z_\Lambda Z_\Lambda^*.
$$

Their existence and independence of the raw basis follow from the
Gram bound below.  There is no principal sector or polar-coordinate
completion, including when $k=1$ and $\nu=0$.
In particular neither $\psi(0)=0$ nor $\int\psi=0$ is imposed.
Put $S_L=1_{[-L,L]}$ and
$D_\Lambda=S_L-S_LQ_\Lambda S_L$.  For an orthonormal image basis
$z_1,\ldots,z_{r_\Lambda}$ define the positive measure


**Label: hnew:measure**

$$
d\mu_\Lambda(\tau)=
 \left(2L-\sum_i|\widehat{S_Lz_i}(\tau)|^2\right)\frac{d\tau}{2\pi}.
$$

Its positivity is Bessel's inequality.

For a nontrivial zero $\rho=\beta+i\gamma$ of $L_f$, with its
analytic multiplicity $m_\rho$, let $\mu_\rho$ be the Cauchy
probability measure

$$
d\mu_\rho(\tau)=
 \frac{|\beta-1/2|\,d\tau}
 {\pi((\tau-\gamma)^2+|\beta-1/2|^2)}
 \quad(\beta\ne1/2),\qquad
 \mu_\rho=\delta_\gamma\quad(\beta=1/2).
$$

Write $\mathfrak b_f=\sum_\rho m_\rho\mu_\rho$ and
$\mathfrak B_f(h)=\int H(i\tau)d\mathfrak b_f(\tau)$, where
$H(z)=\int_{\mathbb R}h(t)e^{zt}dt$.


#### Theorem — The holomorphic newform cutoff


**Label: hnew:theorem**


For every fixed primitive form $f$ as above and every fixed
$0<\vartheta<1$, the full-Gram cutoff
$Q_\Lambda^{(\vartheta)}$ has the following properties.


-  Its raw selected rank is
$4\Lambda/\sqrt N+O_{f,\vartheta}(\log(2+\Lambda))$, and
$G_\Lambda^{-1}=O_{f,\vartheta}(\Lambda^2\log^2(2+\Lambda))$.

-  The measures [hnew:measure] converge to $\mathfrak b_f$
against every Schwartz frequency test.  For some fixed $C_{f,\vartheta},A_f>0$,

$$
\mu_\Lambda([T,T+1])\le C_{f,\vartheta}(2+|T|)^{A_f}
       \qquad(\Lambda\ge2,\ T\in\mathbb R).
$$


-  If $(V(h)g)(t)=\int_{\mathbb R}h(r)g(t-r)dr$, then for
every $h\in C_c^\infty(\mathbb R)$,


**Label: hnew:trace-theorem**

$$
2\log\Lambda\,h(0)-\operatorname{Tr}(Q_\Lambda V(h))
             \longrightarrow\mathfrak B_f(h).
$$


The measure and trace assertions also hold for the deep selection
in [hnew:selections].  No hypothesis on the positions,
multiplicities, or separation of the nontrivial zeros is imposed.
If $L_f$ is zero free in $\Re s>\sigma_*$, with
$1/2\le\sigma_*<1$ and $\delta=\sigma_*-1/2$, then

$$
|\mathfrak B_f(h)-\mathfrak W_f(h)|
 \le2\delta\mathcal N_\delta(h)
           \sum_\rho\frac{m_\rho}{1+\gamma^2},\qquad
 \mathfrak W_f(h)=\sum_\rho m_\rho H(\rho-1/2),
$$

where

$$
\mathcal N_\delta(h)=|h(0)|+
 \int_{\mathbb R}e^{\delta|t|}
 \bigl(|t||h''(t)|+2|h'(t)|+(1+\delta^2)|t||h(t)|\bigr)dt.
$$


The leading term is $2\log\Lambda$, despite the degree two
$L$-function and rank $4\Lambda/\sqrt N+O(\log\Lambda)$: the logarithmic
window has length $2\log\Lambda$ and one scalar theta channel.
There are no terms $H(1/2)$ or $H(-1/2)$.
We prove the theorem after establishing the required inputs.


### The angular transform and its sharp cutoff estimates


#### Lemma — Normalization and domain


**Label: hnew:transform**


The transform $\mathcal H_{c,\nu}$ is a unitary involution.  With
$\mathcal M\psi(s)=\int_0^\infty\psi(u)u^{s-1}du$, one has


**Label: hnew:mellin-hankel**

$$
\mathcal M(\mathcal H_{c,\nu}\psi)(s)
  =g_{c,\nu}(s)\mathcal M\psi(1-s),\qquad
 g_{c,\nu}(s)=c^{1-2s}
      \frac{\Gamma(s+a)}{\Gamma(1-s+a)}.
$$

Consequently


**Label: hnew:poisson**

$$
E_f\mathcal H_{c,\nu}=\varepsilon_f J E_{\bar f},\qquad
 (Jg)(t)=g(-t).
$$

The transform reverses raw dilations and preserves every $H_D^s$.
Its smooth angular core consists of profiles $u^ab(u)$ near zero,
with $b$ smooth, and with Schwartz decay at infinity.


**Proof.**

The lift $\psi(u)\mapsto e^{i\nu\theta}\psi(r^2)$ has norm
$\sqrt\pi$ times the raw norm and identifies the raw space with
the angular-frequency-$\nu$ subspace of $L^2(\mathbb R^2)$.
Euclidean Fourier transformation preserves that subspace.  Removing
its constant phase $(-i)^\nu$ and making the fixed radial rescaling
gives $\mathcal H_{c,\nu}$ and proves unitarity and involutivity.
On a convergence strip, substitute $z=2c\sqrt{uv}$ and use

$$
\int_0^\infty z^{2s-1}J_\nu(z)\,dz
     =2^{2s-1}\frac{\Gamma(s+\nu/2)}{\Gamma(1-s+\nu/2)}
$$

to obtain [hnew:mellin-hankel].  Continuation and the unitary
Mellin realization give it on the critical line.
Equation [hnew:completed] gives
$L_f(s)g_{c,\nu}(s)=\varepsilon_fL_{\bar f}(1-s)$.
Mellin inversion proves [hnew:poisson] on the angular core:
its Mellin transforms decrease rapidly on closed strips to the
right of $-a$, permitting a contour shift from $\Re s>1$ to
the critical line.  A shift slightly to the left also proves
square integrability at the lower end.  The graph bound in
Lemma [hnew:arithmetic] extends the identity to the domains used.
Finally, for $(D_r\psi)(u)=r^{-1/2}\psi(u/r)$, substitution gives
$\mathcal H_{c,\nu}D_r=D_{1/r}\mathcal H_{c,\nu}$.
The dilation generator is therefore reversed, proving the Sobolev
assertion.  Smoothness of the angular lift at the origin gives
the stated form of its core.

$\square$


#### Proposition — Fixed-order geometric estimates


**Label: hnew:geometry**


For fixed $\nu$ and $c$,


**Label: hnew:trace**

**Label: hnew:variance**

$$
\begin{aligned}

 \operatorname{Tr}A_\Lambda
    &=\frac{2c\Lambda}{\pi}+O_{c,\nu}(\log(2+\Lambda)),


\\
 \operatorname{Tr}(A_\Lambda-A_\Lambda^2)
    &=O_{c,\nu}(\log(2+\Lambda)).


\end{aligned}
$$

Every fixed-threshold selected vector has a band extension

$$
W_\Lambda\psi
 =B_\Lambda A_\Lambda^{-1}\psi
 =\mathcal H_{c,\nu}P_\Lambda F_\Lambda^{-1}\psi,\qquad
 F_\Lambda=P_\Lambda\mathcal H_{c,\nu}P_\Lambda,
$$

such that $P_\Lambda W_\Lambda\psi=\psi$ and
$\|W_\Lambda\|\le\vartheta^{-1/2}$.  For some fixed $d>0$,


**Label: hnew:raw-mass-graph**

$$
\int_{d/\Lambda}^\Lambda|\psi(u)|^2du
   \ge\tfrac12\|\psi\|_2^2,\qquad
 \|\psi\|_{H_D^s}\le C_s\Lambda^s\|\psi\|_2
       \quad(0<s<1/2).
$$

For a smooth strict-margin $p$, equal to one near zero and supported
in $[0,b]$, $b<1$, write
$M_\Lambda=p(u/\Lambda)$,
$B_\Lambda^p=\mathcal H_{c,\nu}M_\Lambda\mathcal H_{c,\nu}$, and
$K_\Lambda^p=M_\Lambda B_\Lambda^pM_\Lambda$.  For either selection,
every $0\le\sigma<1/2$, and every $R$,


**Label: hnew:interior**

$$
\|(1-\Pi_\Lambda)K_\Lambda^p\|_{L^2\to H_D^\sigma}
                  =O_{p,\sigma,R}(\Lambda^{-R}).
$$

For the deep selection and $0\le\sigma<s<1/2$,


**Label: hnew:deep-raw-tail**

$$
\|(1-P_\Lambda)W_\Lambda\psi\|_{H_D^\sigma}
 \le C\Lambda^{\sigma-28(1-\sigma/s)}\|\psi\|_2.
$$


**Proof.**

The change $r=2c\sqrt{\Lambda u}$ identifies the band kernel with

$$
K_\nu(r,s)=\sqrt{rs}\int_0^1vJ_\nu(rv)J_\nu(sv)dv.
$$

Lommel's identity and its diagonal limit give

$$
K_\nu(r,s)=\frac{\sqrt{rs}
 [sJ_{\nu+1}(s)J_\nu(r)-rJ_{\nu+1}(r)J_\nu(s)]}{s^2-r^2},
 \quad
 K_\nu(r,r)=\frac r2[J_\nu(r)^2-J_{\nu-1}(r)J_{\nu+1}(r)].
$$

The fixed-order asymptotic gives $K_\nu(r,r)=\pi^{-1}+O(r^{-1})$
for $r\ge1$.  The series at zero gives $K_\nu(r,r)=O(r^{2\nu+1})$.
The off-diagonal formula and Cauchy--Schwarz imply

$$
|K_\nu(r,s)|\le C\min(1,|r-s|^{-1})\quad(r,s\ge1),\qquad
 |K_\nu(r,s)|\le Cr^{\nu+1/2}s^{-1}\quad(r<1,\ s\ge2).
$$

Integrating the diagonal to $Z=2c\Lambda$ proves [hnew:trace].
Integrating $|K_\nu(r,s)|^2$ over $r<Z<s$ proves
[hnew:variance]; the large-variable integral is
$O(\int_0^Z(1+Z-r)^{-1}dr)$.
The scalar inequality
$|1_{x\ge\vartheta}-x|\le C_\vartheta x(1-x)$ proves the
fixed-threshold rank assertion.

Since $F_\Lambda^2=A_\Lambda$ and $F_\Lambda$ commutes with its
spectral selections, the two displayed formulas for $W_\Lambda$
agree.  Moreover
$\|W_\Lambda\psi\|_2^2=\langle\psi,A_\Lambda^{-1}\psi\rangle$.
For a band vector $w$, Cauchy--Schwarz in the Hankel integral gives
$|w(u)|\le C\sqrt\Lambda\|w\|_2$.  This proves the mass assertion
by choosing $d$ sufficiently small.  Termwise integration of the
Bessel series gives $w(u)=u^ab(u)$ with $b$ analytic near zero.
In particular $w'(u)=O(u^{a-1})$ when $a>0$.
When $a=0$, $w=b$ is analytic and $w'$ is bounded near zero.
For positive half-integral $a$, bounded ordinary derivatives of
every order at zero are neither claimed nor needed.

For the angular lift, the Fourier band radius is
$(c/\pi)\sqrt\Lambda$.  Plancherel therefore bounds its gradient
by $2c\sqrt\Lambda$ times its norm.  Since $u\partial_u$
corresponds to one half the radial dilation derivative, its norm
on $u<\Lambda$ is $O(\Lambda)\|w\|_2$.
The logarithmic profile tends to zero at its lower end and has
one jump at $L$.  The trace inequality
$|U\psi(L-)|^2\le2\|U\psi\|_2\|(U\psi)'\|_2$ and the Fourier
formula for that zero extension give [hnew:raw-mass-graph]
exactly for $s<1/2$.

The soft multipliers lift to multiplication by $p(|z|^2/\Lambda)$
and its Fourier counterpart; both preserve the angular sector.
The fixed gap between the soft and hard Fourier disks, and
Schwartz decay of the Fourier transform of the first multiplier,
give a Schur bound $O_R(\Lambda^{-R})$ on the hard band tail.
For a time-supported vector $v$,

$$
\|(1-\Pi_\Lambda)v\|_2^2
 \le\begin{cases}
 (1-\vartheta)^{-1}\|(1-B_\Lambda)v\|_2^2,
       &\Pi_\Lambda=\Pi_\Lambda^{(\vartheta)},\\
 \Lambda^{56}\|(1-B_\Lambda)v\|_2^2,
       &\Pi_\Lambda=\Pi_\Lambda^{\mathrm d}.
 \end{cases}
$$

The arbitrary power absorbs this fixed deep loss.  Interpolating
with [hnew:raw-mass-graph] proves [hnew:interior].
This is the precise order-$\nu$ replacement for
Propositions [prop:hankel-interior-approximation]
and [prop:hankel-high-interior].

For the deep extension,
$\|(1-P_\Lambda)W_\Lambda\psi\|_2^2
\le\Lambda^{-56}(1-\Lambda^{-56})^{-1}\|\psi\|_2^2$.
The identity involving $F_\Lambda^{-1}$, dilation invariance,
and the uniformly bounded half-line restriction on $H^s$,
$s<1/2$, give a coarse $O(\Lambda^s)$ bound for this same tail.
Interpolation gives [hnew:deep-raw-tail], the
order-$\nu$ version of [eq:high-graph-tail].
The deep rank is $O(\Lambda)$ directly from its selected eigenvalue
bound and [hnew:trace].  If its leading asymptotic is desired,
the positive soft-compression argument in
Proposition [prop:hankel-high-cutoff] applies using
[hnew:trace]--[hnew:variance] and the preceding Schur bound;
it gives rank asymptotic to $2c\Lambda/\pi$.

$\square$


#### Lemma — The order-dependent cross operator


**Label: hnew:cross**


Let a raw column $V$ have logarithmic output supported in $t\ge-A$,
with all fixed logarithmic derivatives Hilbert--Schmidt.
For every fixed pair of nonnegative integers $j,R$,

$$
\|(1-p(v/Y))\mathcal H_{c,\nu}V\|_{\mathcal S_2(L^2,H_D^j)}
 \le C_{j,R,A}Y^{-R}\sum_{r\le j+2R}\|\partial_t^rUV\|_2.
$$

Integer $j$ suffice to control the fractional output norms in use.
After endpoint scaling the opposite spectral radius is $Y=\Lambda^2$.


**Proof.**

The Bessel equation gives the exact diagonalization


**Label: hnew:differential**

$$
\mathcal D_\nu=-\partial_u(u\partial_u)+\frac{\nu^2}{4u},
 \quad \mathcal H_{c,\nu}\mathcal D_\nu=c^2v\mathcal H_{c,\nu},
 \quad
 U\mathcal D_\nu U^{-1}
 =e^{-t}\bigl[-(\partial_t-1/2)^2+\nu^2/4\bigr].
$$

Its self-adjoint realization is supplied by the angular Fourier
model.  On the tail $v\gg Y$, insert $v^{-R}$ and transfer $v^R$
to $c^{-2R}\mathcal D_\nu^R$.  In logarithmic coordinates this
is $e^{-Rt}$ times a fixed differential polynomial of degree $2R$,
whose coefficients are bounded on the support $t\ge-A$.
Commuting logarithmic derivatives through the smooth tail cutoff
and using dilation reversal proves the estimate.
Approximation by compact cores justifies the diagonalization on
these columns.  Finally
$\mathcal H_{c,\nu}D_\Lambda=D_{1/\Lambda}\mathcal H_{c,\nu}$
turns the dual radius $\Lambda$ into $\Lambda^2$.
This proves the replacement for Lemma [lem:hi-hankel-cross],
including its polynomial-height form whenever the displayed
derivative budgets are polynomial in height.

$\square$


### Arithmetic inputs and the sharp Mellin passage


#### Lemma — Fixed-form analytic estimates


**Label: hnew:arithmetic**


Let $\mu_f$ be the Dirichlet inverse coefficients of $\lambda_f$.
For fixed $f$ there are $b_f>0$ and constants such that


**Label: hnew:divisor**

**Label: hnew:mertens**

**Label: hnew:graph**

$$
\begin{aligned}

 |\lambda_f(n)|+|\mu_f(n)|&\le2d(n),


\\
 \sum_{n\le X}\mu_f(n)&\ll_f Xe^{-b_f\sqrt{\log(2+X)}},


\\
 |L_f(1/2+i\tau)|&\ll_f(2+|\tau|)^{3/8},
 \qquad \|E_f\psi\|_2\ll_f\|\psi\|_{H_D^{3/8}}.


\end{aligned}
$$

For $A_f(X)=\sum_{n\le X}\lambda_f(n)$,


**Label: hnew:mean-square**

$$
\int_1^X|A_f(y)|^2dy\ll_f X^{3/2},\qquad
 \int_Y^\infty|A_f(y)|^2y^{-2}dy\ll_f Y^{-1/2}.
$$

The function $L_f$ has polynomial growth on each fixed vertical
strip, a uniform Euler-product lower bound at $2+iT$, and
$O_f(\log(2+|T|))$ zeros in any fixed-radius disk near height $T$.


**Proof.**

For $k\ge2$ and $p\nmid N$, Deligne's primary statement
(Deligne, 1974, Theorem 8.2, p. 302)
gives unit-modulus normalized Hecke roots.
At $p\mid N$, the newform Euler factor is linear.
The ramified coefficient formulas of
Deligne and Serre (1974), \S\S1.7--1.8, pp. 509--510
give $|\lambda_f(p)|\in\{0,1,p^{-1/2}\}$.
For $k=1$, the finite-image representation and the sharper
coefficient bound in
Deligne and Serre (1974), Theorem 9.1 and equation (9.3), p. 527
give $|\lambda_f(n)|\le d(n)$, including the ramified factors.
Thus, in every case, the complete Euler product is

$$
L_f(s)=\prod_p
     (1-\lambda_f(p)p^{-s}+\xi(p)p^{-2s})^{-1}.
$$

At good primes $|\lambda_f(p^r)|\le r+1$; at bad primes
$\lambda_f(p^r)=\lambda_f(p)^r$ and $|\lambda_f(p)|\le1$.
The inverse coefficients satisfy
$\mu_f(p)=-\lambda_f(p)$, $\mu_f(p^2)=\xi(p)$, and
$\mu_f(p^r)=0$ for $r\ge3$.
In particular $\mu_f(p^2)=0$ at every bad prime.
Multiplicativity proves [hnew:divisor], for $f$ and $\bar f$.
The fixed-form Weyl bound of
Booker et al. (2019), Theorem 1.1, p. 2 of the author preprint
is $O_f(|\tau|^{1/3}\log|\tau|)$, at arbitrary level and
including weight one.  The latter cases are also explicit in
the discussion of dihedral, tetrahedral, octahedral, and
icosahedral forms in footnote 1 on p. 4 of that preprint.
It implies [hnew:graph] by Plancherel.
Convexity with exponent $1/2+\epsilon$ would not suffice.

Hoffstein and Ramakrishnan's primary theorem
(Hoffstein and Ramakrishnan, 1995, Theorem C(3), p. 299)
excludes zeros in

$$
\sigma\ge1-\frac{c_2}{\log(\max(1,|t|)+M_f)}.
$$

For fixed $f$, shrink this to $1-b/\log(3+|t|)$.
On a disk of radius $O(1/\log(3+|t|))$ centered just to the
right of 1, an analytic logarithm exists.
Convexity in that shrinking strip bounds $\log|L_f|$ above by
$O_f(\log\log(3+|t|))$; the Euler logarithm at the center has
that bound in modulus.  Borel--Carathéodory on a smaller disk gives
$|L_f(s)^{-1}|\ll_f(\log(3+|t|))^C$ in a narrower region.
Bounded heights follow by compactness, without an exceptional zero.

The divisor hyperbola argument gives
$\sum_{X<n\le X+H}d(n)\ll H\log(2X)+\sqrt X$.
For a half-integer $X$, truncated Perron at $1+1/\log X$ and
height $2\le T\le\sqrt X$ therefore has error
$O(X\log^2X/T+\sqrt X)$: split the near range into
$|n-X|\le X/T$ and its successive doublings.
Moving the contour to $1-b/\log(3+T)$ uses the reciprocal bound.
Choose $T=\exp(d\sqrt{\log X})$ with fixed $d>0$ and absorb the
logarithms into a smaller positive exponent.  This proves
[hnew:mertens] for half-integers and hence all $X$.
No height-uniform twisted inverse-coefficient assertion is used.

Apply Chandrasekharan and Narasimhan (1964), Theorem 1, p. 62, equation (57), with setup on
pp. 43--44 to

$$
\varphi(s)=c^{-s}L_f(s),\quad
 \psi(s)=\varepsilon_fc^{-s}L_{\bar f}(s),\quad
 \Delta(s)=\Gamma(s+a),\quad\delta=1,\quad A_{\rm CN}=1.
$$

The gamma shift, including $a=0$, and complex coefficient
sequences are allowed.  Both Dirichlet scales are $cn$, and
the completed function has the required strip decay.
The inequality $d(n)^2\le d_4(n)$ gives
$\sum_{n\le X}|\lambda_f(n)|^2\ll X\log^3(2X)$.
Their parameters $\beta=1,\beta'=3$ satisfy the included equality
case $2\beta-\delta-1/A_{\rm CN}=0$ and give $\omega_0=1/4$.
After undoing the fixed scale, their error differs from $A_f$
only by the residue constant $L_f(0)$.
The estimate is $O(X^{3/2})+O(X\log^5X)$ and proves the first
part of [hnew:mean-square].  Partial integration gives the second.

Finally the functional equation and absolute Euler convergence give
the fixed-strip polynomial bound.  At $2+iT$ both Euler factors
and their reciprocals are bounded uniformly.
Jensen's formula in a larger fixed disk now gives the local zero
count.  Nontrivial zeros lie in $0<\Re s<1$: the Euler product,
the zero-free line at 1, and the functional equation exclude the
other points apart from the usual trivial zeros at $-a-\mathbb N_0$.

$\square$


### A weighted-tent identity and all zero jets


#### Proposition — The required Riesz estimate


**Label: hnew:riesz**


For $A_f(X)=\sum_{n\le X}\lambda_f(n)$,


**Label: hnew:riesz-bound**

$$
R_f(X):=\int_0^XA_f(y)dy=L_f(0)X+O_f(X^{3/4}).
$$

When $k=1$, $L_f(0)=0$, so the bound is $R_f(X)=O_f(X^{3/4})$.
In particular $A_f(X)=O_{f,\epsilon}(X^{3/8+\epsilon})$ for
every $\epsilon>0$.


**Proof.**

Set

$$
\phi_X(u)=u^a(X-u)_+,\qquad
 B_a(X)=\sum_{n\le X}\lambda_f(n)n^a(X-n).
$$

The angular lift of $\phi_X$ is $z^\nu(X-|z|^2)_+$ and is smooth
at zero.  Substituting $u=r^2$ and twice using
$\frac d{dr}(r^{\nu+1}J_{\nu+1}(br))
 =br^{\nu+1}J_\nu(br)$ gives Sonine's identity in the required
normalization:


**Label: hnew:sonine**

$$
(\mathcal H_{c,\nu}\phi_X)(v)
       =\frac{X^{a+1}}{cv}J_{\nu+2}(2c\sqrt{Xv}).
$$

The outer endpoint is a continuous tent and requires a limiting
argument.  Convolve its compact angular lift with a nonnegative
radial smooth approximate identity on $\mathbb R^2$.
This preserves angular frequency and gives smooth compact angular
profiles, to which [hnew:poisson] applies.
On the Fourier side it multiplies the transform by a radial
function of modulus at most one, converging pointwise to one.
Equation [hnew:sonine] and the fixed-order Bessel asymptotic
give the summable majorant $C_{f,X}d(n)n^{-5/4}$ for the dual sum.
Dominated convergence applies there.  The original supports stay
in a fixed compact disk, so their finite theta sums converge,
including the zero tent value at a possible boundary integer.
At logarithmic time zero the identity is therefore


**Label: hnew:weighted-tent**

$$
B_a(X)=\frac{\varepsilon_fX^{a+1}}c
       \sum_{n\ge1}\frac{\lambda_{\bar f}(n)}n
               J_{\nu+2}(2c\sqrt{Xn})
       =O_f(X^{a+3/4})\quad(X\ge1).
$$


If $a=0$, then $\nu=0$ and $B_0=R_f$.
Equation [hnew:weighted-tent] directly proves
$R_f(X)=O_f(X^{3/4})$; no Abel division by a positive weight is
needed.  Completed entireness of
$c^{-s}\Gamma(s)L_f(s)$ implies $L_f(0)=0$.
This proves [hnew:riesz-bound] in weight one.
The final pointwise argument below applies in this case as well.
For the intervening Abel calculation assume $a>0$.

Twice integrating by parts in the measure with second primitive
$B_a$, against $g(y)=(X-y)y^{-a}$, yields


**Label: hnew:abel-twice**

$$
\begin{split}
 R_f(X)={}&X^{-a}B_a(X)
  +a(a+1)X\int_0^X B_a(y)y^{-a-2}dy\\
 &+a(1-a)\int_0^X B_a(y)y^{-a-1}dy.
 \end{split}
$$

There is no boundary at zero because $B_a$ vanishes below 1;
at $X$, $g(X)=0$ and $g'(X)=-X^{-a}$.
The first integral has a finite limit at infinity, since its
integrand is $O(y^{-5/4})$.  Its omitted tail times $X$, and both
other terms, are $O(X^{3/4})$.  Thus
$R_f(X)=CX+O_f(X^{3/4})$.
For $\Re s>1$,

$$
L_f(s)=s(s+1)\int_1^\infty R_f(y)y^{-s-2}dy
       =C(s+1)+s(s+1)\int_1^\infty(R_f(y)-Cy)y^{-s-2}dy.
$$

The last integral is holomorphic on $\Re s>-1/4$.
Continuing and evaluating at zero gives $C=L_f(0)$.

Finally average $A_f$ on $[X,X+H]$.
Equation [hnew:riesz-bound] bounds this average by
$O_f(1+X^{3/4}/H)$.  Its difference from $A_f(X)$ is at most
$O_{f,\epsilon}((H+1)X^\epsilon)$, since
$|\lambda_f(n)|\ll_\epsilon n^\epsilon$.
Taking $H=X^{3/8}$ proves the stated pointwise bound.

$\square$


For $k\ge2$, the term $L_f(0)X$ cannot in general be discarded.
It is a Riesz residue, not a pole of $L_f$, and creates no extra
theta coordinate.  The direct substitution $J_2\mapsto J_{\nu+2}$
in the order-zero unweighted tent formula would be invalid:
the weight $u^a$ in [hnew:sonine] is essential.


#### Proposition — Sharp Mellin identity and raw tail kernels


**Label: hnew:sharp-mellin**


Let $\phi$ be a selected sharp profile, or an angular Schwartz
profile.  Then for $0<\Re s<1$,


**Label: hnew:improper**

$$
\lim_{\eta\downarrow0}
 \int_\eta^\infty (E_f\phi)(\log x)x^{s-1/2}\frac{dx}{x}
                =L_f(s)\mathcal M\phi(s).
$$

The convergence is locally uniform and admits every fixed
$s$-derivative.  For a nontrivial zero $\rho=\beta+i\gamma$ and
$j<m_\rho$, put


**Label: hnew:jet-kernel**

$$
K_{\rho,j,\Lambda}(u)=
 \left.(\partial_s+L)^j\left[
 u^{s-1}\left(L_f(s)-\sum_{n\le\Lambda u}\lambda_f(n)n^{-s}\right)
                         \right]\right|_{s=\rho}.
$$

This is a raw $L^2$ kernel annihilating the Hankel band, and


**Label: hnew:jet-exterior**

$$
\|1_{u>\Lambda}K_{\rho,j,\Lambda}\|_2^2
                           \ll_{f,\rho,j}\Lambda^{-2\beta}.
$$


**Proof.**

Integration by parts against [hnew:riesz-bound] proves,
for $\Re s=\beta>0$,


**Label: hnew:integrated-discrepancy**

$$
\int_X^\infty A_f(y)y^{-s-1}dy
 =\frac{L_f(0)}sX^{-s}+O_{f,s}(X^{-\beta-1/4}).
$$

The same estimate with fixed logarithmic powers proves local
uniformity of derivatives.
It continues $L_f(s)/s=\int_1^\infty A_f(y)y^{-s-1}dy$
from $\Re s>1$ to $\Re s>0$.
For the disk $1_{(0,b)}$ the theta function is
$\sqrt x A_f(b/x)$, so its omitted lower Mellin integral is

$$
O_{f,s}(\eta^\beta)
      +O_{f,s}(\eta^{\beta+1/4}b^{-1/4}).
$$

For $b<\eta$, the complete disk integral gives the same majorant.
For a sharp selected profile use

$$
\phi(u)=\phi(\Lambda-)1_{u<\Lambda}
                      -\int_0^\Lambda\phi'(b)1_{u<b}db.
$$

For $k\ge2$, Proposition [hnew:geometry] gives
$\phi'(b)=O(b^{a-1})$, where $a\ge1/2>1/4$.
For $k=1$, it gives the stronger $\phi'(b)=O(1)$.
In either case $|\phi'(b)|b^{-1/4}(1+|\log b|)^j$
is integrable at zero.  This proves passage to the limit and
every fixed derivative.  In weight one the $O(\eta^\beta)$
term can be omitted because $L_f(0)=0$; the same bound suffices.
For angular Schwartz profiles use the
same representation over the full positive axis; rapid decay
handles infinity.  This proves [hnew:improper].

The kernel [hnew:jet-kernel] vanishes below $\Lambda^{-1}$,
because the indicated derivatives of $L_f$ vanish at $\rho$.
For $j=0$, Stieltjes summation and the preceding continuation give


**Label: hnew:tail-decomposition**

$$
K_{\rho,0,\Lambda}(u)
  =-\Lambda^{-\rho}u^{-1}A_f(\Lambda u)
    +\rho u^{\rho-1}\int_{\Lambda u}^\infty
                                A_f(y)y^{-\rho-1}dy.
$$

The endpoint term is in raw $L^2$ by [hnew:mean-square].
Its squared exterior norm is

$$
\Lambda^{1-2\beta}\int_{\Lambda^2}^\infty
                       |A_f(y)|^2y^{-2}dy\ll_f\Lambda^{-2\beta}.
$$

Equation [hnew:integrated-discrepancy] makes the second term
$L_f(0)\Lambda^{-\rho}u^{-1}
+O(\Lambda^{-\beta-1/4}u^{-5/4})$.
Its squared exterior norm is
$O(\Lambda^{-2\beta-1}+\Lambda^{-2\beta-2})$.
For $j\ge1$, $\partial_s+L$ cancels the endpoint factor
$\Lambda^{-s}$ and the displayed $L_f(0)$ term.
After the substitution $y=(\Lambda u)z$, the remaining derivatives
insert only fixed powers of $\log z$ in an integrable remainder.
This proves the global $L^2$ assertion and [hnew:jet-exterior].

First test the kernels on inverse Hankel transforms of smooth
compact spectral profiles supported strictly inside $(0,\Lambda)$.
They are angular Schwartz profiles.  Equation [hnew:poisson]
gives their lower theta support gap, and [hnew:improper]
identifies the lower-tail integral and its jets.
These therefore vanish.  Such profiles are dense in the band;
the raw $L^2$ kernel extends annihilation by continuity.
There is no principal value-at-zero constraint.

$\square$


### Gram control and the deep endpoint inputs


#### Proposition — Full Gram and deep leakage


**Label: hnew:gram-deep**


For either selection,


**Label: hnew:gram-bound**

$$
\|G_\Lambda^{-1}\|\ll_f\Lambda^2\log^2(2+\Lambda).
$$

For the deep selection,


**Label: hnew:deep-leakage**

$$
\|(1-S_L)Z_\Lambda^{\mathrm d}\|_{\mathrm{HS}}
                       \ll_f\Lambda^{-17/8}\log(2+\Lambda).
$$

Every fixed complete window zero packet $\mathcal V_{\mathcal F,L}$
satisfies


**Label: hnew:deep-packets**

$$
\|Q_\Lambda^{\mathrm d}P_{\mathcal V_{\mathcal F,L}}\|_{\mathrm{HS}}^2
            \ll_{f,\mathcal F}\Lambda^{1-56}(1+L)^C.
$$

In particular this is smaller than every fixed negative power of $L$.


**Proof.**

The coefficient convolution identity gives finite pointwise inversion

$$
\psi(u)=\sum_{m\le\Lambda/u}
       \frac{\mu_f(m)}{\sqrt{mu}}(E_f\psi)(\log(mu)).
$$

On $u\ge d/\Lambda$, Minkowski and the change to logarithmic
measure bound its norm by
$\sum_{m\le C\Lambda^2}|\mu_f(m)|m^{-1/2}\|E_f\psi\|_2$.
Use [hnew:raw-mass-graph] and
$\sum_{m\le Y}d(m)m^{-1/2}\ll\sqrt Y\log(2Y)$.
The result is
$\|\psi\|_2\ll_f\Lambda\log(2+\Lambda)\|E_f\psi\|_2$,
which proves injectivity and [hnew:gram-bound].

Time support makes the upper theta tail zero.
Since $\mathcal H_{c,\nu}W_\Lambda\psi=F_\Lambda^{-1}\psi$
is time supported, [hnew:poisson] makes the lower theta
tail of $W_\Lambda\psi$ zero.  Apply the graph bound to its raw
exterior difference.  Equation [hnew:deep-raw-tail] with
$\sigma=3/8$, $s=7/16$ has $1-\sigma/s=1/7$.
Summing columns and applying the full Gram bound gives

$$
\|(1-S_L)Z_\Lambda^{\mathrm d}\|_{\mathrm{HS}}^2
 \ll_f
 \Lambda^{2+1+2(3/8)-56/7}\log^2(2+\Lambda)
 =\Lambda^{-17/4}\log^2(2+\Lambda).
$$

This is the direct substitution in the abstract tail calculation
of Corollary [cor:hankel-high-theta-tail], retaining its
additional Gram logarithm.

For a jet in [hnew:jet-kernel], band annihilation makes its
pairing with $\psi$ the negative of its exterior pairing with
$(1-P_\Lambda)W_\Lambda\psi$.
The latter has squared raw operator norm $O(\Lambda^{-56})$.
Equations [hnew:gram-bound] and [hnew:jet-exterior]
therefore give the squared normalized theta-dual bound
$O(\Lambda^{2-56-2\beta}(1+L)^C)$.
This is a single row functional on the full normalized column;
there is no extra factor equal to the selected rank.
The full Mellin jet vanishes at $\rho$, and the upper theta tail
is zero, so it controls the window jet.
For $\beta<1/2$, left normalization contributes
$\Lambda^{2\beta-1}$; for $\beta>1/2$, right normalization
contributes $\Lambda^{1-2\beta}$ and fixed polynomial factors in $L$.
The respective powers are $\Lambda^{1-56}$ and
$\Lambda^{3-56-4\beta}\le\Lambda^{1-56}$.
Critical polynomial normalization costs only powers of $L$.
The finite packet Gram calculation of
Theorem [thm:finite-packet], including repeated zeros and
decoupling of the two endpoints, proves [hnew:deep-packets].

$\square$


#### Lemma — The two one-sided closures


**Label: hnew:closure**


The closure of $E_fC_c^\infty((0,1))$ in the negative-half-line
Hardy space is its inner multiple by the pure Blaschke product
of the zeros of $L_f$ in $\Re s>1/2$, with their orders.
The other closure is the reflection by $J$ of the closed
$E_{\bar f}$ core image.  Its model-space divisor is the left
divisor of $L_f$.  No singular inner factor or common exponential
delay is present.


**Proof.**

The core images are square integrable by [hnew:graph] and
have nonpositive logarithmic support.  Raw contractions give
left translations, so the invariant-subspace theorem applies.
Their Mellin transforms are $L_f(s)\mathcal M\phi(s)$.
At each prescribed point a sufficiently narrow raw bump has
nonzero Mellin transform, so the common zero divisor is exactly
the indicated divisor of $L_f$.
Every generator continues analytically through each finite
boundary point.  An interval where one generator is nonzero
cannot support its singular inner measure; at an isolated
finite-order boundary zero an atom is likewise excluded.
Covering the boundary excludes a common singular measure.
A common exponential inner factor would force all images to
vanish on one fixed interval just below zero.
Take a bump arbitrarily close to raw $1$: when $e^t>1/2$,
only $n=1$ can contribute, and its coefficient is one.
This excludes a common delay.
Finally apply the same proof to $E_{\bar f}$ and reflect its
closure using [hnew:poisson].
If $\rho=\beta+i\gamma$ is a left-half zero of $L_f$,
then $1-\rho=1-\beta-i\gamma$ is a right-half zero of
$L_{\bar f}$, with the same order.
The negative-half-line jet
$e^{(1/2-\beta+i\gamma)t}t^j$ for that zero becomes, under $J$,
the positive-half-line jet $e^{(\beta-1/2-i\gamma)t}(-t)^j$.
Thus its Cauchy center is the original $\gamma$, as required.
This uses the dual closure and does not assert that the
finite image projection for $f$ commutes with $J$ or with
$F_\Lambda$.  This proves the holomorphic specialization
of the closure argument in Lemma [lem:hecke-halfline-closure];
no Hecke-character closure theorem is assumed for $f$.

$\square$


#### Proposition — Deep local equality and polynomial mass


**Label: hnew:deep-upper**


The deep measure converges vaguely to $\mathfrak b_f$, and
there are fixed $C,A>0$ such that


**Label: hnew:uniform-mass**

$$
\mu_\Lambda^{\mathrm d}([T,T+1])
             \le C(2+|T|)^A\qquad(\Lambda\ge2,\ T\in\mathbb R).
$$

It therefore converges on every Schwartz frequency test.


**Proof.**

We verify the hypotheses of
Theorem [thm:endpoint-local-criterion] explicitly and then
identify which parts of the polynomial-height construction are
unchanged.  Fix $\eta\in C_c^\infty(\mathbb R)$ and set
$F_f(z)=L_f(1/2+iz)$.  Choose a compact frequency interval
containing $\operatorname{supp}\eta$, with endpoints away from critical zeros.
Let $P_{0,L}$ project onto all critical-line window jets in that
interval, with full multiplicities, and put $W_L=S_L-P_{0,L}$.
Give the finitely many real poles of $b=\eta/F_f$ the
negative-time prescriptions $(\tau-\gamma-i0)^{-j}$.
With $T_L=U^{-1}C_bW_L$ one has


**Label: hnew:inverse-column**

$$
E_fT_L=C_\eta W_L,\qquad
 \|UT_L\|_{\mathcal S_2(L^2,H^j)}\le C_j(1+L)^{d_j}.
$$

Indeed subtract the compactly cut off principal parts of $b$.
Its inverse transform $\kappa$ has a finite exponential-polynomial
negative tail and a Schwartz remainder, and is Schwartz at
positive infinity.  The input zero moments annihilate the whole
exponential polynomials outside the input interval.
The exterior quadrant kernels are Hilbert--Schmidt, and the
middle kernel has polynomial growth in $L$.
These are the one-dimensional calculations in
[eq:hi-fixed-bulk]; they involve $F_f$, not the Hankel order.
The exact multiplier identity proves the first assertion of
[hnew:inverse-column].

The dual column has these same bounds with $\bar f$: by
[hnew:mellin-hankel]--[hnew:poisson],


**Label: hnew:dual-reciprocal**

$$
\frac{g_{c,\nu}(s)}{L_f(1-s)}
                        =\frac{\varepsilon_{\bar f}}{L_{\bar f}(s)}.
$$

Reflecting a real-pole prescription and restoring the chosen one
adds only delta derivatives, annihilated by the reflected moments.
Reflection sends the moment conditions precisely to the packet
of the dual reciprocal; both $f$ and $\bar f$ obey
Lemma [hnew:arithmetic].  Thus no estimate for a large gamma
quotient is being substituted for this cancellation, and no
Gram-norm symmetry between the two theta images is assumed.

After upper-endpoint translation, the first raw boundary column
has kernel

$$
(1-p(e^t))\kappa(t-s)1_{[-2L,0]}(s)
$$

before its finite input-jet correction.  Its output is bounded
below and its input nonpositive, so the positive Schwartz tail
of $\kappa$ gives a fixed Hilbert--Schmidt limit, with every
fixed derivative and output polynomial weight.
Lemma [lem:critical-window-packet] gives strong convergence
to zero of the translated input projections.  Right composition
by these projections therefore removes their corrections in
Hilbert--Schmidt norm.  The dual endpoint follows from
[hnew:dual-reciprocal].  Lemma [hnew:cross] controls both
opposite-endpoint errors with arbitrary powers of $\Lambda^{-1}$.

Here is the exact cutoff algebra.  With $M=M_\Lambda$,
$B=B_\Lambda^p$, and $P_+=1_{t\le L}$,


**Label: hnew:cutoff-algebra**

$$
\begin{aligned}


 S_LE_fT_L-E_fMBMT_L
   ={}&S_LE_f(1-M)T_L+S_LE_f(1-B)MT_L\\
      &+P_+E_f(1-M)BMT_L.

\end{aligned}
$$

The term $(P_+-S_L)E_fBMT_L$ is zero by the
band support gap, and $E_fMBMT_L$ has no upper tail.
The cross estimates replace $MT_L$ by $T_L$ in the second
term and $BMT_L$ by $MT_L$ in the last, with a vanishing
Hilbert--Schmidt error after [hnew:graph].
Including the two outside-input quadrants of
$S_LC_\eta(1-S_L)$, whose kernel is Schwartz, gives


**Label: hnew:endpoint-decomposition**

$$
S_LC_\eta(1-P_{0,L})
   =\mathcal F_L+\tau_L\mathcal B_+\tau_{-L}
           +\tau_{-L}\mathcal B_-\tau_L+o_{\mathcal S_2}(1).
$$

Here $\mathcal B_+$ and $\mathcal B_-$ are fixed Hilbert--Schmidt
operators with ranges in the negative and positive half-lines.
The bulk is $\mathcal F_L=E_fK_\Lambda^pT_L$.
Equation [hnew:interior], with
[hnew:inverse-column], gives
$\|(1-Q_\Lambda^{\mathrm d})\mathcal F_L\|_2\to0$ directly
in the theta graph norm.  Also $\|\mathcal F_L\|_2$ is polynomial
in $L$: this follows from [hnew:cutoff-algebra], its bounded
boundary terms, and the window convolution norm, rather than
from a crude raw bound with a power of $\Lambda$.

For the closure spaces in Lemma [hnew:closure], each fixed
core profile, dilated to an endpoint, is approximated in theta
graph norm by the deep selection.  To see this, its angular
Hankel transform is Schwartz; dilation therefore makes the
opposite raw tail arbitrarily small, and
[hnew:interior] completes the approximation.
Contractivity and density extend it to every fixed vector in
the closure.  Finite exponential-jet packets are dense in the
two Blaschke complements.  Equation [hnew:deep-packets]
and exponential decay beyond the opposite endpoint give the
required $O_R(L^{-R})$ annihilation on each fixed such packet.
The finite-packet diagonal calculation of
Theorem [thm:finite-packet] is

$$
\|P_{K_+}C_\eta\|_2^2+\|P_{K_-}C_\eta\|_2^2
 =\sum_{\beta\ne1/2}m_\rho
 \int|\eta(\tau)|^2
 \frac{|\beta-1/2|\,d\tau}
 {\pi((\tau-\gamma)^2+|\beta-1/2|^2)}.
$$

The local zero count makes these Hilbert--Schmidt norms finite
and justifies exhaustion by finite packets.
Lemma [lem:critical-window-packet] supplies the critical
contribution $\sum_{\beta=1/2}m_\rho|\eta(\gamma)|^2$.
In particular $C_\eta$ has not been commuted with $P_{0,L}$:
that lemma proves its approximate scalar action on each jet.
All four hypotheses of
Theorem [thm:endpoint-local-criterion] are now verified.
It gives

$$
\|(1-Q_\Lambda^{\mathrm d})S_LC_\eta\|_2^2
  =\operatorname{Tr}(D_\Lambda^{\mathrm d}C_\eta C_\eta^*)
       \longrightarrow\int|\eta|^2d\mathfrak b_f.
$$

Polarization, compact mass bounds, and uniform approximation
give vague convergence.

For the uniform estimate, let $H=2+|T|$.
The analytic construction of Lemma [lem:hi-rectangle]
uses only the fixed-strip bound, Euler-center lower bound,
and $O(\log H)$ local zero count, all proved in
Lemma [hnew:arithmetic].  It therefore supplies a bump
$\eta_T=1$ on $[T,T+1]$, a packet of $N_T=O(\log H)$ zeros,
and the proper rational sums of the principal parts of
$z^j/F_f(z)$, with the bounds

$$
\|\partial_\tau^m(\tau^j\eta_T/F_f-R_{T,j})\|_2
       \le H^{C_{j,m}},\qquad
 \sup_{-A\le t\le0}|R_{T,j,-}(t)-R_{T,j,+}(t)|
       \le H^{C_{j,A}}.
$$

For precision, this construction divides by a disk Blaschke
product and uses Harnack to control the zero-free quotient.
Vertical sides are chosen by averaging logarithmic distances
from zero projections; the horizontal sides have imaginary
parts $\pm3/4$.  Cauchy integrals bound the combined principal
parts, without division by root gaps.  These scalar analytic
steps are independent of the underlying raw transform.

Let $W_{L,T}$ remove the complete packet of window jets, including
off-line zeros.  The one-dimensional division and combined-residue
argument of Lemma [lem:hi-allpole-boundaries] then gives

$$
\|U^{-1}C_{\eta_T/F_f}W_{L,T}\|_{\mathcal S_2(L^2,H_D^j)}
       \le H^{C_j}(1+L)^{N_T+C_j},
$$

and polynomially bounded fixed translated endpoint columns.
Each inverse linear factor has a decaying integration kernel
of modulus at most one on a moment-zero input; its cost is
at most $2L$.  At an endpoint, subtract the whole opposite
residue polynomial, which is annihilated exactly.  What remains
is supported in a fixed triangle and is controlled by the
displayed residue-difference bound.
For the dual endpoint use [hnew:dual-reciprocal], and for
its raw cross errors use Lemma [hnew:cross].
These are the only transform-dependent steps.

Applying [hnew:interior] to these columns produces a bulk
error of the form


**Label: hnew:height-error**

$$
H^C(1+L)^{C\log H+C}e^{-\eta_0L},
$$

with fixed $\eta_0>0$.  The derivative budgets are fixed,
not proportional to $N_T$, and $M=56$ is unchanged.
For $L\ge H^D$, with a fixed sufficiently large $D$, the error
is bounded by one.  Contractivity bounds the boundary residual
by a fixed power of $H$.  The complementary input projection
has rank at most $N_T$ and contributes at most that rank.
Orthogonality of the two input subspaces adds their squared
Hilbert--Schmidt norms exactly.  The distance identity above
therefore gives [hnew:uniform-mass] for $L\ge H^D$.
For $L<H^D$ use $0\le d\mu_\Lambda^{\mathrm d}/d\tau\le L/\pi$.
Bounded heights follow from the compact limit and the elementary
bound on the remaining bounded cutoff range.
This is the explicit specialization of the argument of
Theorem [thm:hi-uniform-mass]; no raw strong-convergence
claim replaces an image-distance estimate.
Summing a Schwartz supremum over unit intervals against
[hnew:uniform-mass] proves Schwartz convergence.

$\square$


### The fixed-threshold functional and the final transfer


#### Proposition — An exterior functional in the theta norm


**Label: hnew:natural-functional**


For the fixed threshold, every $R>0$, and
$q\in L^2((\Lambda,\infty),du)$ extended by zero,


**Label: hnew:exterior-functional**

$$
\sup_{0\ne\psi\in\operatorname{Ran}\Pi_\Lambda}
  \frac{|\langle W_\Lambda\psi,q\rangle|^2}{\|E_f\psi\|_2^2}
       \le C_{f,R}\Lambda L^{-R}\|q\|_2^2
       \qquad(\operatorname{supp} q\subset(\Lambda,\infty)).
$$

Equivalently, after relabelling $R$,

$$
\|(1-P_\Lambda)W_\Lambda j_\Lambda G_\Lambda^{-1/2}\|
                       \le C_{f,R}\Lambda^{1/2}L^{-R}.
$$


**Proof.**

Put $k_q=F_\Lambda^{-1}\Pi_\Lambda P_\Lambda\mathcal H_{c,\nu}q$.
Then $\langle W_\Lambda\psi,q\rangle=\langle\psi,k_q\rangle$ and
$\|k_q\|_2\le\vartheta^{-1/2}\|q\|_2$.
For $J_u(v)=1_{(0,\Lambda)}(v)J_\nu(2c\sqrt{uv})$, evaluation
using $F_\Lambda^{-1}\Pi_\Lambda=F_\Lambda A_\Lambda^{-1}\Pi_\Lambda$
and the exact identity
$P_\Lambda\mathcal H(1-P_\Lambda)\mathcal H P_\Lambda=P_\Lambda-A_\Lambda$
give


**Label: hnew:row-energy**

$$
\begin{aligned}


 |k_q(u)|^2
 &\le c^2\|q\|_2^2
 \langle J_u,A_\Lambda^{-2}\Pi_\Lambda(1-A_\Lambda)J_u\rangle\\
 &\le\vartheta^{-2}\|q\|_2^2
                 \int_\Lambda^\infty|B_\Lambda(v,u)|^2dv.

\end{aligned}
$$

Commutation here is only that of spectral functions of $A_\Lambda$.
Replacing $J_u$ by $u\partial_uJ_u$ gives the differentiated bound.
The raw Lommel kernel is

$$
B_\Lambda(v,u)=\frac{c\sqrt\Lambda}{v-u}
 \left[\sqrt v J_{\nu+1}(2c\sqrt{\Lambda v})J_\nu(2c\sqrt{\Lambda u})
 -\sqrt u J_{\nu+1}(2c\sqrt{\Lambda u})J_\nu(2c\sqrt{\Lambda v})\right].
$$

For $v>\Lambda$, $u\le\Lambda/2$, its modulus is at most
$C\Lambda^{1/4}v^{-3/4}(1+\Lambda u)^{-1/4}$.
Using $zJ_\nu'(z)=\nu J_\nu(z)-zJ_{\nu+1}(z)$ changes the last
exponent to $1/4$ after $u\partial_u$.
The integral of $\Lambda^{1/2}v^{-3/2}$ over $v>\Lambda$ is bounded.
Thus [hnew:row-energy] proves


**Label: hnew:row-bounds**

$$
|k_q(u)|\ll\|q\|_2(1+\Lambda u)^{-1/4},\qquad
 |u k_q'(u)|\ll\|q\|_2(1+\Lambda u)^{1/4}.
$$

These estimates, including the exact energy step, replace
Lemma [nh:row]; a bounded raw inverse alone would not imply them.

Finite coefficient inversion gives the theta-dual representative

$$
\beta_k(v)=\sqrt v\sum_{m\ge1}\frac{\overline{\mu_f(m)}}m k(v/m),
       \quad 0<v<\Lambda,
$$

extended by zero above $\Lambda$.
Separate $m=1$, whose squared $L^2(dv/v)$ norm is $\|k\|_2^2$.
Put $X=\Lambda v$, and for large $X$ split the remaining terms
at $Y=X/(\log X)^D$.  The small part is bounded by

$$
C\|q\|_2X^{-1/4}\sum_{m\le Y}d(m)m^{-3/4}
       \ll\|q\|_2(\log X)^{1-D/4}.
$$

The extra logarithm is retained and absorbed by choosing $D$
sufficiently large.  For the rest use [hnew:mertens] and
Abel summation with

$$
\left|\frac d{dy}\{y^{-1}k(v/y)\}\right|
       \ll\|q\|_2y^{-2}(1+X/y)^{1/4}.
$$

The resulting integral is bounded by
$C\|q\|_2\int_Y^\infty e^{-b_f\sqrt{\log(2+y)}}
(1+X/y)^{1/4}dy/y$, and is smaller than every fixed
negative power of $\log X$.
For bounded $X$ it is bounded.
Consequently
$|\beta_{k,\ge2}(v)|\ll_R\|q\|_2\sqrt v
[\log(2+\Lambda v)]^{-R}$.
Integrating first over $v\le\sqrt\Lambda$ and then over its
complement gives

$$
\|\beta_k\|_{L^2(dv/v)}^2\ll_R\Lambda L^{-R}\|q\|_2^2.
$$


To justify the dual identity, first integrate
$\langle\psi,k\rangle$ over $u\ge\epsilon$.
Finite inversion and $v=mu$ give the same expression with the
sum in $\beta_k$ truncated at $m\le v/\epsilon$.
It converges uniformly on each $v\ge\delta>0$ by Abel summation.
Near zero, if $a>0$, angular regularity gives
$k(v/m)=O_\Lambda((v/m)^a)$, so the truncated representatives
are bounded by $C_\Lambda v^{a+1/2}\sum_m d(m)m^{-1-a}$.
For $a=0$ this absolute series would diverge and is not used.
Instead $k(v/m)=k(0)+O_\Lambda(v/m)$.
Abel summation in [hnew:mertens] gives

$$
\sup_{M\ge1}\left|\sum_{m\le M}\frac{\mu_f(m)}m\right|<\infty,
 \qquad \sum_{m\ge1}\frac{d(m)}{m^2}<\infty.
$$

The truncated representatives are therefore
$O_\Lambda(\sqrt v)$ in weight one, uniformly in their
truncation.  Both bounds give integrable squared
$L^2(dv/v)$ majorants near zero.
Thus they converge in that space and

$$
\langle\psi,k\rangle
   =\langle (E_f\psi)(\log v),\beta_k(v)\rangle_{L^2(dv/v)}.
$$

Cauchy--Schwarz proves [hnew:exterior-functional].

$\square$


#### Proposition — Natural packets and smoothed leakage


**Label: hnew:natural-transfer-inputs**


For every fixed complete zero packet and every $R$,


**Label: hnew:natural-packets**

$$
\|Q_\Lambda^{(\vartheta)}P_{\mathcal V_{\mathcal F,L}}\|_{\mathrm{HS}}^2
                                             =O_{f,\mathcal F,R}(L^{-R}).
$$

For $g\in C_c^\infty(\mathbb R)+\mathbb C(\tfrac12e^{-|t|})$,


**Label: hnew:smoothed-leakage**

$$
\|V(g)(1-S_L)Z_\Lambda^{(\vartheta)}\|_{\mathrm{HS}}
                                                =O_{f,g,R}(L^{-R}).
$$

For every $h\in C_c^\infty(\mathbb R)$,


**Label: hnew:trace-transfer**

$$
\operatorname{Tr}((Q_\Lambda-S_LQ_\Lambda S_L)V(h))\longrightarrow0.
$$


**Proof.**

For a jet kernel from [hnew:jet-kernel], annihilation of the
band replaces its pairing with $\psi$ by its exterior pairing
with $W_\Lambda\psi$.
Equations [hnew:exterior-functional] and
[hnew:jet-exterior] give the squared theta-dual bound
$O(\Lambda^{1-2\beta}L^{-R})$.
The full Mellin jet vanishes and the upper theta tail is zero.
Left-endpoint normalization contributes $\Lambda^{2\beta-1}$;
right-endpoint normalization contributes $\Lambda^{1-2\beta}$,
giving $\Lambda^{2-4\beta}\le1$ for $\beta>1/2$.
Central jets cost only powers of $L$.
The finite Gram calculation of Theorem [thm:finite-packet]
therefore proves [hnew:natural-packets].

For completeness the transform-independent raw kernel used in
Lemma [nh:raw-tail] is, in output coordinate $r=t+L$,

$$
K_g(r,u)=u^{-1/2}\int_{\Lambda u}^\infty
   y^{-1/2}g(r+\log(y/(\Lambda u)))\,dA_f(y),\qquad u>\Lambda.
$$

Integration by parts gives an endpoint
$-\Lambda^{-1/2}u^{-1}A_f(\Lambda u)g(r)$ and the integral

$$
-\Lambda^{-1/2}u^{-1}\int_1^\infty A_f(\Lambda uz)z^{-3/2}
                    (g'-g/2)(r+\log z)dz.
$$

Equation [hnew:mean-square] bounds their combined
Hilbert--Schmidt norm by


**Label: hnew:raw-smoothed-tail**

$$
\|V(g)1_{t<-L}E_f(1-P_\Lambda)\|_{\mathrm{HS}}
       \le C_f\Lambda^{-1/2}(\|g\|_2+\|g'\|_2).
$$

The Minkowski integral is a constant times
$\int_1^\infty z^{-5/4}dz$.
First use compact smooth $g$, then approximate in $L^1\cap H^1$.
Approximation on the raw graph core identifies the kernel
extension with the displayed theta operator.

The upper tail of $E_f\psi$ and the lower tail of $E_fW_\Lambda\psi$
are zero.  Thus the normalized lower tail in
[hnew:smoothed-leakage] is the composition of
[hnew:raw-smoothed-tail] with
$(1-P_\Lambda)W_\Lambda j_\Lambda G_\Lambda^{-1/2}$.
Its factors $\Lambda^{-1/2}$ and $\Lambda^{1/2}$ cancel, proving
the asserted arbitrary logarithmic rate.
The Green kernel $\kappa(t)=\tfrac12e^{-|t|}$ lies in
$L^1\cap H^1$, so it is covered.

The purely operator-theoretic proof of
Proposition [nh:trace-transfer] now applies with these verified
leakage hypotheses.  Explicitly, put $b=(1-\partial_t^2)h$, so
$h=b*\kappa$, and $P_o=1-S_L$.
The isometry of $Z_\Lambda$ gives
$\|V(g)S_LZ_\Lambda\|_{\mathrm{HS}}\le\sqrt{2L}\|g\|_2$.
Cyclicity and $Q-S_LQS_L=P_oQ+S_LQP_o$ yield

$$
\begin{aligned}

 |\operatorname{Tr}((Q-S_LQS_L)V(h))|
 &\le\|V(b^*)Z_\Lambda\|_2\|V(\kappa)P_oZ_\Lambda\|_2\\
 &\quad+\|V(b^*)P_oZ_\Lambda\|_2
                         \|V(\kappa)S_LZ_\Lambda\|_2\\
 &\ll_h L^{1/2-R}+L^{-2R}.

\end{aligned}
$$

The norms in this last display are Hilbert--Schmidt norms.
This proves [hnew:trace-transfer] without a rank loss.

$\square$


**Proof of Theorem [hnew:theorem].**

The rank and Gram assertions are
Propositions [hnew:geometry] and [hnew:gram-deep].
Proposition [hnew:deep-upper] gives the full deep measure limit
and its uniform polynomial mass bound.  Its uncompressed trace
follows already from

$$
\|Q_\Lambda^{\mathrm d}-S_LQ_\Lambda^{\mathrm d}S_L\|_1
 \le2\sqrt{\operatorname{rank}Q_\Lambda^{\mathrm d}}\,
       \|(1-S_L)Z_\Lambda^{\mathrm d}\|_2
       =O_f(\Lambda^{-13/8}\log(2+\Lambda)).
$$


For the fixed threshold and a fixed finite zero packet, put
$P_V=P_{\mathcal V_{\mathcal F,L}}$.
Positivity, $0\le D_\Lambda\le S_L$, and
[hnew:natural-packets] give

$$
\|(1-D_\Lambda^{1/2})P_V\|_{\mathrm{HS}}^2
       \le\operatorname{Tr}(P_V(1-D_\Lambda)P_V)
       =\|Q_\Lambda P_V\|_{\mathrm{HS}}^2=o(1).
$$

For a nonnegative compact frequency test $\varphi$, it follows that

$$
\operatorname{Tr}(D_\Lambda C_\varphi)
 \ge\|P_VD_\Lambda^{1/2}C_\varphi^{1/2}\|_{\mathrm{HS}}^2
 =\operatorname{Tr}(P_VC_\varphi)+o(1).
$$

Theorem [thm:finite-packet] identifies the last limit.
Increasing the finite packet gives the all-zero lower bound;
the local zero count gives the necessary Cauchy-tail summability.
For large $\Lambda$ the deep raw space is contained in the
fixed-threshold space, hence their theta-image projections are
nested and

$$
0\le D_\Lambda^{(\vartheta)}\le D_\Lambda^{\mathrm d}.
$$

The deep local limit gives the matching upper bound and its
polynomial local mass passes to the fixed threshold.
Compact convergence and this mass bound imply Schwartz convergence.
This is the positive sandwich and exhaustion argument of
Theorem [nh:theorem], now with its lower-bound and upper-bound
inputs explicitly established for $f$.
The compressed Fourier trace identity and
[hnew:trace-transfer] prove [hnew:trace-theorem].

The weighted zero count
$\sum_\rho m_\rho/(1+\gamma^2)<\infty$ follows from the local
zero bound.  The functional equation and
$L_{\bar f}(s)=\overline{L_f(\overline s)}$
reflect $\rho$ to $1-\overline\rho$ in the same $L_f$ divisor,
with the same order and ordinate.  Reality of the coefficients
is not assumed.
The assumed zero-free half-plane therefore confines the divisor
to $|\beta-1/2|\le\delta$.
Theorem [thm:band-bound], whose hypothesis is precisely this
band and weighted count, proves the final inequality.
This last deduction changes neither its constants nor its
test-function norm.

$\square$


#### Corollary — Odd two-dimensional Artin functions


**Label: hnew:odd-artin**


Let $\rho:G_{\mathbb Q}\to GL_2(\mathbb C)$ be a continuous
irreducible odd Artin representation, with Artin conductor $N$.
Let $\lambda_\rho(n)$ be the Dirichlet coefficients of its
complete finite-prime Artin Euler product.
Use the raw Hankel transform
$\mathcal H_{2\pi/\sqrt N,0}$ and the theta operator

$$
(E_\rho\psi)(t)
       =e^{t/2}\sum_{n\ge1}\lambda_\rho(n)\psi(ne^t).
$$

Then all the fixed-threshold and deep measure, trace, uniform-mass,
and half-plane assertions of Theorem [hnew:theorem] hold
for $L(s,\rho)$, with leading term $2\log\Lambda$ and no polar
coordinates.  This includes nonsolvable projective image $A_5$.


**Proof.**

The classical modularity theorem of
Khare and Wintenberger (2009), Theorem 10.1(ii) and Corollary 10.2(ii), author-preprint
pp. 20--21
associates $\rho$ to a primitive holomorphic newform $f$ of
weight one.  By
Deligne and Serre (1974), Theorem 4.6, p. 514; proof pp. 515--516,
its level is exactly the Artin conductor and


**Label: hnew:artin-all-primes**

$$
L(s,\rho)=L_f(s)
 =\prod_p\det(1-\rho(\operatorname{Frob}_p)p^{-s}
                       \mid V_\rho^{I_p})^{-1},
$$

including every ramified prime.
The representations are identified by their good Frobenius traces
and semisimplicity; this permits the full conductor and local-factor
statement, not merely an equality after deleting bad primes.
The same source's Corollary 4.8 gives entireness.

Oddness gives eigenvalues $1,-1$ at complex conjugation, so the
archimedean factor is
$\Gamma_{\mathbb R}(s)\Gamma_{\mathbb R}(s+1)
=2(2\pi)^{-s}\Gamma(s)$.
It matches the weight-one normalization up to the irrelevant
constant 2, and fixes $c=2\pi/\sqrt N$, $\nu=0$.
Equality [hnew:artin-all-primes] identifies every Dirichlet
coefficient.  Therefore the raw concentration operator, selected
space, theta map, full Gram matrix, and image projection are
literally those of $f$.  Theorem [hnew:theorem] applies.
The dual representation supplies the opposite boundary through
the functional equation; it is not added as a second theta channel.
The Artin--modular identification is classical.  The corollary
identifies its finite-cutoff realization.

$\square$


The theorem fixes the weight, level, and nebentypus.  Its constants
need not be uniform as the form varies.  The deep rank is asymptotic
to $4\Lambda/\sqrt N$; the logarithmic rank remainder applies to a
fixed threshold.  The supplied successor's Theorem thm:intro-traces treats even degree two and degree three under individual Artin entireness. General gamma-factor cutoffs are covered by 2612.00155; neither result silently changes this scalar angular Hankel construction.


## Source module: artin_induction_cutoff.tex

**Check and destination.** The induction
corollary passes, with every ramified local factor and the exact conductor.
The two conjugate inducing characters give one theta channel, not two.
The phrase no zero-location hypothesis is literal: the preceding Hecke proof
still uses a classical zero-free-region theorem. Retain the exact induction
normalization in the series.


### An Artin transfer from the Eisenstein field


**Label: sec:artin-induced-cutoff**


The following is a corollary of the fixed-field Hecke theorem.
Artin--Hecke reciprocity, induction of $L$-functions, and the
conductor formula are classical; no additional analytic estimate
for a nonabelian representation is claimed.

Let $K=\mathbb{Q}(\sqrt{-3})$, let $G_F=\operatorname{Gal}(\overline{\mathbb{Q}}/F)$,
and let $\sigma$ be the nontrivial automorphism of $K$.
For a continuous finite-order character $\chi$ of $G_K$, also
write $\chi$ for its primitive Hecke character, using arithmetic
Frobenius so that $\chi(\operatorname{Frob}_{\mathfrak p})
=\chi(\mathfrak p)$ at an unramified prime.
This correspondence and its local-factor compatibility are stated in
Horawa (n.d.), Theorems 4.2--4.3 and Proposition 4.4, pp. 52--53;
Proposition 5.2, p. 56.
Extend ideal values by zero at the conductor primes.
Choose complex conjugation $j$ lifting $\sigma$, put
$\chi^\sigma(g)=\chi(jgj^{-1})$, and suppose

$$
\chi\ne\chi^\sigma,\qquad
 \rho=\operatorname{Ind}_{G_K}^{G_\mathbb{Q}}\chi,\qquad
 q_\rho=3N\mathfrak f_\chi,\qquad c_\rho=2\pi/\sqrt{q_\rho}.
$$

In particular $\chi$ is nonprincipal.

On $L^2((0,\infty),du)$ use the Hankel transform
$\mathcal H_{c_\rho}$ defined above and, for fixed $0<\nu<1$, set

$$
\Pi_{\rho,\Lambda}^{(\nu)}
  =\mathbf1_{[\nu,1]}
   (P_\Lambda\mathcal H_{c_\rho}P_\Lambda
                     \mathcal H_{c_\rho}P_\Lambda),
 \qquad P_\Lambda=\mathbf1_{(0,\Lambda)}.
$$

Summing over nonzero integral ideals of $K$, define the norm-line
theta map and its full Gram image projection by

$$
E_\rho\psi(t)=e^{t/2}\sum_{\mathfrak a\ne0}
                     \chi(\mathfrak a)\psi(N\mathfrak a\,e^t),
 \qquad
 Q_{\rho,\Lambda}^{(\nu)}
     =P_{E_\rho\operatorname{Ran}\Pi_{\rho,\Lambda}^{(\nu)}}.
$$

There is no principal subtraction or constraint in this family.
For the nontrivial zeros $\omega=\beta_\omega+i\gamma_\omega$
of $L_\mathbb{Q}(s,\rho)$, with multiplicities $m_\omega$, put

$$
\mathfrak b_\rho
   =\sum_\omega m_\omega\mu_{\beta_\omega-1/2,\gamma_\omega},
 \quad
 \mathfrak B_\rho(h)=\int H(i\tau)\,d\mathfrak b_\rho(\tau),
 \quad
 \mathfrak W_\rho(h)=\sum_\omega m_\omega H(\omega-1/2).
$$

Here $H(z)=\int h(t)e^{zt}dt$ and $\mu_{a,\gamma}$ is the
probability measure of Section [sec:harmonic]: its density is
$|a|/(\pi((\tau-\gamma)^2+a^2))$ when $a\ne0$, and it is
$\delta_\gamma$ when $a=0$.


#### Corollary — The cutoff for quadratic-induced Artin functions


**Label: cor:artin-induced-cutoff**


The representation $\rho$ has finite image, is irreducible of
dimension two, has Artin conductor $q_\rho$, and satisfies


**Label: eq:artin-induced-L**

$$
L_\mathbb{Q}(s,\rho)=L_K(s,\chi)
$$

with every finite Euler factor, including the ramified factors.
This function is entire. Its real-place gamma factor is
$\Gamma_\mathbb{R}(s)\Gamma_\mathbb{R}(s+1)=\Gamma_\mathbb{C}(s)$, where
$\Gamma_\mathbb{R}(s)=\pi^{-s/2}\Gamma(s/2)$ and
$\Gamma_\mathbb{C}(s)=2(2\pi)^{-s}\Gamma(s)$.

Replacing $\chi$ by $\chi^\sigma$ leaves the raw selection,
theta map, and projection $Q_{\rho,\Lambda}^{(\nu)}$ unchanged.
For every fixed $\rho$ in this family, fixed $0<\nu<1$, and
$h\in C_c^\infty(\mathbb{R})$,


**Label: eq:artin-induced-trace**

$$
\lim_{\Lambda\to\infty}
 \left(2\log\Lambda\,h(0)
      -\operatorname{Tr}(Q_{\rho,\Lambda}^{(\nu)}V(h))\right)
                         =\mathfrak B_\rho(h).
$$

The threshold $\nu=1/2$ is included, and
$\operatorname{rank}\Pi_{\rho,\Lambda}^{(\nu)}
\sim2c_\rho\Lambda/\pi$.

Put $L=\log\Lambda$, $S_L=\mathbf1_{[-L,L]}$, and let
$(z_{i,\Lambda})$ be an orthonormal basis of the theta image.
The nonnegative measures


**Label: eq:artin-induced-measures**

$$
d\mu_{\rho,\Lambda}(\tau)=
 \left(2L-\sum_i|\widehat{S_Lz_{i,\Lambda}}(\tau)|^2\right)
                                      \frac{d\tau}{2\pi}
$$

converge to $\mathfrak b_\rho$ on every Schwartz test.
For some $C,A$ depending on $\rho,\nu$, their masses on
$[T-1,T+1]$ are at most $C(1+|T|)^A$, uniformly for all
sufficiently large $\Lambda$ and all real $T$.
No zero-location, simplicity, or separation hypothesis is used.

If $L_\mathbb{Q}(s,\rho)$ is zero-free for $\Re s>\theta$,
$1/2\leq\theta<1$, put $\delta=\theta-1/2$. Then


**Label: eq:artin-induced-band**

$$
|\mathfrak B_\rho(h)-\mathfrak W_\rho(h)|
       \leq2\delta\mathcal N_\delta(h)Z_{2,\rho},
 \qquad
 Z_{2,\rho}=\sum_\omega\frac{m_\omega}{1+\gamma_\omega^2}
                  \ll_K\log(2+q_\rho),
$$

with $\mathcal N_\delta$ from Theorem [thm:band-bound].
By [eq:artin-induced-trace], this bounds the deviation of
the uncompressed trace limit from $\mathfrak W_\rho$.


**Proof.**

The intersection $\ker\chi\cap j(\ker\chi)j^{-1}$ is open and
normal in $G_\mathbb{Q}$, so the induction factors through a finite group.
In the two coset lines its restriction to $G_K$ is
$\chi\oplus\chi^\sigma$, and $j$ exchanges these lines.
Since the characters differ, some element has distinct
eigenvalues on the two lines. Any invariant line must be one
of them, which contradicts the exchange. This proves
irreducibility and dimension two.

Artin induction gives [eq:artin-induced-L] prime by prime
(Horawa, n.d., Theorem 5.10 and Lemma 5.12, pp. 59--61).
Explicitly, write $W_\rho$ for the representation space,
$I_p$ for inertia at a rational prime $p$, and
$\operatorname{Frob}_p$ for arithmetic Frobenius modulo inertia.
The local assertion is

$$
\det(1-p^{-s}\rho(\operatorname{Frob}_p)\mid W_\rho^{I_p})^{-1}
   =\prod_{\mathfrak p\mid p}
                 (1-\chi(\mathfrak p)(N\mathfrak p)^{-s})^{-1}.
$$

Inertia invariants remove a factor exactly when the inducing
character is ramified there. An unramified character at the
prime above three still contributes its degree-one factor;
ramification of $K/\mathbb{Q}$ does not delete it.
The conductor induction formula
(Horawa, n.d., Proposition 5.58(2), p. 78) gives
$\operatorname{cond}(\rho)=|D_K|N\mathfrak f_\chi=q_\rho$,
where $D_K=-3$ is the field discriminant.
The nonprincipal Hecke function is entire.

The two eigenvalues of $j$ are $+1,-1$.
Gamma duplication consequently gives the standard completion

$$
q_\rho^{s/2}\Gamma_\mathbb{R}(s)\Gamma_\mathbb{R}(s+1)L_\mathbb{Q}(s,\rho)
                =2c_\rho^{-s}\Gamma(s)L_K(s,\chi).
$$

The constant two does not change the functional equation or
zero divisor, and $c_\rho$ is exactly the Hankel parameter.

On ideals $\chi^\sigma(\mathfrak a)=\chi(\sigma\mathfrak a)$.
Conjugation preserves norms and conjugates conductors, so
reindexing the theta sum gives $E_{\chi^\sigma}^K=E_\chi^K$.
Their raw selections and full Gram projections are identical.
Thus one representative of the orbit $\{\chi,\chi^\sigma\}$
represents the Artin factor; summing both sectors counts it twice.

The normalized idele norms satisfy
$|N_{K/\mathbb{Q}}x|_\mathbb{Q}=|x|_K$. The inherited variable is therefore the
absolute norm $r$, with $t=\log r$ and Haar measure $dr/r$.
There is no rescaling of $t$ by two: the single norm channel
has leading term $2\log\Lambda$, not $4\log\Lambda$.

The zeros in [eq:artin-induced-L] coincide with full
multiplicity, and the defined projection is precisely the
Hecke projection of Theorem [nh:theorem]. That theorem
proves the trace and measure assertions and the polynomial
mass bound. Bessel's inequality also gives the pointwise
positivity in [eq:artin-induced-measures].
There are no principal polar coordinates because $\chi\ne1$.
The unitary functional equation and coefficient conjugation
reflect a zero $\omega$ to $1-\overline\omega$; this does not
require $\chi^\sigma=\overline\chi$.
The half-plane thus confines the divisor to width $\delta$.
Theorem [thm:band-bound] and Corollary [cor:hecke-band]
give [eq:artin-induced-band].

$\square$


This is a degree-two Galois representation, not a nonabelian
character of the abelian group $C_\mathbb{Q}$. Its cutoff is inherited
from the $K$-Hecke norm channel; no $\rho$-isotypic component
of a $C_\mathbb{Q}$ representation is constructed.
The cubic Kummer example above is an instance: its $S_3$
permutation representation is $1\oplus\rho$, so its irreducible
Artin factor has degree two despite the cubic field.
This direct norm-variable identification is a subcase of
Corollary [hnew:odd-artin], which also covers the odd
two-dimensional representations not induced from this field.

Even two-dimensional representations have different archimedean factors.
An index-two character induction cannot represent an irreducible degree-three
representation. These algebraic distinctions remain valid. The supplied
successor, connes_prolate_artin_GLn/main_results.tex, Theorem
thm:intro-traces, now gives the corresponding even degree-two and degree-three
cutoff limits under entireness of the individual Artin function; its subsequent
holomorphy theorems identify unconditional cases. The new paper 2612.00155 gives
general gamma-factor cutoffs with smooth time edges, and sharp edges under (M).
These facts replace the original blanket assertion that every such cutoff
estimate remains to be proved. The exact matrix normalization comparison below
is still necessary for any prescribed matrix family.


## Source module: programme.tex

**Check and destination.** The two elementary propositions
pass. The unnumbered abelian Tate-normalized category argument also passes,
using Borger (2009), Theorem 0.1 and Corollary 6.2. The supplied prolate,
parity and simplicity statements are cited by their exact source labels; they
do not establish the missing spectral ratio or simplicity. Retain these
consequences and construction-specific limitations.


### Consequences for the spectral and geometric programmes

This section separates consequences of the zero measure from statements
about an individual eigenvector, a cohomology group, or an automorphic
representation. Those objects require different comparisons.


### Zeta cycles and the lowest vector

The characterization of zeta cycles in
Connes and Consani (2023), Theorem 1.1, p. 4, and Theorem 6.4, pp. 52--53
concerns the zeros on the critical line. The verified Riemann hypothesis
makes that set the complete set of nontrivial zeta zeros. This deduction
does not give their simplicity or recover their multiplicities from
membership in the set of cycles. Likewise, the spectral counting
asymptotic of Connes and Moscovici (2021), Theorem 6.1, p. 13 remains a counting
asymptotic; identifying its individual eigenvalues requires a separate
operator comparison.

Connes et al. (2025), Theorem 5.10, p. 23 prove a more specific finite
statement. If the lowest eigenvalue of their finite Weil matrix is
simple and its eigenvector $\xi_N$ is even, then the rank-one
perturbation of the scaling generator is self-adjoint for the
quotient metric, and its regularized determinant is
$-i\lambda^{-iz}\widehat\xi_N(z)$ in their normalization. In
particular, the zeros of that transform are real. The theorem already
proves this implication. Neither the Riemann hypothesis nor a trace
limit removes its hypotheses about the lowest eigenvector. The same
paper explicitly lists eventual simplicity, evenness, and approximation
of that vector among its missing steps (p. 32).

Here is the exact elementary estimate needed for the first of those
steps. For $L>0$, let $\mathcal A_L$ be a nonnegative self-adjoint
operator with compact resolvent on $L^2(-L,L)$, commuting with
reflection and complex conjugation. Write its eigenvalues, with
multiplicity, as $a_1(L)\leq a_2(L)\leq\cdots$, and let $q_L$ be its
closed quadratic form. These hypotheses apply to the localized Weil
form after the Riemann hypothesis. All functions are extended by zero.


#### Proposition — The ground-vector estimate


**Label: prop:ground-vector-ratio**


Let $v_L$ be a real even unit vector in the form domain, and suppose
that $a_2(L)>0$. If $r_L=q_L(v_L)/a_2(L)<1$, the lowest eigenspace
is simple and even. Its real unit vector $u_L$, chosen with
$\langle u_L,v_L\rangle>0$, satisfies

$$
1-|\langle u_L,v_L\rangle|^2\leq r_L,
 \qquad \|u_L-v_L\|_2^2\leq2r_L.
$$

Consequently, if $v_L\to K/\|K\|_2$ and $r_L\to0$, then
$u_L\to K/\|K\|_2$ in $L^2(\mathbb{R})$.


**Proof.**

The minimum principle gives $a_1(L)\leq q_L(v_L)<a_2(L)$, so the
lowest eigenvalue is simple. If its eigenvector were odd, the even
vector $v_L$ would be orthogonal to it and would have quotient at least
$a_2(L)$, a contradiction. Expansion in an orthonormal eigenbasis
gives
$q_L(v_L)\geq a_2(L)(1-|\langle u_L,v_L\rangle|^2)$.
The phase can be chosen real and positive. For $0\leq b\leq1$,
$2(1-b)\leq2(1-b^2)$, proving the norm bound. The last assertion
follows by the triangle inequality.

$\square$


For the Riemann kernel $K$, normalized by
$\widehat K(z)=\Xi(z)=\xi(1/2+iz)$, the prolate trial construction
has the estimate

$$
q_{\log\lambda}(v_\lambda)
       \ll_\varepsilon\lambda^{9+\varepsilon}e^{-4\pi\lambda^2}.
$$

Thus a sufficient, still open, lower bound is


**Label: eq:ground-second-eigenvalue-gate**

$$
a_2(\log\lambda)\geq c\lambda^{9+\alpha}e^{-4\pi\lambda^2}
 \quad\text{for some }c,\alpha>0\text{ and all sufficiently large }\lambda.
$$

This is a lower bound on the second eigenvalue of the Weil operator,
not a bound on the concentration eigenvalues of the raw prolate
operator. The trace formula proved above supplies neither
[eq:ground-second-eigenvalue-gate] nor the weaker condition
$r_\lambda\to0$. The known odd trial vector bounds
$a_2(\log\lambda)\ll_\varepsilon
\lambda^{13+\varepsilon}e^{-4\pi\lambda^2}$, so a power lower bound
of the displayed form must have $\alpha\leq4$. These trial estimates
are the propositions ``Leakage controls the original trial'' and
``An odd prolate competitor'' in
Zeta and L-functions Workbench (2026a), section ``The prolate trials and their Rayleigh upper bounds''.

There is a further distinction between $L^2$ convergence and entire
convergence of Fourier transforms on expanding intervals. The former
does not imply the latter by the Cauchy--Schwarz inequality: evaluation
at a nonreal point incurs a factor growing exponentially with $L$.
For the finite Weil determinants one instead has real-rooted polynomial
approximants. The convergence theorem of
Clunie and Kuijlaars (1994), Corollary 1.3, p. 110, applied after
a diagonal polynomial approximation, upgrades convergence in measure
on a real interval where $\Xi\ne0$ to local uniform entire convergence.
This route still requires $r_\lambda\to0$ and the finite determinant
hypotheses. Write $a_e(L)$ and $a_o(L)$ for the even and odd minima.
The proposition ``A subsequence criterion for simplicity'' in
Zeta and L-functions Workbench (2026a), section ``The lowest Weil eigenvector and the simplicity question'' shows that even a subsequence with
$r_\lambda\to0$ would force simplicity of all zeta zeros: along
that sequence $a_e/a_o\leq r_\lambda$, so the fixed relative odd
gap identifies the limiting normalized transform with the product
over distinct zeros, whereas the $L^2$ limit identifies it with
$\Xi/\Xi(0)$. The two products can agree only when every
multiplicity is one. The trace limit alone proves no such ratio assertion.

A different sufficient condition uses the even and odd minima
$a_e(L)$ and $a_o(L)$. Its quantitative hypothesis is


**Label: eq:relative-odd-gap**

$$
a_e(L)<a_o(L),\qquad
 1-a_e(L)/a_o(L)\geq\kappa>0
 \quad\text{eventually}.
$$

In the Weil Hilbert space, write the compressed primitive and the
compact inclusion operator in parity blocks as

$$
C_L=\begin{pmatrix}0&X_L^*\\X_L&0\end{pmatrix},\qquad
 T_L=\begin{pmatrix}T_{L,+}&0\\0&T_{L,-}\end{pmatrix},\qquad
 S_\pm=I-a_e(L)T_{L,\pm}.
$$

The quotient primitive is represented by

$$
B_L=\begin{pmatrix}
 0&S_+^{1/2}X_L^*S_-^{-1/2}\\
 S_-^{-1/2}X_LS_+^{1/2}&0
 \end{pmatrix}.
$$

The fixed lower bound on $S_-$ in
[eq:relative-odd-gap] is the estimate that controls this
comparison. Its known consequence is convergence to the product
$\prod_{\gamma>0,\ \mathrm{distinct}}(1-z^2/\gamma^2)$.
This is the proposition ``The parity comparison'' in the same
section of Zeta and L-functions Workbench (2026a).
Identification with $\Xi(z)/\Xi(0)$ additionally requires simplicity.
An abstract compact example satisfying the rank-one commutator
identity but with diverging $\|B_L\|$ shows why the commutator alone
does not supply this estimate
(Zeta and L-functions Workbench, 2026b, proposition ``Exact commutator without uniform comparison''). It is not a counterexample for the
Weil operator. None of these conditional assertions is changed by
the scalar trace limit.


### Effective cohomology and a positive Hilbert defect

There is a precise elementary part of the analogy with a finite-field
trace formula. An effective cohomological remainder is the trace on
an honest vector space, with positive integer algebraic multiplicities.
It need not be a positive functional on a star algebra.


#### Proposition — Power traces and effectivity


**Label: prop:effective-power-traces**


Let $F$ be an endomorphism of a finite-dimensional complex vector
space. If $|\operatorname{Tr} F^n|\leq CB^n$ for every integer $n\geq1$, with
$B>0$, then every eigenvalue of $F$ has absolute value at most $B$.
This conclusion does not imply that $F$ is semisimple or that it
admits a faithful positive realization with a prescribed adjoint.


**Proof.**

For sufficiently small $|z|$, Jordan normal form gives

$$
\sum_{n\geq1}\operatorname{Tr}(F^n)z^n
     =\sum_{\lambda\ne0}m_\lambda\frac{\lambda z}{1-\lambda z}.
$$

The coefficient bound makes the left side holomorphic on
$|z|<B^{-1}$. If $|\lambda|>B$, the right side has a pole at
$z=\lambda^{-1}$; its multiplicity $m_\lambda$ is a positive integer,
so that pole cannot cancel with a different eigenvalue. This is a
contradiction. For the second assertion, take a nonzero nilpotent
$3\times3$ Jordan matrix $N$ and $F=c\exp N$, $c\ne0$.
Then $\operatorname{Tr}(F^n)=3c^n$ although $F$ is not semisimple. In the algebra
$\mathbb{C}[N]$, prescribe $N^*=N$. The ordinary trace gives
$\operatorname{Tr}(a^*a)=3|a_0|^2$ for $a=a_0+a_1N+a_2N^2$, so this positive
functional is not faithful: $\operatorname{Tr}(N^*N)=0$ although $N\ne0$.
More generally, a Hilbert-space star representation sends $N$ to
a self-adjoint nilpotent operator, which is zero by the spectral
theorem. Such a representation cannot be faithful.

$\square$


Consider a sign-only purity argument in which the cohomological
remainder is realized, after a fixed global sign, on a Gysin kernel
and a tensor power of compactly supported cohomology. This realization
is the hypothesis of the comparison here. Its effective class makes
the preceding power-sum argument possible. A virtual difference of
two representations could cancel equal eigenvalues, and would not
justify that argument without further information. By comparison,
$S_L-S_LQ_\Lambda S_L$ is a positive operator because it is
$S_L(1-Q_\Lambda)S_L$; its positivity is an order statement in a
Hilbert space. Effectivity of a Gysin kernel does not construct this
Hilbert structure, and the analytic defect does not construct a
Gysin map over $\operatorname{Spec}\mathbb{Z}$.

The distinction is consistent with the precise questions in
SGA 6, Exposé XIV, \S6.1--6.4
(Berthelot et al., 1971, pp. 682--685). There the cohomological Riemann--Roch
diagram is conditional on defining the Gysin homomorphism; the text
states the available regularity and purity hypotheses and asks about
the remaining cases. It does not assert a universal Gysin construction
for singular schemes. Transport from a finite-field trace formula
therefore needs both a defined characteristic-zero realization and
the quantitative comparison of its finite sections. The two end
boundaries and the inverse Gram estimate above perform the latter
analytic task; they are not a substitute for the former geometric one.


### The abelian range of Frobenius lifts

For a smooth proper scheme over $\mathbb{Z}[1/N]$ equipped with commuting
Frobenius lifts, Borger's theorem gives abelian Galois action and a
sum of Tate characters $\Q_\ell(-m)$ after a cyclotomic base extension
(Borger, 2009, Theorem 0.1 and Corollary 6.2). Purity in degree
$i$ forces every Tate exponent $m$ to satisfy $2m=i$: evaluate a
good geometric Frobenius that splits in that cyclotomic field, whose eigenvalue
has both absolute value $p^m$ and weight $p^{i/2}$. Thus odd
cohomology vanishes, and the Tate-normalized even cohomology has
finite abelian image. Direct sums, tensor products, duals, and
subquotients preserve that property.

Conversely, a finite abelian rational $\ell$-adic representation
factors through a cyclotomic Galois group. The finite étale
scheme $\operatorname{Spec}\mathbb{Z}[\zeta_N,1/N]$ has commuting good-prime
Frobenius lifts and its degree-zero cohomology is the regular
representation. Maschke's theorem realizes the given representation
as a summand of finitely many copies. Hence this generated category
is exactly the category of finite abelian image representations.
The Dirichlet trace formula applies component by component after
Tate normalization, with the original twists restored by translating
the Mellin variable. This proves no analogous statement for a
nonabelian representation merely by realizing it in degree-zero
cohomology of a finite étale cover.

For example, the standard two-dimensional representation of $S_3$
does not kill its commutator subgroup $A_3$ and is outside this
abelian category. Over $K=\mathbb{Q}(\sqrt{-3})$, however, the extension
$K(\sqrt[3]{269})/K$ is cyclic. At a good prime ideal $\mathfrak p$
of norm $q$, its unique relative Frobenius lift sends
$\sqrt[3]{269}$ to $\zeta_\mathfrak p\sqrt[3]{269}$, where
$\zeta_\mathfrak p\equiv269^{(q-1)/3}\pmod{\mathfrak p}$.
These lifts commute because the deck group is cyclic. This identifies
the relative Hecke character; it does not place its zeros on the line.


### A Godement--Jacquet finite-section question

The theta construction needed beyond $\mathrm{GL}_1$ is already
available. Fix an irreducible cuspidal automorphic representation
$\pi$ of $\mathrm{GL}_n(\mathbb A_\mathbb{Q})$ and a place $v$.
Put $F=\Q_v$, let $\beta$ be a matrix coefficient of $\pi_v$, and
let $\Phi\in\mathcal S(\mathrm M_n(F))$. The local
Godement--Jacquet integral is

$$
Z(s,\Phi,\beta)=\int_{\mathrm{GL}_n(F)}\Phi(g)\beta(g)
                  |\det g|^{s+(n-1)/2}\,dg.
$$

Its determinant-fibre pushforward is

$$
\phi_{\Phi,\beta}(x)=|x|^{n/2}
                  \int_{\det g=x}\Phi(g)\beta(g)\,d_xg.
$$

With compatible quotient measures,
$\int\phi_{\Phi,\beta}(x)|x|^{s-1/2}d^\times x=Z(s,\Phi,\beta)$.
These formulas and their local convergence are given by
Jiang and Luo (2023), Proposition 3.2 and Definition 3.3, pp. 16--17;
archimedean test vectors attaining the local $L$-factor are treated
by Humphries (2025), Theorem 4.23.

On the associated global $\pi$-Schwartz space, Jiang and Luo prove
the Poisson formula

$$
\Theta_\pi(x,\phi)=\sum_{\alpha\in\mathbb{Q}^\times}\phi(\alpha x)
     =\Theta_{\widetilde\pi}(x^{-1},\mathcal F_\pi\phi)
$$

for cuspidal $\pi$ (Jiang and Luo, 2023, Theorem 4.7, p. 27).
Their critical-line quotient theorem has multiplicity limited by
the weight of the chosen Hilbert space
(Jiang and Luo, 2023, Theorem 8.2, p. 50). It is not the all-zero
finite-cutoff formula considered here. Jiang and Li's kernel
characterization of finite-part $L$-zeros is another established
comparison (Jiang and Li, 2024, Theorems 6.9 and 6.13, pp. 34 and 39).

The following finite-section construction makes positivity exact. Its original arbitrary matrix sections must be distinguished from the calibrated harmonic family in the supplied successor. The updated status and exact successor locators are recorded at the start and end of this handoff.

The full matrix construction is retained as the next module.


## Source module: gln_windowed_cutoff.tex

**Check and destination.** All five propositions
pass, including the weighted Moore–Penrose identity, sharp gap constant and
both smoothing-order counterexamples. These are exact finite-scale statements.
The current all-zero family and the counterexample to the original short
window are identified at the start of this handoff; the old open-status
paragraph below is replaced accordingly.


### A positive windowed Godement--Jacquet cutoff


**Label: glnw:section**


There is a concrete positive finite section on the cuspidal automorphic
quotient, provided the projection is formed after the norm window is
applied. This construction has a different normalization from the
unwindowed theta-image projection.

Let $G=\mathrm{GL}_n$, with $n\geq2$, and fix an irreducible
unitary cuspidal representation $\pi$ of $G(\mathbb A_\mathbb Q)$. Use the
Godement--Jacquet determinant pushforward and the $\pi$-theta map
described above. Write $C_\mathbb Q^1$ for the compact norm-one
idele class group, choose a section $x(t)$ of the idele norm with
$|x(t)|=e^t$. Choose compatible quotient measures, with
$C_\mathbb Q^1$ of volume one. The untwisted
norm channel is

$$
E_\pi\phi(t)=\int_{C_\mathbb Q^1}
                   \Theta_\pi(x(t)u,\phi)\,du .
$$

The rapid decay in both norm directions in
Jiang and Luo (2023), Proposition 8.1, p. 49 puts this function
in $L^2(\mathbb R,dt)$. Define the global zeta integral, initially
in its half-plane of absolute convergence, by

$$
Z(s,\phi)=\int_{\mathbb A_\mathbb Q^\times}
               \phi(x)|x|^{s-1/2}\,d^\times x.
$$

For a determinant pushforward this is the global
Godement--Jacquet integral, with the fixed matrix coefficient and
finite-place data understood. Unfolding gives


**Label: glnw:mellin**

$$
\int_{\mathbb R}E_\pi\phi(t)e^{(s-1/2)t}\,dt=Z(s,\phi).
$$

The rapid norm decay and the global continuation extend this equality
to every $s$. The local zeta-integral ideal of
Jiang and Luo (2023), Theorem 2.4(2), p. 10 supplies the usual
$L(s,\pi)$ factor. In particular, wherever the complementary factor is
holomorphic, a zero of $L(s,\pi)$ gives the corresponding full Mellin
jets of $E_\pi\phi$. These are statements about the unwindowed theta
map, not yet about a finite-section limit.

Here is one explicit choice of finite input spaces. On the real matrix
space $\mathrm M_n(\mathbb R)$, of dimension $m=n^2$, use the unitary
Fourier transform with kernel $(2\pi)^{-m/2}e^{-i\operatorname{tr}(X^T\Xi)}$.
Let $T_\Lambda=B_\Lambda=\{X:\|X\|_{\rm F}<\Lambda\}$,
where $\|X\|_{\rm F}^2=\operatorname{tr}(X^TX)$ is the Frobenius norm. The ordinary concentration operator

$$
A_\Lambda^{\rm mat}
  =1_{T_\Lambda}\mathcal F^{-1}1_{B_\Lambda}
                         \mathcal F1_{T_\Lambda}
$$

is positive and trace class, with

$$
\operatorname{Tr} A_\Lambda^{\rm mat}
       =(2\pi)^{-m}|T_\Lambda||B_\Lambda|.
$$

For a fixed $0<\theta<1$, its spectral selection on $[\theta,1]$
has finite rank, at most $\theta^{-1}\operatorname{Tr} A_\Lambda^{\rm mat}$.
Apply to these vectors a composition
$M_{\eta_T}\mathcal F^{-1}M_{\eta_B}\mathcal F$, where the two
multipliers are smooth and compactly supported inside their
respective balls. The resulting vectors are in the matrix Schwartz
space. This composition is used to enter that space; it asserts no
simultaneous exact time and frequency support. Fix the finite-place
Schwartz data and a finite set of matrix coefficients, form the
determinant pushforwards, and then form their theta images. A fixed
finite set of compact-group types may also be imposed on the matrix
selection. The construction remains finite dimensional.

Let $Y_\Lambda:\mathbb C^{N_\Lambda}\longrightarrow
\mathcal H_d=L^2(\mathbb R)\otimes\mathbb C^d$ be the synthesis map
of any such finite set of theta columns. The integer $d$ counts the
chosen coefficient channels; it is not the degree $n$ of the
standard $L$-function. Put

$$
S_L=1_{[-L,L]}\otimes I_d,\qquad
 \widetilde G_{\Lambda,L}=Y_\Lambda^*S_LY_\Lambda,\qquad
 \widetilde Q_{\Lambda,L}
 =S_LY_\Lambda\widetilde G_{\Lambda,L}^{\dagger}
                         Y_\Lambda^*S_L ,
$$

where $\dagger$ denotes the Moore--Penrose inverse. Equivalently,
remove dependent windowed columns and invert their full Gram
matrix. The scale $L=L(\Lambda)$ can be any prescribed positive
function, for example $L=\log\Lambda$; no comparison between matrix
concentration and norm concentration is needed for the next assertion.


#### Proposition — Exact finite-section positivity


**Label: glnw:positive**


The operator $\widetilde Q_{\Lambda,L}$ is the orthogonal projection
onto $\operatorname{Ran}(S_LY_\Lambda)$ and satisfies
$\widetilde Q_{\Lambda,L}\leq S_L$. Hence
$\widetilde D_{\Lambda,L}=S_L-\widetilde Q_{\Lambda,L}$ is an
orthogonal projection. For $a\in C_c^\infty(\mathbb R)$, set
$a^*(t)=\overline{a(-t)}$ and $h=a*a^*$. Then


**Label: glnw:positive-trace**

$$
2Ld\,h(0)
 -\operatorname{Tr}\bigl(\widetilde Q_{\Lambda,L}(V(h)\otimes I_d)\bigr)
 =\bigl\|\widetilde D_{\Lambda,L}
                   (V(a)\otimes I_d)\bigr\|_{\mathrm{HS}}^2
 \geq0.
$$

In particular this defect is positive at each finite scale.


**Proof.**

For a finite-dimensional synthesis map $B$, the operator
$B(B^*B)^\dagger B^*$ is the orthogonal projection onto its range;
this follows directly from a singular-value decomposition.
Apply this to $B=S_LY_\Lambda$. Its range lies in that of $S_L$,
so the two projections are nested and their difference is a
projection. The kernel of $S_L(V(a)\otimes I_d)$ gives

$$
\|S_L(V(a)\otimes I_d)\|_{\mathrm{HS}}^2
        =2Ld\,\|a\|_2^2=2Ld\,h(0).
$$

Since $S_L=\widetilde Q_{\Lambda,L}+\widetilde D_{\Lambda,L}$
is an orthogonal sum, the corresponding Hilbert--Schmidt norms
add in squares. The first summand is
$\operatorname{Tr}(\widetilde Q_{\Lambda,L}(V(h)\otimes I_d))$ because
$V(h)=V(a)V(a)^*$. This proves the formula and justifies all
traces without assigning an infinite trace to an unlocalized
convolution operator.

$\square$


#### Proposition — Realization on the cuspidal quotient


**Label: glnw:quotient**


The construction of Proposition [glnw:positive] is realized
isometrically on the cuspidal subspace of
$G(\mathbb Q)\backslash G(\mathbb A_\mathbb Q)$ generated by the
unitary norm twists of $\pi$, with a fixed finite set of
cuspidal coefficient channels. It does not lie in the single
fixed-central-character representation $\pi$ alone.


**Proof.**

Let

$$
G^1=\{g:|\det g|_{\mathbb A}=1\},\qquad
 X^1=G(\mathbb Q)\backslash G^1 .
$$

For $t\in\mathbb R$, let $a(t)$ have real component
$e^{t/n}I_n$ and finite components $I_n$. It is central and
$|\det a(t)|=e^t$. Each $g\in G(\mathbb A_\mathbb Q)$ has the unique decomposition
$g=a(t)g_1$ with $t=\log|\det g|$ and $g_1\in G^1$.
The product formula puts $G(\mathbb Q)$ inside $G^1$, so this
gives a product decomposition of the automorphic quotient.
Normalize Haar measures so that its measure is $dt\,dx_1$.

Choose orthonormal cuspidal vectors
$e_1,\ldots,e_d\in L^2(X^1)$ from the restriction of the
cuspidal realization of $\pi$. Define

$$
(\mathcal U f)(a(t)g_1)=\sum_{j=1}^d f_j(t)e_j(g_1).
$$

Fubini and orthonormality show that $\mathcal U$ is an isometry
from $\mathcal H_d$. Every proper-parabolic unipotent subgroup
lies in $G^1$ and commutes with the norm section in the required
constant-term calculation. The vanishing of the constant term
of each $e_j$ therefore proves that $\mathcal U f$ is cuspidal.
The identity extends from smooth tensors to their $L^2$ closure.

For the right regular representation $R$, one has

$$
R(a(-s))\mathcal U f=\mathcal U(f(\,\cdot-s)).
$$

Thus $\mathcal U(V(h)\otimes I_d)\mathcal U^*$ is the integrated
norm action on the range of $\mathcal U$. Transport
$S_L$ and $\widetilde Q_{\Lambda,L}$ by this isometry. The first
becomes the norm-window projection with the additional fixed
projection onto $\operatorname{span}\{e_1,\ldots,e_d\}$; the
second is finite rank. Formula [glnw:positive-trace] is
unchanged.

Fourier transformation in $t$ decomposes the norm translations
into unitary characters of $\mathbb R$. Together with the
fixed $G^1$ realization, these are the unitary twists of $\pi$
by powers of $|\det|$. A fixed irreducible representation
with a fixed central character has scalar action of $a(t)$.
It cannot itself contain this regular norm action. The
finite-channel space is also not asserted to be invariant
under all of $G$; only the norm action is used in the trace.

$\square$


#### Proposition — Comparison with the unwindowed projection


**Label: glnw:comparison**


Let $Q_\Lambda$ be the orthogonal projection onto
$\operatorname{Ran}Y_\Lambda$, and suppress the indices.
Then

$$
\widetilde Q=\mathbf1_{(0,\infty)}(SQS),\qquad
 0\leq SQS\leq\widetilde Q\leq S .
$$

Moreover


**Label: glnw:normalization-loss**

$$
\operatorname{Tr}(\widetilde Q-SQS)
  =\operatorname{rank}(SQ)-\operatorname{Tr}(QS)
  \leq\|(1-S)Q\|_{\mathrm{HS}}^2 .
$$

Equality holds in the last inequality when $S$ is injective
on $\operatorname{Ran}Q$.


**Proof.**

The positive finite-rank operator $SQS=(SQ)(SQ)^*$ has range
$\operatorname{Ran}(SQ)=\operatorname{Ran}(SY)$. Its support
projection is therefore $\widetilde Q$, and its eigenvalues
on that range belong to $(0,1]$. This proves the order
identities. Taking traces gives the equality in
[glnw:normalization-loss]. Since
$\operatorname{rank}(SQ)\leq\operatorname{rank}Q$,
the remaining inequality follows from
$\operatorname{rank}Q-\operatorname{Tr}(QS)=\operatorname{Tr}(Q(1-S)Q)$.

$\square$


#### Proposition — Exact normalization criterion


**Label: glnw:exact-normalization**


Put $T=SQS$, $\Delta=\widetilde Q-T$, and let $W$ be bounded.
The Moore--Penrose inverse is zero on $\ker T$. Then


**Label: glnw:inverse-boundary-criterion**

$$
\Delta=T^{\dagger/2}(T-T^2)T^{\dagger/2},\qquad
 \operatorname{Tr}(\Delta WW^*)
   =\|(1-S)QS T^{\dagger/2}W\|_{\mathrm{HS}}^2 .
$$

If $T\geq\kappa\widetilde Q$ for some $\kappa>0$, then


**Label: glnw:window-gap-bound**

$$
\operatorname{Tr}(\Delta WW^*)
 \leq\kappa^{-1}\|(1-S)QS W\|_{\mathrm{HS}}^2 .
$$

The factor $\kappa^{-1}$ is sharp. This gap concerns the norm
window in the unwindowed theta-image metric; it is not the
threshold used in the matrix concentration selection.


**Proof.**

For $C=(1-S)QS$, the projection identities give
$C^*C=T-T^2$. On an eigenvector of $T$ with eigenvalue
$\lambda>0$, the first operator in
[glnw:inverse-boundary-criterion] has eigenvalue
$\lambda^{-1}\lambda(1-\lambda)=1-\lambda$; both sides
vanish on $\ker T$. Taking the finite-rank weighted trace gives
the Hilbert--Schmidt identity. If $\lambda\geq\kappa$, then
$1-\lambda\leq\kappa^{-1}\lambda(1-\lambda)$, proving
[glnw:window-gap-bound]. The rank-one construction below
attains equality when its window eigenvalue is $\kappa$.
Equivalently, if $Z$ is an isometry onto $\operatorname{Ran}Q$,
the gap is $Z^*SZ\geq\kappa\mathbf1_{(0,\infty)}(Z^*SZ)$.

$\square$


#### Proposition — Exterior smoothing does not determine normalization


**Label: glnw:normalization-insufficiency**


There are rank-one projections $Q_j$ and windows $S_j=S_{L_j}$,
$L_j\to\infty$, such that, for every $g,h\in C_c^\infty(\mathbb R)$,


**Label: glnw:left-smoothing-counterexample**

$$
\|V(g)(1-S_j)Q_j\|_{\mathrm{HS}}\to0,\qquad
 \operatorname{Tr}\bigl((Q_j-S_jQ_jS_j)V(h)\bigr)\to0,
$$

but $\operatorname{Tr}((\widetilde Q_j-S_jQ_jS_j)V(a)V(a)^*)$ stays positive
for a fixed $a\in C_c^\infty$. This is possible with the window
eigenvalue identically $1/2$. Without a uniform window gap, even
$\|(1-S_j)Q_jS_jV(g)\|_{\mathrm{HS}}\to0$ does not suffice.
If the fixed Godement--Jacquet data admit a nonzero norm-channel
seed, both obstructions also occur for sequences of theta
columns in the unrestricted matrix Schwartz image, preserving
all full Mellin zero jets of that seed. In the first theta example,
the window eigenvalue tends to $1/2$ and stays bounded away from zero.
No assertion is made that
these sequences belong to the prescribed matrix concentration
sections at $L=\log\Lambda$.


**Proof.**

Choose unit vectors $u,v\in C_c^\infty((-1,1))$, put
$R_j=L_j+3$, and let $M_j\to\infty$. Define

$$
v_j(t)=e^{-iM_jt}v(t-R_j),\qquad
 w_j=\sqrt c\,u+\sqrt{1-c}\,v_j,\qquad 0<c<1,
$$

and let $Q_j$ project onto $\mathbb Cw_j$. The summands are
orthogonal, $S_ju=u$, and $S_jv_j=0$. If $P_u$ projects onto
$\mathbb Cu$, direct calculation gives


**Label: glnw:rank-one-normalization**

$$
S_jQ_jS_j=cP_u,\qquad \widetilde Q_j=P_u,\qquad
 \widetilde Q_j-S_jQ_jS_j=(1-c)P_u.
$$

For every fixed $g\in C_c^\infty$, Plancherel gives

$$
\|V(g)v_j\|_2^2
 =\frac1{2\pi}\int_{\mathbb R}
       |\widehat g(M_j+\eta)|^2|\widehat v(\eta)|^2\,d\eta\to0.
$$

Dominated convergence suffices; Schwartz decay gives arbitrarily
high inverse powers of $M_j$. The rank-one operator identities yield


**Label: glnw:smoothing-order-left**

**Label: glnw:smoothing-order-right**

$$
\begin{aligned}

 \|V(g)(1-S_j)Q_j\|_{\mathrm{HS}}^2
   &=(1-c)\|V(g)v_j\|_2^2,


\\
 \|(1-S_j)Q_jS_jV(g)\|_{\mathrm{HS}}^2
   &=c(1-c)\|V(g)^*u\|_2^2.


\end{aligned}
$$

Also $\|(1-S_j)Q_jV(g)\|_{\mathrm{HS}}^2$ tends to the
right side of [glnw:smoothing-order-right]. Thus the
order of smoothing cannot be interchanged. For fixed compactly
supported $h$, the two cross terms in $\operatorname{Tr}(Q_jV(h))$ vanish
for large $j$ by support separation; its exterior diagonal term
tends to zero by the same Fourier estimate. This proves
[glnw:left-smoothing-counterexample]. In contrast,

$$
\operatorname{Tr}((\widetilde Q_j-S_jQ_jS_j)V(a)V(a)^*)
       =(1-c)\|V(a)^*u\|_2^2,
$$

which is positive when $V(a)^*u\ne0$. Taking $c=1/2$ proves
the first assertion and taking $c=c_j\downarrow0$ proves the
failure without a gap in the right-ordered estimate. The ratio
of this normalization trace to the squared norm in
[glnw:smoothing-order-right], with $g=a$, is exactly $c^{-1}$.

To obtain genuine theta columns, let $f_0=E_\pi\phi\ne0$ be a
seed from the fixed coefficient and finite data, with real matrix
input $\Phi$. Set $\omega_b=\omega_{\pi_\infty}(e^{b/n})$ and

$$
\Phi^{[b]}(X)=e^{-nb/2}\omega_b^{-1}\Phi(e^{-b/n}X).
$$

This preserves the matrix Schwartz space and leaves the finite
data unchanged. Centrality and the substitution
$g=e^{b/n}g'$ in the Godement--Jacquet integral give

$$
Z(s,\Phi^{[b]},\beta)
 =e^{-nb/2}\omega_b^{-1}\omega_b
       e^{b(s+(n-1)/2)}Z(s,\Phi,\beta)
 =e^{b(s-1/2)}Z(s,\Phi,\beta).
$$

The Mellin identity [glnw:mellin] and Fourier uniqueness
therefore give $E_\pi\Phi^{[b]}(t)=f_0(t-b)$, with the
pushforward understood. Rapid decay in both norm directions makes
$\widehat f_0$ entire and nonzero almost everywhere on $\mathbb R$.
The translates of $f_0$ span a dense subspace of $L^2(\mathbb R)$:
if $r$ is orthogonal to all of them, the $L^1$ function
$\widehat r\,\overline{\widehat f_0}$ has identically zero Fourier
transform, so it vanishes almost everywhere and hence $r=0$.

Choose finite linear combinations $f_j$ of these translates with
$\|f_j-w_j\|_2\leq\varepsilon_j=o(\sqrt{c_j})$, using constant
$c_j=c$ in the first example. Each $f_j$ is a theta
column with the same fixed data. After normalization, its
rank-one projection differs from $Q_j$ in trace norm by
$O(\varepsilon_j)$; since $\|S_jw_j\|_2=\sqrt{c_j}$, its
windowed support projection differs from $P_u$ by
$O(\varepsilon_j/\sqrt{c_j})$. These bounds follow by normalizing
the vectors and expanding the difference of their rank-one
projections. They preserve all the asserted limits for bounded
convolutions. Moreover the Mellin transform of $f_j$ is

$$
Z_0(s)\sum_\ell c_{j,\ell}e^{b_{j,\ell}(s-1/2)},
$$

so every full zero jet of the seed remains exact. This density
argument bounds neither the required matrix Schwartz seminorms
nor their relation to a concentration scale; it proves no
membership assertion for the prescribed finite sections.

$\square$


The finite-rank positivity and quotient realization above are exact.
For $W=V(a)\otimes I_d$, the exact normalization discrepancy is the
squared norm in [glnw:inverse-boundary-criterion]. A positive window gap
and right-ordered boundary control suffice; left-smoothed exterior control
alone does not. This is a proved operator distinction, not an assertion that
all later matrix constructions remain open.

For the original regularized matrix-ball construction at $L=\log\Lambda$ and
$n\ge2$, the supplied successor Theorem thm:intro-matrix proves zero local
defect. Hence that window does not give a nonzero all-zero harmonic measure.
The calibrated fixed-harmonic construction of Theorem
thm:intro-general-harmonic-traces does give that limit, including full-image
and windowed normalization. Its detailed hypotheses and exact location are
given at the start of this file. No such conclusion is inferred from
matrix concentration or the quotient isometry alone.


## External prerequisites retained by exact locator

| Label | Original source | Line |
|---|---|---:|
| cor:hecke-band | pro_original/extensions_sections.tex | 138 |
| eq:hankel-trace | pro_original/extensions_sections.tex | 57 |
| eq:hecke-graph | pro_original/hecke_arithmetic_main.tex | 238 |
| eq:hecke-riesz | pro_original/hecke_arithmetic_main.tex | 56 |
| eq:hi-fixed-bulk | pro_original/hecke_local_upper.tex | 375 |
| lem:critical-window-packet | pro_original/local_upper_asymptotic.tex | 146 |
| lem:hecke-halfline-closure | pro_original/hecke_local_upper.tex | 301 |
| lem:hi-allpole-boundaries | pro_original/hecke_local_upper.tex | 654 |
| lem:hi-hankel-cross | pro_original/hecke_local_upper.tex | 199 |
| lem:hi-rectangle | pro_original/hecke_local_upper.tex | 558 |
| prop:complex-concentration | pro_original/extensions_sections.tex | 34 |
| prop:hecke-crude-gram | pro_original/hecke_arithmetic_main.tex | 271 |
| prop:hecke-deep-zero-jets | pro_original/hecke_arithmetic_main.tex | 380 |
| prop:hecke-improper-mellin | pro_original/hecke_arithmetic_main.tex | 133 |
| prop:hecke-principal-graph | pro_original/hecke_assembly.tex | 9 |
| sec:harmonic | pro_original/harmonic.tex | 2 |
| sec:hecke-arithmetic-attempt | pro_original/hecke_arithmetic_main.tex | 2 |
| thm:band-bound | pro_original/harmonic.tex | 199 |
| thm:endpoint-local-criterion | pro_original/local_upper_asymptotic.tex | 21 |
| thm:finite-packet | pro_original/harmonic.tex | 61 |
| thm:hecke-deep-leakage | pro_original/hecke_arithmetic_main.tex | 320 |
| thm:hi-local-limit | pro_original/hecke_local_upper.tex | 345 |
| thm:hi-uniform-mass | pro_original/hecke_local_upper.tex | 741 |

## References

Berthelot, P., Grothendieck, A., & Illusie, L. (Eds.). (1971).
*Théorie des intersections et théor\`eme de Riemann--Roch
(SGA 6)*. Lecture Notes in Mathematics, 225. Springer.
Exposé XIV, \S6, pp. 682--685.

Booker, A. R., Milinovich, M. B., & Ng, N. (2019).
Subconvexity for modular form $L$-functions in the $t$ aspect.
*Advances in Mathematics, 341*, 299--335.
<https://doi.org/10.1016/j.aim.2018.10.037>.

Borger, J. (2009). $\Lambda$-rings and the field with one element.
<https://arxiv.org/abs/0906.3146>.

Chandrasekharan, K., & Narasimhan, R. (1964).
On the mean value of the error term for a class of arithmetical functions.
*Acta Mathematica, 112*, 41--67.
<https://doi.org/10.1007/BF02391764>.

Clunie, J. G., & Kuijlaars, A. B. J. (1994).
Approximation by polynomials with restricted zeros.
*Journal of Approximation Theory, 79*(1), 109--124.
<https://doi.org/10.1006/jath.1994.1116>.

Connes, A., & Consani, C. (2023). Spectral triples and zeta-cycles.
*L'Enseignement Mathématique, 69*(1--2), 93--148.
<https://arxiv.org/abs/2106.01715>.

Connes, A., & Moscovici, H. (2021). Prolate spheroidal operator and
Zeta. <https://arxiv.org/abs/2112.05500>.

Connes, A., Consani, C., & Moscovici, H. (2025). Zeta spectral triples.
<https://arxiv.org/abs/2511.22755>.

Deligne, P. (1974). La conjecture de Weil: I.
*Publications Mathématiques de l'IH\'ES, 43*, 273--307.
<https://doi.org/10.1007/BF02684373>.

Deligne, P., & Serre, J.-P. (1974). Formes modulaires de poids 1.
*Annales scientifiques de l'\'Ecole Normale Supérieure,
Série 4, 7*(4), 507--530.
<https://doi.org/10.24033/asens.1277>.

Hoffstein, J., & Ramakrishnan, D. (1995). Siegel zeros and cusp forms.
*International Mathematics Research Notices, 1995*(6), 279--308.
<https://doi.org/10.1155/S1073792895000225>.

Horawa, A. (n.d.). *L-functions* [Lecture notes].
<https://people.maths.ox.ac.uk/horawa/L-functions.pdf>.
Page locators use the printed pagination.

Humphries, P. (2025). Archimedean newform theory for $\mathrm{GL}_n$.
*Journal of the Institute of Mathematics of Jussieu, 24*(1), 41--116.
<https://doi.org/10.1017/S1474748024000227>.

Jiang, D., & Li, Z. (2024). The Voronoi summation formula for
$\mathrm{GL}_n$ and the Godement--Jacquet kernels.
<https://arxiv.org/abs/2306.02554v4>.

Jiang, D., & Luo, Z. (2023). Certain Fourier operators and their
associated Poisson summation formulae on $\mathrm{GL}_1$.
*Pacific Journal of Mathematics, 326*(2), 301--372.
<https://doi.org/10.2140/pjm.2023.326.301>.
The statement and page locators used here refer to the preprint,
<https://arxiv.org/abs/2108.03566v2>.

Khare, C., & Wintenberger, J.-P. (2009).
Serre's modularity conjecture (I).
*Inventiones mathematicae, 178*(3), 485--504.
<https://doi.org/10.1007/s00222-009-0205-7>.
The statement locators used here refer to the author preprint,
<https://www.math.ucla.edu/ shekhar/papers/results.pdf>.

Thorner, J., & Zaman, A. (2019).
A unified and improved Chebotarev density theorem.
*Algebra & Number Theory, 13*(5), 1039--1068.
<https://doi.org/10.2140/ant.2019.13.1039>.

Zeta and L-functions Workbench. (2026a).
*The simplicity question for the Riemann zeros after Alpöge's theorem*
[Research manuscript, November 23]. Records at <https://github.com/KokunoYumeto/zeta-and-l-functions-workbench>.

Zeta and L-functions Workbench. (2026b).
*The exact rank-one commutator does not supply a shrinking-gap rate*
[Research note, November 23]. Records at <https://github.com/KokunoYumeto/zeta-and-l-functions-workbench>.



## Part III. Multiplicity, moments and divisor shells

### Multiplicity, moments, and divisor shells — complete audited proof module

Model: GPT-6 Astra Pro; reasoning effort: not exposed by runtime.

## Statements, placement, and checks

This module retains every mathematical statement and the complete derivations from `pro_original/extensions_sections.tex`, lines 236–572. The original source itself is not copied as a separate deliverable. The LaTeX below is the mathematical proof handoff, with the shell theorem stated in its unconditional form, the old converse identified as an audited auxiliary fact, and the quartic symbol specified explicitly. The source macros and reference keys are resolved by the common notation and bibliography in the consolidated handoff.

- `prop:multiplicity-positive`: proved. Weighted diagonal trace realization and annihilation of a self-adjoint nilpotent were checked directly. Place: series discussion of multiplicity versus a faithful geometric realization.
- `prop:moment-inertia`: proved. Min–max monotonicity, parity pairing, Schatten convergence, Tonelli's identity, the gap denominator, and congruence of the inertia matrix were checked directly. Place: series comparison with finite arithmetic simplicity certificates; use the corresponding results of `RH_AND_AFTER/ours/papers/zeros_finite_certificates/` rather than claiming a new criterion.
- `thm:two-shell-counts`: proved; the delivered statement is the unconditional smoothed asymptotic. The Euler products, pole cancellation, contour shift, and the original contraction-of-zeros converse were checked directly. Place: subordinate arithmetic comparison, not a prime-by-prime existence theorem.
- Exact finite computation: `scripts/check_shells_moments.py` checks 6,000 Dirichlet-series coefficients, the four quartic-symbol/shell examples, and nine rational finite-dimensional compression instances. These computations corroborate the algebra and counterexamples; the proofs do not depend on sampling.

The terms “under RH” for zeta and primitive Dirichlet functions have been removed from the operative conclusions. No assertion of simplicity, no uniform prime-shell theorem, and no faithful representation of a nonzero self-adjoint jet radical is obtained.

## Complete statements and proofs

```latex
\section{Multiplicity, positive traces, and finite compression moments}
\label{sec:extensions-multiplicity}
Positivity of a scalar zero distribution and faithfulness of a jet
representation impose different conditions, and only the latter
excludes nilpotent zero blocks.

\begin{proposition}[Multiplicity and the jet radical]
\label{prop:multiplicity-positive}
Let real ordinates $\gamma$ have positive integer multiplicities
$m_\gamma$, with $\sum m_\gamma(1+\gamma^2)^{-1}<\infty$.
Then the scalar distribution
\[
 f*f^*\longmapsto\sum_\gamma
                 m_\gamma|\widehat f(\gamma)|^2,
 \qquad f\in C_c^\infty(\R),
\]
is nonnegative, without a simplicity hypothesis. It has a unitary
diagonal realization with $m_\gamma$ copies of each ordinate.
For $m>1$, however, the algebra $\C[\varepsilon]/(\varepsilon^m)$
with $\varepsilon^*=\varepsilon$ has no faithful bounded Hilbert
$*$-representation.
\end{proposition}

\begin{proof}
The series converges by Fourier decay and is a sum of nonnegative
terms. On $\bigoplus_\gamma\C^{m_\gamma}$ let $U(t)$ act by
$e^{i\gamma t}$ on each summand. Integration against a test function
is diagonal, and its trace is the desired multiplicity-weighted sum;
absolute summability proves that it is trace class. In a Hilbert
$*$-representation the image of $\varepsilon$ would be a bounded
self-adjoint nilpotent. The spectral theorem forces it to be zero,
so the representation cannot be faithful. Nevertheless
$a\mapsto m\,a(0)$ is a positive functional on the jet algebra:
it evaluates $a^*a$ as $m|a(0)|^2$ and annihilates its radical.
\end{proof}

Consequently repeated Dedekind zeros do not obstruct scalar Weil
positivity whenever the zeros of that Dedekind zeta function lie on the critical line.
For the abelian, totally real and CM fields covered by the supplied theorems,
this positivity is now a theorem with the exact source scope recorded above. Passing to individual irreducible Artin
representations may separate arithmetic factors, but multiplicity
does not force that passage. Corollary~\ref{hnew:odd-artin} covers
all odd irreducible degree-two Artin functions. The following
specialization identifies directly the cutoff inherited from the
fixed-field Hecke theorem.

% The complete Artin module appears separately in this handoff.

\subsection{Moments and inertia}
Suzuki's operator records each distinct ordinate as one spectral
coordinate \citep[Theorems~1.1--1.2]{suzuki2026}. Its ordinary trace
must therefore be distinguished from the multiplicity-weighted
logarithmic derivative of the completed zeta function. The next
proposition states the resulting comparison as an abstract operator
fact, with all its hypotheses explicit.

\begin{proposition}[Moments and the integer deficit]
\label{prop:moment-inertia}
Let $0<\gamma_1<\gamma_2<\cdots$ tend to infinity, let $m_j\geq1$
be integers, and assume $\sum_jm_j\gamma_j^{-2}<\infty$.
Let $C$ be a self-adjoint Hilbert--Schmidt operator with simple
nonzero eigenvalues $\pm1/\gamma_j$. Suppose a unitary involution $J$
satisfies $JCJ=-C$, and finite-rank orthogonal projections $P_N$
increase strongly to $I$ and commute with $J$. Set
\[
 C_N=P_NCP_N,\qquad
 S_k=2\sum_jm_j\gamma_j^{-2k},\qquad
 D_{N,k}=S_k-\Tr C_N^{2k},\quad k\geq1.
\]
Then $D_{N,k}\geq0$, it decreases with $N$, and
\begin{equation}\label{eq:moment-excess-limit}
 \lim_ND_{N,k}=2\sum_j(m_j-1)\gamma_j^{-2k}.
\end{equation}
Define
\[
 n(T)=\sum_{\gamma_j\leq T}m_j,
 \qquad \iota_N(T)=\#\{\lambda>1/T:
                  \lambda\text{ is an eigenvalue of }C_N\}.
\]
Eigenvalues in $\iota_N(T)$ are counted with their multiplicities.
At a height $T$ different from every $\gamma_j$,
$\iota_N(T)$ increases to $\#\{j:\gamma_j<T\}$. Moreover
\begin{equation}\label{eq:moment-inertia-integral}
 D_{N,k}=4k\int_0^\infty
                [n(t)-\iota_N(t)]t^{-2k-1}\,dt.
\end{equation}
If $\gamma_-$ is the largest ordinate below such a $T$, then
\begin{equation}\label{eq:moment-gap-deficit}
 n(T)-\iota_N(T)
    \leq\frac{D_{N,k}}
                  {2(\gamma_-^{-2k}-T^{-2k})}.
\end{equation}
With the inner product conjugate-linear in its first argument,
any basis $(v_j)$ of $P_N\mathcal H$ defines
$G_N=(\langle v_i,v_j\rangle)_{i,j}$ and
$H_N=(\langle v_i,Cv_j\rangle)_{i,j}$. Then
$\iota_N(T)=\operatorname{ind}_+(TH_N-G_N)$.
\end{proposition}

\begin{proof}
Write $\lambda_j=1/\gamma_j$ in decreasing order and list the
positive eigenvalues $\mu_{N,j}$ of $C_N$ in decreasing order,
appending zeros. Min--max gives $0\leq\mu_{N,j}\leq\lambda_j$
and monotonicity under nested compression. The parity involution
pairs the positive and negative eigenvalues, whence
\begin{equation}\label{eq:moment-defect-decomposition}
 D_{N,k}=2\sum_j(m_j-1)\lambda_j^{2k}
              +2\sum_j(\lambda_j^{2k}-\mu_{N,j}^{2k}).
\end{equation}
This proves nonnegativity and monotonicity. Approximation of $C$
by a finite-rank operator and strong convergence of $P_N$ show
$C_N\to C$ in Hilbert--Schmidt norm. In the telescoping identity
for $C_N^{2k}-C^{2k}$, place the difference and one other factor
in Hilbert--Schmidt norm and the remaining factors in operator
norm. The inequality $\|AB\|_1\leq\|A\|_2\|B\|_2$ proves
trace-norm convergence and \eqref{eq:moment-excess-limit}.

Only finitely many $\lambda_j$ exceed $1/T$. Since none equals
that threshold, operator-norm convergence puts all of them above
it for large $N$; min--max excludes extra ones. This proves the
count limit. Apply
$\lambda^{2k}=2k\int_{1/\lambda}^\infty t^{-2k-1}dt$
to the full and compressed eigenvalue lists. Tonelli's theorem
applies separately to their nonnegative convergent sums, proving
\eqref{eq:moment-inertia-integral}; the values at isolated
thresholds do not change the integral.

For \eqref{eq:moment-gap-deficit}, put
$r=1/T$, $n_0=\#\{j:\gamma_j<T\}$, and $i=\iota_N(T)$.
For $i<j\leq n_0$ one has $\lambda_j\geq1/\gamma_-$ and
$\mu_{N,j}\leq r$. Each such term in the second sum of
\eqref{eq:moment-defect-decomposition} contributes at least
$2\Delta$, where $\Delta=\gamma_-^{-2k}-T^{-2k}>0$.
Each multiplicity excess below $T$ contributes at least
$2\gamma_-^{-2k}\geq2\Delta$ in the first sum. Discarding the
other nonnegative terms gives
$D_{N,k}\geq2\Delta[n(T)-i]$. Finally, congruence by
$G_N^{-1/2}$ transforms $TH_N-G_N$ into the matrix of
$TC_N-I$ in an orthonormal basis. Sylvester's law of inertia
proves the matrix assertion.
\end{proof}

Put $\xi(s)=\tfrac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)$ and
$\Xi(z)=\xi(1/2+iz)$. By the RH theorem of Alp\"oge, its paired Hadamard product gives
$S_k=-2k[z^{2k}]\log(\Xi(z)/\Xi(0))$ with these arithmetic
multiplicities. Formula \eqref{eq:moment-excess-limit} can be
positive even when every zero is on the line, whereas
$\mathfrak B-\mathfrak W$ then vanishes. The defects are therefore
different. Even after subtracting the multiplicity term, a
compressed moment is not generally a linear discarded trace.
Writing $C$ in blocks $\bigl(\begin{smallmatrix}A&B^*\\B&D\end{smallmatrix}\bigr)$
relative to $P$ and $I-P$ gives
\[
 \Tr C^2-\Tr(PCP)^2=2\|B\|_2^2+\|D\|_2^2,
 \qquad
 \Tr((I-P)C^2)=\|B\|_2^2+\|D\|_2^2.
\]
Nor can the gap in \eqref{eq:moment-gap-deficit} simply be omitted.
An operator with eigenvalues $\pm(1+\varepsilon),0,0$ has a
two-dimensional compression with eigenvalues $\pm1$, by choosing
the squared cosine of each compression angle to be
$(1+\varepsilon)^{-1}$. At threshold one the count deficit is one
but the even moment loss is $2((1+\varepsilon)^{2k}-1)\to0$.

\section{A subordinate comparison with divisor shells}
\label{sec:divisor-shells}
The following two Euler products explain what a smoothed shell
count detects, while keeping its all-integer quantifier separate
from a prime-by-prime occupancy assertion.

Let $\eta$ be the nontrivial character modulo three. For $a$ prime
to three, take two residue labels for each positive divisor
$d\mid a$, namely $d$ and $4ad$ modulo three. Let $W(a)$ count
ordered pairs of opposite labels. If $p=4a-3>3$ is prime, these
are the residues of the divisors of $pa$, and every opposite pair
$d,e\mid pa$ gives positive integer denominators
\[
 b=\frac{pa(d+e)}{3e},\qquad
 c=\frac{pa(d+e)}{3d},\qquad
 \frac4p=\frac1a+\frac1b+\frac1c.
\]
Conversely, writing $b=ku,c=kv$ with $(u,v)=1$ in a solution
gives $3kuv=pa(u+v)$; thus $u,v\mid pa$ and $3\mid u+v$.
For composite $4a-3$ the residue-tag definition still specifies
$W(a)$, without asserting that it is a prime shell count.

\begin{theorem}[The two rational counts]
\label{thm:two-shell-counts}
Put $S=\{2,3,5,7\}$. Let $\chi$ be trivial or the cubic character
modulo seven with $\chi(3)=e^{2\pi i/3}$. For $h=1,25$ and
$w\in C_c^\infty((0,\infty))$ define
\[
 H_h(X)=\sum_{\substack{m\equiv1\ (6)\\(m,210)=1}}
               \chi(m)W(hm)w(m/X).
\]
Write $L^{(S)}$ for deletion of Euler factors at $S$, and set
\[
 P(s)=L^{(S)}(s,\chi),\quad Q(s)=L^{(S)}(s,\chi\eta),
 \quad Z(s)=L^{(S)}(2s,\chi^2).
\]
The two Dirichlet series are
\begin{equation}\label{eq:shell-numerators}
 D_1(s)=\frac{(P(s)^2-Q(s)^2)^2}{Z(s)},\qquad
 D_{25}(s)=\frac{9(P(s)^4+Q(s)^4)-2P(s)^2Q(s)^2}{Z(s)}.
\end{equation}
Let $J_h(X)=\operatorname*{Res}_{s=1}
X^s\widehat w(s)D_h(s)$, with
$\widehat w(s)=\int_0^\infty w(t)t^{s-1}dt$.
Unconditionally, using the RH and Dirichlet GRH theorem of Alp\"oge,
\begin{equation}\label{eq:shell-quarter-power}
 H_h(X)=J_h(X)+O_{w,\varepsilon}(X^{1/4+\varepsilon})
 \quad(h=1,25)
\end{equation}
for every such $w$ and every $\varepsilon>0$.
For trivial $\chi$, $J_h$ is $X$ times a polynomial of degree at
most three in $\log X$; for cubic $\chi$ it is zero.
\end{theorem}

\begin{proof}
Put $\tau(m)=\sum_{d\mid m}1$ and
$b(m)=\sum_{d\mid m}\eta(d)$. When $m\equiv1\pmod3$,
the two labels attached to a divisor have the same sign.
Counting opposite ordered signs gives
$W(m)=2(\tau(m)^2-b(m)^2)$.
Since $(m,5)=1$ and $1+\eta(5)+\eta(5)^2=1$,
\[
 W(25m)=18\tau(m)^2-2b(m)^2.
\]
Divisor complementation gives $b(m)=\eta(m)b(m)$, so its square
already vanishes on $\eta(m)=-1$. At a prime outside $S$, with
$T=\chi(p)p^{-s}$, summing the two elementary geometric series
and their derivatives gives
\[
 \sum_{k\geq0}(k+1)^2T^k=\frac{1-T^2}{(1-T)^4},
 \qquad
 \sum_{k\geq0}\left(\sum_{j=0}^k\eta(p)^j\right)^2T^k
     =\frac{1-T^2}{(1-T)^2(1-\eta(p)T)^2}.
\]
The residue projector $(1+\eta(m))/2$ turns the first global
series into $(P^4+Q^4)/(2Z)$, while the second is $P^2Q^2/Z$.
Substitution proves \eqref{eq:shell-numerators}.

Apply the established critical-line theorem to $L(s,\chi^2)$. Then $1/Z$ is holomorphic
for $\Re s>1/4$, with at most a zero where $Z$ has a pole.
It has polynomial growth on every fixed closed strip strictly
inside this region. Apply the following argument to $L(z,\chi^2)$
in the variable $z=2s$, whose zero-free region is $\Re z>1/2$.
Fix a height $t_0$ and a chain
of disks, of bounded radii and number, joining the point in
question to an absolutely convergent Euler-product line.
Polynomial strip growth makes
$C\log(3+|t_0|)-\log|L(z,\chi^2)|$ positive and harmonic on
these disks for a sufficiently large fixed $C$. Harnack's
inequality, anchored on the Euler-product line, bounds it by
$O(\log(3+|t_0|))$. For the principal character first replace
$L(z,\chi^2)$ by $(z-1)L(z,\chi^2)/(z+1)$ to remove its pole.
The fixed distance to the zero-free boundary controls the chain
uniformly in $t_0$. The finite deleted factors
are nonzero in $\Re s>0$ and have bounded inverses there away
from that boundary. The numerator also has polynomial strip
growth, with a possible pole only at one. Mellin inversion,
rapid vertical decay of $\widehat w$, and shifting the contour
to $\Re s=1/4+\varepsilon$ prove
\eqref{eq:shell-quarter-power} and its stated main term.

\end{proof}
\paragraph{Audit of the original converse (not a new main result).}
The original criterion is mathematically valid; it is retained here only to document
its check. Take the Mellin transform in $X$ with measure
$X^{-s-1}dX$. The sum vanishes for sufficiently small $X$, and
the asserted remainder continues $\widehat w(s)D_h(s)$
holomorphically to $\Re s>1/4$, except for its possible pole at
one. At any specified point choose a nonnegative bump sufficiently
near one that $\widehat w$ is nonzero there. Thus both $D_h$ are
holomorphic throughout that half-plane away from one.

If $L(\rho,\chi^2)=0$ with $1/2<\Re\rho<1$, both numerators
in \eqref{eq:shell-numerators} vanish at $s=\rho/2$. The first
implies $P^2=Q^2$; the second then equals $16P^4$. Hence
$L(\rho/2,\chi)=0$, since deleted Euler factors have no zeros
there. The functional equation produces a zero of
$L(s,\overline\chi)=L(s,\chi^2)$ at $1-\rho/2$.
The map $T(s)=1-s/2$ preserves the open right half of the strip
and satisfies
$T^n(s)=2/3+(-1/2)^n(s-2/3)$.
Any starting point other than $2/3$ would give infinitely many
distinct zeros accumulating at an interior point, which is
impossible for this nonzero meromorphic function.

The fixed point is nonzero. For trivial $\chi$, the alternating
Dirichlet series gives $\zeta(u)<0$ for $0<u<1$.
For the chosen cubic character and real $u>0$, its imaginary
part is $\sqrt3/2$ times
\[
 \sum_{k\geq0}\bigl((7k+3)^{-u}+(7k+4)^{-u}
                  -(7k+2)^{-u}-(7k+5)^{-u}\bigr)<0.
\]
Each term is strictly negative by convexity of $x^{-u}$, and
periodic cancellation justifies the grouped Dirichlet series.
The conjugate character is likewise nonzero at $2/3$.
Functional-equation reflection and coefficient conjugation
exclude left-half zeros as well. This verifies the original converse. The result used by the series is the
unconditional smoothed remainder bound displayed above.

Imposing primality of $4hm-3$ replaces these Euler products by
shifted prime--divisor correlations. It needs an additional
arithmetic estimate. The marked Type~II inputs of
\citet[Lemma~10.2, p.~64; Proposition~10.3, p.~67;
Lemma~12.1, p.~75]{openai2026primitive} supply averaged
replacement estimates. Varying-cofactor arguments use bounded
mark weights and a separate bound for failures to obtain positive
lower proportions of primes in the primitive-root, primitive-point,
and cyclic-reduction problems
\citep[Theorems~1--2]{bhargava2026roots,bhargava2026points,bhargava2026cyclic}.
These quantifiers differ from occupation of every shell in a
growing interval for almost every prime, and from simultaneous
failure of an entire menu. A signed rough-sieve identity that
bounds a prime sum plus a composite sum does not bound either
sum separately. At shift three, for example, the four primes
$1009,2689,3529,32089$ have quartic symbols $(3/p)_4$ respectively
$-, -, +, +$, while their shells are respectively occupied,
empty, empty, occupied; the sign alone does not determine
occupancy.

A sufficient uniform upgrade can be stated precisely. For each
remaining prime $p\in[X,2X]$, let $M(p)$ be the nonnegative
integer number of primitive marks in an allowed menu, each
mapped to a solution. It suffices to prove, uniformly outside
an explicit exceptional set $\mathcal E_X$,
\[
 M(p)=A(p)+E(p),\qquad A(p)\geq1+\eta_X,
 \qquad |E(p)|\leq\eta_X,
\]
and either $|\mathcal E_X|<1$ or a separate solution for every
prime in $\mathcal E_X$. Applying this on dyadic intervals and
checking the finite initial range covers all primes. A bound on
mark multiplicity is needed to convert averaged mark mass into
counts of distinct primes or triples; an explicit map from each
positive mark already suffices for existence. No mean or
positive-proportion theorem above supplies this uniform upgrade.

```


## Common reference guide

References in exact LaTeX portions use the keys below. Author–date citations in the converted modules refer to the same bibliography. The complete original proof text is retained; no third-party proof is reproduced.

**bhargava2026cyclic.** Bhargava, M. (2026c, October 24). Cyclic reductions of elliptic curves at a positive proportion of primes. [https://hexagonmath.org/2610.00699v1](https://hexagonmath.org/2610.00699v1).

**bhargava2026points.** Bhargava, M. (2026b, October 16). Rational points on elliptic curves that are primitive modulo a positive proportion of primes. [https://hexagonmath.org/2610.00294v1](https://hexagonmath.org/2610.00294v1).

**bhargava2026roots.** Bhargava, M. (2026a, October 12). Every nonsquare integer not equal to $-1$ is a primitive root modulo a positive lower density of primes. [https://hexagonmath.org/2610.00228v1](https://hexagonmath.org/2610.00228v1).

**booker2019.** Booker, A. R., Milinovich, M. B., & Ng, N. (2019). Subconvexity for modular form $L$-functions in the $t$ aspect. *Advances in Mathematics, 341*, 299--335. [https://doi.org/10.1016/j.aim.2018.10.037](https://doi.org/10.1016/j.aim.2018.10.037).

**boulsane2017.** Boulsane, M., & Karoui, A. (2017). The finite Hankel transform operator: Some explicit and local estimates of the eigenfunctions and eigenvalues decay rates. [https://arxiv.org/abs/1701.04622](https://arxiv.org/abs/1701.04622).

**cubiccontentnotes.** Zeta and L-functions Workbench. (2026c). [Research manuscript on the joint-content tail for the cubic Kummer Hecke function, November 24]. Theorems ``Joint-content tail'' and ``The exact remaining square-root criterion''. Records at [https://github.com/KokunoYumeto/zeta-and-l-functions-workbench](https://github.com/KokunoYumeto/zeta-and-l-functions-workbench).

**hu2026.** Hu, B. (2026). A seven-eighths zero-free half-plane for unitary Weil $L$-functions. [https://hexagonmath.org/2610.00216v2](https://hexagonmath.org/2610.00216v2).

**liu2026.** Liu, B. (2026). Mixed character moments and a zero-free half-plane for unitary Hecke $L$-functions. [https://hexagonmath.org/2611.00741v1](https://hexagonmath.org/2611.00741v1).

**openai2026primitive.** OpenAI. (2026, October 4). Primitive roots for every admissible integer base. [https://github.com/openai/math/tree/main/preprints](https://github.com/openai/math/tree/main/preprints).

**petrowyoung2023.** Petrow, I., & Young, M. P. (2023). The fourth moment of Dirichlet $L$-functions along a coset and the Weyl bound. *Duke Mathematical Journal, 172*(10), 1879--1960. [https://doi.org/10.1215/00127094-2022-0069](https://doi.org/10.1215/00127094-2022-0069).

**suzuki2026.** Suzuki, M. (2026). Spectral convergence associated with Weil's quadratic form. [https://arxiv.org/abs/2610.32704](https://arxiv.org/abs/2610.32704).


## Stable label and dependency index

This index resolves numbered assertions and referenced equations to supplied originals or the new versions. Original locations are locators, not bundled unchanged source files. A referenced rational result has its complete revised proof in the delivered rational source.

| Label | Complete proof location | Original locator |
|---|---|---|
| cor:artin-induced-cutoff | This handoff | pro_original/artin_induction_cutoff.tex:62 |
| cor:hankel-high-theta-tail | This handoff | pro_original/hankel_high_concentration.tex:240 |
| cor:hecke-band | This handoff | pro_original/extensions_sections.tex:138 |
| eq:artin-induced-L | This handoff | pro_original/artin_induction_cutoff.tex:65 |
| eq:artin-induced-band | This handoff | pro_original/artin_induction_cutoff.tex:104 |
| eq:artin-induced-measures | This handoff | pro_original/artin_induction_cutoff.tex:91 |
| eq:artin-induced-trace | This handoff | pro_original/artin_induction_cutoff.tex:78 |
| eq:ground-second-eigenvalue-gate | This handoff | pro_original/programme.tex:70 |
| eq:hankel-high-cutoff | This handoff | pro_original/hankel_high_concentration.tex:22 |
| eq:hankel-high-rank | This handoff | pro_original/hankel_high_concentration.tex:36 |
| eq:hankel-mellin | This handoff | pro_original/extensions_sections.tex:47 |
| eq:hankel-trace | This handoff | pro_original/extensions_sections.tex:57 |
| eq:hecke-band | This handoff | pro_original/extensions_sections.tex:146 |
| eq:hecke-core-mass | This handoff | pro_original/hecke_arithmetic_main.tex:261 |
| eq:hecke-deep-leakage | This handoff | pro_original/hecke_arithmetic_main.tex:325 |
| eq:hecke-graph | This handoff | pro_original/hecke_arithmetic_main.tex:238 |
| eq:hecke-improper-mellin | This handoff | pro_original/hecke_arithmetic_main.tex:136 |
| eq:hecke-lift-tail | This handoff | pro_original/hecke_assembly.tex:59 |
| eq:hecke-natural-extra-image | This handoff | pro_original/hecke_assembly.tex:204 |
| eq:hecke-riesz | This handoff | pro_original/hecke_arithmetic_main.tex:56 |
| eq:hecke-subconvex-input | This handoff | pro_original/hecke_arithmetic_main.tex:220 |
| eq:hecke-tail-endpoint | This handoff | pro_original/hecke_arithmetic_main.tex:207 |
| eq:hecke-vertical-graph | This handoff | pro_original/hecke_assembly.tex:20 |
| eq:hi-allpole-bulk | This handoff | pro_original/hecke_local_upper.tex:664 |
| eq:hi-bulk-distance | This handoff | pro_original/hecke_local_upper.tex:479 |
| eq:hi-cross-errors | This handoff | pro_original/hecke_local_upper.tex:213 |
| eq:hi-endpoint-decomposition | This handoff | pro_original/hecke_local_upper.tex:470 |
| eq:hi-fixed-bulk | This handoff | pro_original/hecke_local_upper.tex:375 |
| eq:hi-hankel-coordinates | This handoff | pro_original/hecke_local_upper.tex:140 |
| eq:hi-lower-polar | This handoff | pro_original/hecke_local_upper.tex:152 |
| eq:hi-principal-boundaries | This handoff | pro_original/hecke_local_upper.tex:450 |
| eq:hi-principal-profiles | This handoff | pro_original/hecke_local_upper.tex:165 |
| eq:hi-principal-residue | This handoff | pro_original/hecke_local_upper.tex:136 |
| eq:hi-radial-diagonalization | This handoff | pro_original/hecke_local_upper.tex:189 |
| eq:hi-remainder | This handoff | pro_original/hecke_local_upper.tex:571 |
| eq:hi-residue-difference | This handoff | pro_original/hecke_local_upper.tex:577 |
| eq:hi-strict-margin-input | This handoff | pro_original/hecke_local_upper.tex:86 |
| eq:hi-theta-graph | This handoff | pro_original/hecke_local_upper.tex:95 |
| eq:hi-uniform-bulk-error | This handoff | pro_original/hecke_local_upper.tex:795 |
| eq:hi-upper-polar | This handoff | pro_original/hecke_local_upper.tex:148 |
| eq:hi-zero-measure | This handoff | pro_original/hecke_local_upper.tex:288 |
| eq:high-extension-hankel | This handoff | pro_original/hankel_high_concentration.tex:85 |
| eq:high-extension-norm | This handoff | pro_original/hankel_high_concentration.tex:46 |
| eq:high-graph-tail | This handoff | pro_original/hankel_high_concentration.tex:53 |
| eq:high-normalized-tail | This handoff | pro_original/hankel_high_concentration.tex:260 |
| eq:high-projection-gap | This handoff | pro_original/hankel_high_concentration.tex:166 |
| eq:high-raw-tail | This handoff | pro_original/hankel_high_concentration.tex:49 |
| eq:high-right-inverse | This handoff | pro_original/hankel_high_concentration.tex:44 |
| eq:high-soft-HS | This handoff | pro_original/hankel_high_concentration.tex:173 |
| eq:moment-defect-decomposition | This handoff | pro_original/extensions_sections.tex:339 |
| eq:moment-excess-limit | This handoff | pro_original/extensions_sections.tex:304 |
| eq:moment-gap-deficit | This handoff | pro_original/extensions_sections.tex:321 |
| eq:moment-inertia-integral | This handoff | pro_original/extensions_sections.tex:316 |
| eq:relative-odd-gap | This handoff | pro_original/programme.tex:110 |
| eq:shell-numerators | This handoff | pro_original/extensions_sections.tex:435 |
| eq:shell-quarter-power | This handoff | pro_original/extensions_sections.tex:443 |
| glnw:comparison | This handoff | pro_original/gln_windowed_cutoff.tex:187 |
| glnw:exact-normalization | This handoff | pro_original/gln_windowed_cutoff.tex:218 |
| glnw:inverse-boundary-criterion | This handoff | pro_original/gln_windowed_cutoff.tex:221 |
| glnw:left-smoothing-counterexample | This handoff | pro_original/gln_windowed_cutoff.tex:254 |
| glnw:mellin | This handoff | pro_original/gln_windowed_cutoff.tex:32 |
| glnw:normalization-insufficiency | This handoff | pro_original/gln_windowed_cutoff.tex:251 |
| glnw:normalization-loss | This handoff | pro_original/gln_windowed_cutoff.tex:196 |
| glnw:positive | This handoff | pro_original/gln_windowed_cutoff.tex:90 |
| glnw:positive-trace | This handoff | pro_original/gln_windowed_cutoff.tex:97 |
| glnw:quotient | This handoff | pro_original/gln_windowed_cutoff.tex:128 |
| glnw:rank-one-normalization | This handoff | pro_original/gln_windowed_cutoff.tex:281 |
| glnw:section | This handoff | pro_original/gln_windowed_cutoff.tex:2 |
| glnw:smoothing-order-left | This handoff | pro_original/gln_windowed_cutoff.tex:295 |
| glnw:smoothing-order-right | This handoff | pro_original/gln_windowed_cutoff.tex:297 |
| glnw:window-gap-bound | This handoff | pro_original/gln_windowed_cutoff.tex:227 |
| hnew:abel-twice | This handoff | pro_original/holomorphic_newform_cutoff.tex:526 |
| hnew:arithmetic | This handoff | pro_original/holomorphic_newform_cutoff.tex:363 |
| hnew:artin-all-primes | This handoff | pro_original/holomorphic_newform_cutoff.tex:1257 |
| hnew:closure | This handoff | pro_original/holomorphic_newform_cutoff.tex:729 |
| hnew:completed | This handoff | pro_original/holomorphic_newform_cutoff.tex:24 |
| hnew:cross | This handoff | pro_original/holomorphic_newform_cutoff.tex:325 |
| hnew:cutoff-algebra | This handoff | pro_original/holomorphic_newform_cutoff.tex:842 |
| hnew:deep-leakage | This handoff | pro_original/holomorphic_newform_cutoff.tex:663 |
| hnew:deep-packets | This handoff | pro_original/holomorphic_newform_cutoff.tex:669 |
| hnew:deep-raw-tail | This handoff | pro_original/holomorphic_newform_cutoff.tex:232 |
| hnew:deep-upper | This handoff | pro_original/holomorphic_newform_cutoff.tex:773 |
| hnew:differential | This handoff | pro_original/holomorphic_newform_cutoff.tex:338 |
| hnew:divisor | This handoff | pro_original/holomorphic_newform_cutoff.tex:367 |
| hnew:dual-reciprocal | This handoff | pro_original/holomorphic_newform_cutoff.tex:812 |
| hnew:endpoint-decomposition | This handoff | pro_original/holomorphic_newform_cutoff.tex:854 |
| hnew:exterior-functional | This handoff | pro_original/holomorphic_newform_cutoff.tex:977 |
| hnew:geometry | This handoff | pro_original/holomorphic_newform_cutoff.tex:198 |
| hnew:gram-bound | This handoff | pro_original/holomorphic_newform_cutoff.tex:659 |
| hnew:gram-deep | This handoff | pro_original/holomorphic_newform_cutoff.tex:657 |
| hnew:gram-definition | This handoff | pro_original/holomorphic_newform_cutoff.tex:71 |
| hnew:graph | This handoff | pro_original/holomorphic_newform_cutoff.tex:370 |
| hnew:height-error | This handoff | pro_original/holomorphic_newform_cutoff.tex:949 |
| hnew:improper | This handoff | pro_original/holomorphic_newform_cutoff.tex:565 |
| hnew:integrated-discrepancy | This handoff | pro_original/holomorphic_newform_cutoff.tex:588 |
| hnew:interior | This handoff | pro_original/holomorphic_newform_cutoff.tex:227 |
| hnew:inverse-column | This handoff | pro_original/holomorphic_newform_cutoff.tex:794 |
| hnew:jet-exterior | This handoff | pro_original/holomorphic_newform_cutoff.tex:580 |
| hnew:jet-kernel | This handoff | pro_original/holomorphic_newform_cutoff.tex:573 |
| hnew:mean-square | This handoff | pro_original/holomorphic_newform_cutoff.tex:373 |
| hnew:measure | This handoff | pro_original/holomorphic_newform_cutoff.tex:83 |
| hnew:mellin-hankel | This handoff | pro_original/holomorphic_newform_cutoff.tex:155 |
| hnew:mertens | This handoff | pro_original/holomorphic_newform_cutoff.tex:368 |
| hnew:natural-functional | This handoff | pro_original/holomorphic_newform_cutoff.tex:974 |
| hnew:natural-packets | This handoff | pro_original/holomorphic_newform_cutoff.tex:1090 |
| hnew:natural-transfer-inputs | This handoff | pro_original/holomorphic_newform_cutoff.tex:1088 |
| hnew:odd-artin | This handoff | pro_original/holomorphic_newform_cutoff.tex:1233 |
| hnew:poisson | This handoff | pro_original/holomorphic_newform_cutoff.tex:162 |
| hnew:raw-mass-graph | This handoff | pro_original/holomorphic_newform_cutoff.tex:215 |
| hnew:raw-smoothed-tail | This handoff | pro_original/holomorphic_newform_cutoff.tex:1133 |
| hnew:riesz | This handoff | pro_original/holomorphic_newform_cutoff.tex:471 |
| hnew:riesz-bound | This handoff | pro_original/holomorphic_newform_cutoff.tex:473 |
| hnew:row-bounds | This handoff | pro_original/holomorphic_newform_cutoff.tex:1019 |
| hnew:row-energy | This handoff | pro_original/holomorphic_newform_cutoff.tex:998 |
| hnew:section | This handoff | pro_original/holomorphic_newform_cutoff.tex:2 |
| hnew:selections | This handoff | pro_original/holomorphic_newform_cutoff.tex:54 |
| hnew:sharp-mellin | This handoff | pro_original/holomorphic_newform_cutoff.tex:562 |
| hnew:smoothed-leakage | This handoff | pro_original/holomorphic_newform_cutoff.tex:1095 |
| hnew:sonine | This handoff | pro_original/holomorphic_newform_cutoff.tex:491 |
| hnew:tail-decomposition | This handoff | pro_original/holomorphic_newform_cutoff.tex:622 |
| hnew:theorem | This handoff | pro_original/holomorphic_newform_cutoff.tex:104 |
| hnew:theta | This handoff | pro_original/holomorphic_newform_cutoff.tex:60 |
| hnew:trace | This handoff | pro_original/holomorphic_newform_cutoff.tex:202 |
| hnew:trace-theorem | This handoff | pro_original/holomorphic_newform_cutoff.tex:120 |
| hnew:trace-transfer | This handoff | pro_original/holomorphic_newform_cutoff.tex:1100 |
| hnew:transform | This handoff | pro_original/holomorphic_newform_cutoff.tex:152 |
| hnew:uniform-mass | This handoff | pro_original/holomorphic_newform_cutoff.tex:776 |
| hnew:variance | This handoff | pro_original/holomorphic_newform_cutoff.tex:204 |
| hnew:weighted-tent | This handoff | pro_original/holomorphic_newform_cutoff.tex:508 |
| lem:critical-window-packet | next_version/2612.00153/paper.tex:1695 | pro_original/local_upper_asymptotic.tex:146 |
| lem:hecke-halfline-closure | This handoff | pro_original/hecke_local_upper.tex:301 |
| lem:hi-allpole-boundaries | This handoff | pro_original/hecke_local_upper.tex:654 |
| lem:hi-hankel-cross | This handoff | pro_original/hecke_local_upper.tex:199 |
| lem:hi-rectangle | This handoff | pro_original/hecke_local_upper.tex:558 |
| lem:local-halfline-closure | next_version/2612.00153/paper.tex:1897 | pro_original/arithmetic_local.tex:93 |
| nh:derivative | This handoff | pro_original/natural_hankel_proof.tex:228 |
| nh:dual-bound | This handoff | pro_original/natural_hankel_proof.tex:321 |
| nh:dual-representative | This handoff | pro_original/natural_hankel_proof.tex:314 |
| nh:extension | This handoff | pro_original/natural_hankel_proof.tex:42 |
| nh:functional | This handoff | pro_original/natural_hankel_proof.tex:285 |
| nh:functional-bound | This handoff | pro_original/natural_hankel_proof.tex:287 |
| nh:leakage | This handoff | pro_original/natural_hankel_proof.tex:461 |
| nh:leakage-bound | This handoff | pro_original/natural_hankel_proof.tex:464 |
| nh:mean-square | This handoff | pro_original/natural_hankel_proof.tex:157 |
| nh:mean-square-bound | This handoff | pro_original/natural_hankel_proof.tex:164 |
| nh:mertens | This handoff | pro_original/natural_hankel_proof.tex:60 |
| nh:mertens-bound | This handoff | pro_original/natural_hankel_proof.tex:67 |
| nh:normalized-extension | This handoff | pro_original/natural_hankel_proof.tex:294 |
| nh:pointwise | This handoff | pro_original/natural_hankel_proof.tex:226 |
| nh:raw-tail | This handoff | pro_original/natural_hankel_proof.tex:398 |
| nh:raw-tail-bound | This handoff | pro_original/natural_hankel_proof.tex:406 |
| nh:row | This handoff | pro_original/natural_hankel_proof.tex:216 |
| nh:row-energy | This handoff | pro_original/natural_hankel_proof.tex:246 |
| nh:section | This handoff | pro_original/natural_hankel_proof.tex:2 |
| nh:theorem | This handoff | pro_original/natural_hankel_proof.tex:644 |
| nh:trace-limit | This handoff | pro_original/natural_hankel_proof.tex:650 |
| nh:trace-transfer | This handoff | pro_original/natural_hankel_proof.tex:607 |
| nh:zero-packet-bound | This handoff | pro_original/natural_hankel_proof.tex:500 |
| nh:zero-packets | This handoff | pro_original/natural_hankel_proof.tex:495 |
| nh:zero-tail-norm | This handoff | pro_original/natural_hankel_proof.tex:559 |
| prop:complex-concentration | This handoff | pro_original/extensions_sections.tex:34 |
| prop:effective-power-traces | This handoff | pro_original/programme.tex:151 |
| prop:ground-vector-ratio | This handoff | pro_original/programme.tex:38 |
| prop:hankel-high-cutoff | This handoff | pro_original/hankel_high_concentration.tex:33 |
| prop:hankel-high-interior | This handoff | pro_original/hankel_high_concentration.tex:208 |
| prop:hankel-interior-approximation | This handoff | pro_original/hankel_cutoff_estimates.tex:170 |
| prop:hankel-raw-estimates | This handoff | pro_original/hankel_cutoff_estimates.tex:98 |
| prop:hankel-selection-size | This handoff | pro_original/hankel_cutoff_estimates.tex:25 |
| prop:hecke-crude-gram | This handoff | pro_original/hecke_arithmetic_main.tex:271 |
| prop:hecke-deep-zero-jets | This handoff | pro_original/hecke_arithmetic_main.tex:380 |
| prop:hecke-improper-mellin | This handoff | pro_original/hecke_arithmetic_main.tex:133 |
| prop:hecke-lattice-poisson | This handoff | pro_original/hecke_arithmetic_main.tex:40 |
| prop:hecke-natural-upper | This handoff | pro_original/hecke_assembly.tex:185 |
| prop:hecke-principal-graph | This handoff | pro_original/hecke_assembly.tex:9 |
| prop:moment-inertia | This handoff | pro_original/extensions_sections.tex:291 |
| prop:multiplicity-positive | This handoff | pro_original/extensions_sections.tex:243 |
| sec:artin-induced-cutoff | This handoff | pro_original/artin_induction_cutoff.tex:2 |
| sec:complex-place | This handoff | pro_original/extensions_sections.tex:2 |
| sec:divisor-shells | This handoff | pro_original/extensions_sections.tex:399 |
| sec:extensions-multiplicity | This handoff | pro_original/extensions_sections.tex:237 |
| sec:hankel-high-concentration | This handoff | pro_original/hankel_high_concentration.tex:2 |
| sec:hankel-selection | This handoff | pro_original/hankel_cutoff_estimates.tex:2 |
| sec:harmonic | next_version/2612.00153/paper.tex:459 | pro_original/harmonic.tex:2 |
| sec:hecke-arithmetic-attempt | This handoff | pro_original/hecke_arithmetic_main.tex:2 |
| sec:hecke-assembly | This handoff | pro_original/hecke_assembly.tex:2 |
| sec:hecke-original-upper | This handoff | pro_original/hecke_local_upper.tex:2 |
| thm:band-bound | next_version/2612.00153/paper.tex:656 | pro_original/harmonic.tex:199 |
| thm:endpoint-local-criterion | next_version/2612.00153/paper.tex:1570 | pro_original/local_upper_asymptotic.tex:21 |
| thm:finite-packet | next_version/2612.00153/paper.tex:518 | pro_original/harmonic.tex:61 |
| thm:hecke-deep-leakage | This handoff | pro_original/hecke_arithmetic_main.tex:320 |
| thm:hi-local-limit | This handoff | pro_original/hecke_local_upper.tex:345 |
| thm:hi-uniform-mass | This handoff | pro_original/hecke_local_upper.tex:741 |
| thm:main-hecke | pro_original/introduction.tex:259 (prerequisite) | pro_original/introduction.tex:259 |
| thm:two-shell-counts | This handoff | pro_original/extensions_sections.tex:421 |

## Check provenance

The targeted readers were /root/number_fields, /root/extensions, /root/gram_audit and /root. The root separately checked NF-MEANS, NF-POLY, NF-ENDPOINT, NF-BAND-2026, the integer derivative convention, the Humphries locator and the supplied successor scopes; /root/gram_audit separately checked the root multiplicity/moment/shell edition. The full check-event register distinguishes these events from inherited checks. Computation outputs corroborate finite identities; they are not proofs of asymptotic theorems or certificates for all zeros.
