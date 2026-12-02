# Review of the principal completion rate and explanatory deltas

**Date:** 25 November 2026.  
**Reviewer:** The fresh targeted upper-bound auditor, continuing with the same inherited model.  
**Outcome:** **PASS: the new rational principal rate follows with the claimed exponent, and the four explanatory deltas are correct. No blocking gap was found.**  
**Scope:** Corollary **cor:polar-rate** at the end of **paper/trace_transfer.tex**, followed by the limited explanatory additions identified by the parent reviewer. No paper file was edited by this reviewer. The previous audit **research/upper_bound_adversarial.md** was left unchanged.

## 1. Audited snapshots

These are SHA-256 hashes of the complete files containing the reviewed additions. The verdict on each explanatory addition concerns the limited locations in Section 7, rather than a fresh audit of its entire file.

| File | SHA-256 | Reviewed content |
|---|---|---|
| paper/trace_transfer.tex | d569345dcb87a0e404a6e23451ee19c542a1de7efb10da3a9a95073fb50a6d00 | Corollary cor:polar-rate, lines 189–242 |
| paper/arithmetic_local.tex | f271902f962dab7acf2edf260af49f29a172b5bbc5098eccbc21a9e284032060 | Explicit principal residual algebra, lines 298–320 |
| paper/hecke_local_upper.tex | 896c4e86768a6cb4c17afb188bd7a1f70a2cce8260f196dc9a28efa8e4b108cd | Explicit principal residual algebra, lines 429–453 |
| paper/unconditional_tightness.tex | c0c682f53d20dd124253764b12a99f0efb8f4909878c5bdc6380358a87db7dba | Polynomial-numerator contour identity, lines 119–136 |
| paper/local_upper_asymptotic.tex | 916d959496f4208c1c139955e01325dc7e40ad2cc7a8a40a39165d2fa43867e6 | Fixed-packet order of limits, lines 123–128 |
| research/upper_bound_adversarial.md | 74d368df226b656ada715202cab6aeaf0ede70b0f9a316b9783ed4ae58ab5b17 | Frozen earlier audit; unchanged |

The initial version of trace_transfer.tex inspected in this review had hash **e5021740e561cc31d5650a5f105c53ea10e6e5fa12ea7fbb993e008eea68ae84**. The only issue reported in that version was a nonblocking ordering ambiguity: the projected coordinate lifts must be ordered as $(r_\Lambda,q_\Lambda)$ for their coordinate matrix to tend to the identity. In the reverse order the limiting matrix is the invertible swap matrix. The parent corrected the wording, and the final audited version explicitly uses $(r_\Lambda,q_\Lambda)$ at lines 230–231.

## 2. Choice of profiles and exact normalization

The coordinate order in the full principal space is

$$
Jf=(E_1f,f(0),If),\qquad If=\int_0^\infty f(u)\,du.
$$

The existence assertions at lines 200–204 are valid. One can choose an even compactly supported bump away from zero and normalize its positive-half-line integral to construct $q$ with $q(0)=0$ and $Iq=1$. For $r$, choose an even smooth Fourier bump supported in a compact subset of $(-1,1)\setminus\{0\}$, with full-line integral one, and take its inverse Fourier transform. The resulting $r$ is even and Schwartz. Fourier inversion gives $r(0)=1$, while

$$
2Ir=\widehat r(0)=0.
$$

For

$$
q_\Lambda(u)=\Lambda^{-1}q(u/\Lambda),
\qquad
r_\Lambda(u)=r(\Lambda u),
$$

direct changes of variable give

$$
q_\Lambda(0)=0,\quad Iq_\Lambda=1,
\qquad
r_\Lambda(0)=1,\quad Ir_\Lambda=0.
$$

There is no missing factor of two: $I$ is the positive-half-line integral, while the full even Fourier transform satisfies $\widehat f(0)=2If$.

With the unitary raw dilation $D_a f(u)=a^{-1/2}f(u/a)$,

$$
q_\Lambda=\Lambda^{-1/2}D_\Lambda q,
\qquad
r_\Lambda=\Lambda^{-1/2}D_{1/\Lambda}r.
$$

The centered principal theta map has the exact covariance

$$
E_1D_a=\tau_{\log a}E_1.
$$

The mean subtraction obeys this covariance as well as the theta sum. Consequently

$$
\|E_1q_\Lambda\|_2=\Lambda^{-1/2}\|E_1q\|_2,
\qquad
\|E_1r_\Lambda\|_2=\Lambda^{-1/2}\|E_1r\|_2.
$$

Thus lines 205–216 give the precise exponent later used in the graph argument. The same scaling gives $\|q_\Lambda\|_2+\|r_\Lambda\|_2=O(\Lambda^{-1/2})$ and the analogous bound in every fixed dilation Sobolev norm.

## 3. Strict margins and the prolate approximation

The principal rational conductor is one, so the raw time radius and Fourier radius are both $\Lambda$. Let $\chi_0$ be a fixed smooth even cutoff, equal to one near zero and supported in $(-b,b)$ for some $b<1$, and write

$$
\widetilde r_\Lambda(u)=\chi_0(u/\Lambda)r(\Lambda u).
$$

On the discarded part, $|\Lambda u|\geq c\Lambda^2$ for a fixed $c>0$. For every fixed derivative order and every $N>0$, Schwartz decay therefore gives an $O_N(\Lambda^{-N})$ bound for the discarded tail in raw $L^2$, in any fixed dilation Sobolev norm, and in raw $L^1$. Ordinary derivatives introduce only fixed powers of $\Lambda$, which are absorbed by taking a stronger Schwartz bound. Derivatives of the smooth cutoff cause the same type of fixed polynomial factors. At zero the cutoff is identically one, so

$$
\widetilde r_\Lambda(0)=1,\qquad
I\widetilde r_\Lambda=O_N(\Lambda^{-N}).
$$

The Fourier transform of the untruncated profile is

$$
\widehat r_\Lambda(\xi)=\Lambda^{-1}\widehat r(\xi/\Lambda),
$$

so its support is contained in $|\xi|\leq b_r\Lambda$ for a fixed $b_r<1$. The smooth truncation destroys exact band support, but its error is superpolynomially small. It therefore preserves the required superpolynomial band-tail estimate. The proof does not need an exact Fourier-support statement for the truncated profile.

The profile $q_\Lambda$ has an exact strict time margin. Its Fourier transform is $\widehat q(\Lambda\xi)$, so its Fourier tail beyond any fixed positive fraction of $\Lambda$ is superpolynomially small, again because the argument there is of order $\Lambda^2$.

Here is an explicit application of the strict-margin operator lemma. Choose its soft cutoff $p$ equal to one on the relevant strict time supports and on the support of $\widehat r$ after normalization. Put

$$
K_\Lambda=P^pB^pP^p.
$$

Uniform boundedness of the soft multipliers on fixed dilation Sobolev spaces, together with the preceding tail estimates, gives

$$
\|K_\Lambda f_\Lambda-f_\Lambda\|_{H_D^s}
=O_N(\Lambda^{-N})
$$

for $f_\Lambda=q_\Lambda$ or $\widetilde r_\Lambda$, each fixed $s$, and every $N$. Lemma **lem:local-prolate-interior** then gives selected approximants with an arbitrarily strong power error in theta graph norm.

If “projects” is read literally as the orthogonal projection $\Pi_\Lambda f_\Lambda$, this is still justified. Decompose

$$
(1-\Pi_\Lambda)f_\Lambda
=(1-\Pi_\Lambda)K_\Lambda f_\Lambda
 +(1-\Pi_\Lambda)(f_\Lambda-K_\Lambda f_\Lambda).
$$

The first term is controlled by the operator lemma. The second is controlled using the superpolynomial error above and the coarse selected-space bound

$$
\|\Pi_\Lambda v\|_{H_D^s}
\leq C_s(1+\Lambda^2)^s\|v\|_2,
\qquad 0<s<1/2.
$$

Its fixed polynomial loss is harmless. The graph exponent $5/16$ is strictly below $1/2$, so the theta multiplier bound converts this to the claimed theta-norm error. No zero-location assumption or arithmetic inverse-Gram estimate is needed for this approximation.

**Outcome for lines 217–224:** valid. The argument remains uniform for the two rescaled families because their fixed profile seminorms and every additional scaling factor have been accounted for.

## 4. Mean and value errors before exact correction

Let $f_\Lambda$ be either $q_\Lambda$ or the smoothly truncated $\widetilde r_\Lambda$, and let $\psi_\Lambda=\Pi_\Lambda f_\Lambda$. Write

$$
F_\Lambda=\psi_\Lambda-f_\Lambda.
$$

For every $M>0$, the preceding section gives $\|F_\Lambda\|_2=O_M(\Lambda^{-M})$ and the same conclusion in the needed theta graph norm.

Both $\psi_\Lambda$ and $f_\Lambda$ are time supported in the raw interval $[0,\Lambda]$ on the positive half-line. Therefore

$$
|IF_\Lambda|
\leq\sqrt{\Lambda}\,\|F_\Lambda\|_2
=O_M(\Lambda^{1/2-M}).
$$

The target mean of the truncated $r$ profile differs from zero by a superpolynomially small amount, as shown in Section 3. Adding that discarded-tail contribution preserves an arbitrarily strong power rate for the error relative to the desired exact mean.

For evaluation, no pointwise continuity of a fractional dilation Sobolev space is assumed. The selected vector has the band extension

$$
w_\Lambda=B_\Lambda(P_\Lambda B_\Lambda P_\Lambda)^{-1}\psi_\Lambda,
\qquad
P_\Lambda w_\Lambda=\psi_\Lambda,\quad
\|w_\Lambda\|_2\leq C\|\psi_\Lambda\|_2.
$$

The selected eigenvalues are bounded below uniformly. Band support gives

$$
\|w_\Lambda'\|_2\leq C\Lambda\|\psi_\Lambda\|_2.
$$

Since $\|\psi_\Lambda\|_2=O(\Lambda^{-1/2})$, its ordinary local derivative has norm $O(\Lambda^{1/2})$. The input profile derivatives satisfy the same coarse estimate:

$$
\|r_\Lambda'\|_{L^2(0,1)}
\leq \Lambda^{1/2}\|r'\|_{L^2(0,\infty)},
$$

while the derivative norm of $q_\Lambda$ is even smaller. Smooth truncation changes nothing near zero. Hence

$$
\|F_\Lambda'\|_{L^2(0,1)}=O(\Lambda^{1/2}).
$$

The ordinary trace inequality yields

$$
\begin{aligned}
|F_\Lambda(0)|^2
&\leq C\|F_\Lambda\|_{L^2(0,1)}
\bigl(\|F_\Lambda'\|_{L^2(0,1)}
      +\|F_\Lambda\|_{L^2(0,1)}\bigr)\\
&=O_M(\Lambda^{1/2-M}).
\end{aligned}
$$

Thus $|F_\Lambda(0)|=O_M(\Lambda^{1/4-M/2})$. Because the raw exponent $M$ was arbitrary, this gives every prescribed power rate for evaluation as well. These are errors in the unnormalized coordinates, which is what the new corollary needs.

**Outcome for lines 224–228:** valid. The $\sqrt{\Lambda}$ loss in integration and the square-root loss in the trace inequality do not weaken the final result: their input errors have arbitrarily strong power rates. For the mean of $r_\Lambda$, the already stated truncation tail must be included; it has the same arbitrary-power property.

## 5. Exact coordinate lifts and the graph norm

Order the selected approximants as $(\psi_{\Lambda,r},\psi_{\Lambda,q})$. Their coordinate matrix is

$$
C_\Lambda=
\begin{pmatrix}
\psi_{\Lambda,r}(0)&\psi_{\Lambda,q}(0)\\
I\psi_{\Lambda,r}&I\psi_{\Lambda,q}
\end{pmatrix}
=I_2+O_N(\Lambda^{-N})
$$

for every fixed $N$. Therefore $C_\Lambda^{-1}$ exists and stays bounded for large $\Lambda$. Right multiplication of the two-column raw operator by $C_\Lambda^{-1}$ produces exact coordinate lifts $f_{\Lambda,1},f_{\Lambda,2}$ with coordinate vectors $e_1,e_2$.

The two original theta columns have norm $O(\Lambda^{-1/2})$, and the projection errors are smaller than every fixed power. A bounded two-by-two correction matrix therefore preserves

$$
\|E_1f_{\Lambda,1}\|_2+\|E_1f_{\Lambda,2}\|_2
=O(\Lambda^{-1/2}).
$$

The constrained theta image is the kernel of the coordinate map inside the full selected image. Consequently its orthogonal complement inside the full image is exactly

$$
\{(X_\Lambda a,a):a\in\mathbb C^2\},
$$

where

$$
X_\Lambda e_j=(1-Q_\Lambda)E_1f_{\Lambda,j}.
$$

Contractivity gives

$$
\|X_\Lambda\|
\leq\|X_\Lambda\|_{\mathrm{HS}}
\leq\left(\sum_{j=1}^{2}\|E_1f_{\Lambda,j}\|_2^2\right)^{1/2}
=O(\Lambda^{-1/2}).
$$

This identifies the two-dimensional complement as a genuine graph, not merely a pair of vectors close to the coordinate plane. It also shows that the strong convergence argument used earlier in Proposition **prop:polar-trace** is not being assigned an unjustified quantitative rate. The new scaled lifts supply the rate directly.

## 6. From graph norm to trace norm and the trace formula

Let $P_{X_\Lambda}$ be the projection onto that graph, and let $P_0=P_{\mathbb C^2}$. Since the graph is orthogonal to the embedded constrained image,

$$
P_\Lambda^{\mathrm{full}}=Q_\Lambda+P_{X_\Lambda}.
$$

For a bounded map $X:\mathbb C^2\to L^2(\mathbb R)$, the graph projection is

$$
P_X=
\begin{pmatrix}
X(I+X^*X)^{-1}X^*&X(I+X^*X)^{-1}\\
(I+X^*X)^{-1}X^*&(I+X^*X)^{-1}
\end{pmatrix}.
$$

The standard two-plane calculation, or this block formula followed by singular-value decomposition of $X$, gives

$$
\|P_X-P_0\|
=\frac{\|X\|}{\sqrt{1+\|X\|^2}}
\leq\|X\|.
$$

The difference has rank at most four. More explicitly, if $s_1,s_2$ are the singular values of $X$, its trace norm is

$$
\|P_X-P_0\|_1
=2\sum_{j=1}^{2}\frac{s_j}{\sqrt{1+s_j^2}}
\leq4\|X\|.
$$

Therefore

$$
\|P_\Lambda^{\mathrm{full}}-Q_\Lambda-P_{\mathbb C^2}\|_1
=O(\Lambda^{-1/2}),
$$

as claimed. For compactly supported smooth $h$, the integrated dilation operator $R(h)$ is bounded: its convolution component is bounded by $\|h\|_1$, and its two scalar components are bounded by the corresponding integrals of $|h(t)|e^{\pm t/2}$. Trace duality gives

$$
\left|
\operatorname{Tr}\bigl[
(P_\Lambda^{\mathrm{full}}-Q_\Lambda-P_{\mathbb C^2})R(h)
\bigr]\right|
\leq
\|P_\Lambda^{\mathrm{full}}-Q_\Lambda-P_{\mathbb C^2}\|_1\|R(h)\|
=O_h(\Lambda^{-1/2}).
$$

This is exactly the error in Proposition **prop:polar-trace**. It is not a claim that the separate convergence of the renormalized theta trace to its zero-side limit has the same rate.

**Outcome for lines 230–241:** valid, including the rank bound, graph conversion, and the stated scope of the quantitative trace error.

## 7. Brief review of the explanatory deltas

### 7.1 Rational principal residual

**Location:** paper/arithmetic_local.tex, lines 298–320.  
**Outcome:** **PASS.**

With $A=P^p$, $B=B^p$, $g=ABA T_L$, and $P_+=1_{t\leq L}$, direct expansion of the three terms gives

$$
R_0=S_LE_1T_L+(P_+-S_L)E_1BAT_L-P_+E_1g.
$$

Hence the residual $S_LE_1T_L-E_1g$ equals $R_0$ minus the lower part of $E_1BAT_L$ and the upper part of $E_1g$. The principal tails are negative, so this produces the two positive displayed terms. The identity $(BAT_L)(0)=g(0)$ follows from $A=1$ at zero. The correction profiles cancel exactly these tails, with lower coefficient $1/2$. The surviving expression is $R_0$ plus the two half-line profile terms. All signs and factors check.

### 7.2 Hecke principal residual

**Location:** paper/hecke_local_upper.tex, lines 429–453.  
**Outcome:** **PASS.**

The same expansion is correct with upper coefficient $r_K$ and lower coefficient $r_K/c$. The normalized profiles have the needed mean and value, so the two tails cancel exactly. No extra coordinate row is introduced. In context, “leaving only” at lines 448–449 refers to the surviving correction terms in addition to $R_0$; the preceding algebra makes this explicit. Wording it as “leaving $R_0$ plus” would be an optional clarity change matching the rational paragraph, but no false equality is asserted in the current text.

### 7.3 Polynomial-numerator contour identity

**Location:** paper/unconditional_tightness.tex, lines 119–136.  
**Outcome:** **PASS.**

The positive sign and counterclockwise orientation are correct. For $z$ outside $\Gamma$,

$$
R_{T,j}(z)=\frac{1}{2\pi i}\int_\Gamma
\frac{w^j}{F_\chi(w)(z-w)}\,dw.
$$

For each principal part $a_m(w-z_k)^{-m}$, the residue of its product with $(z-w)^{-1}$ is $a_m(z-z_k)^{-m}$, including repeated poles. Multiplication by $P(z)$ and subtraction of the zero integral with numerator $P(w)$ give the new displayed formula. The latter integral is holomorphic inside because $P$ cancels every packet zero, with multiplicity. Both resulting sides are polynomials in $z$, so the identity extends everywhere.

The divided-difference polynomial has degree at most $N-1$. Since all shifted roots and contour points are bounded independently of height, its coefficients in powers of $z-T$ have a $C^N$ bound. The contour reciprocal bound then gives $H^{C_j}C^N$. No root-gap denominator appears. Real-pole boundary prescriptions do not invalidate the identity: multiplication by the appropriate factors in $P$ also cancels their possible delta derivatives.

### 7.4 Order of packet limits

**Location:** paper/local_upper_asymptotic.tex, lines 123–128.  
**Outcome:** **PASS.**

The new sentence accurately describes the existing proof. For every fixed packet, the cutoff limit first proves an exact equality between the projected fixed boundary operators. Packet exhaustion is taken only afterwards, using strong convergence of the nested model projections and the Hilbert–Schmidt operators already present. The sentence neither changes the hypotheses nor claims a packet-uniform estimate.

## 8. Final assessment

The principal-rate corollary passes this targeted independent estimate check. Its key point is the use of coordinate-one profiles with raw and theta norms of size $\Lambda^{-1/2}$, not a quantitative version of qualitative density. All losses in projection, integration, evaluation, and coordinate correction can be absorbed by the available arbitrary-power approximation. The finite graph dimension then gives the asserted trace-norm rate.

The four explanatory deltas also pass. They make previously implicit algebra and the order of limits explicit without introducing a stronger unproved input. No modifications were made by this reviewer to the paper or to the frozen earlier audit.
