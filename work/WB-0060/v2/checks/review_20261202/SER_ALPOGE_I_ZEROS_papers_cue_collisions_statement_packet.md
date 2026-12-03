# Statements and definitions for an independent reconstruction

No producing proofs are included. External inputs: Ben Arous–Bourgade, Theorem1.1/Corollary1.2; Forrester–Lebowitz, Theorem1/Section3; Bornemann, Section4 equation(4.1).

```tex
\subsection{A deterministic pair with its full complementary divisor}
An entire function is \emph{real} if it is real on the real axis. For a real entire function of order at most one, write
\[
 f_{-a}(z)=e^{aD^2}f(z),\qquad D=\frac{d}{dz},\qquad a\ge0.
\]
Equivalently, $f_{-a}(z)=\mathbb E f(z+\sqrt{2a}\,V)$ for a standard real Gaussian $V$. Thus $a$ is the magnitude of negative time in the convention $\partial_t f_t=-\partial_z^2f_t$. Order at most one guarantees convergence of this Gaussian transform and its derivatives on compact sets.
\begin{maintheorem}[An isolated pair]\label{thm-cue-isolated-pair}
Let $f$ be real entire of order at most one with real zeros, and let $b-\delta/2,b+\delta/2$ be adjacent simple zeros, where $\delta>0$. Define
\[
 G(z)=\frac{f(z)}{(z-b)^2-\delta^2/4},\quad
 L=G'(b)/G(b),\quad S=\sum_{G(\xi)=0}(b-\xi)^{-2},\quad
 \kappa=\delta^2S.
\]
There is an absolute $\kappa_0>0$ such that every pair with $\kappa<\kappa_0$ has exactly one collision of its two continued zeros during $0\le a\le\delta^2/4$. This collision is double, and
\[
 a_c=\delta^2\left(\frac18+\frac\kappa{32}+O(\kappa^2)\right),
 \qquad z_c=b-2a_cL+O(\delta\kappa^{3/2}).
\]
The constants in these estimates are absolute. The two zeros are real before $a_c$ and form a nonreal conjugate pair afterwards on the stated interval.
\end{maintheorem}
The error in the time depends on the inverse-square mass of every complementary zero. The spatial formula allows the logarithmic drift $L$ to be arbitrarily large. The theorem concerns the two zeros continued from the stated pair, even when other parts of the divisor have their own collisions. Section~\ref{sec-cue-isolated-pair} proves the theorem and compares the time coefficients with the Lehmer-pair bound of \citet[Definition~1 and Theorem~1, pp.~109--110]{csv}.

\subsection{The first and all early CUE collisions}
The \emph{circular unitary ensemble}, abbreviated CUE, is Haar probability measure on the unitary group $U(N)$. Order its eigenangles by
$0\le\theta_1<\cdots<\theta_N<2\pi$ and unwrap them by $\theta_{i+N}=\theta_i+2\pi$. Put
\[
 Z_N(z)=\prod_{i=1}^N2\sin\frac{z-\theta_i}{2},\qquad
 Z_{N,-a}=e^{aD^2}Z_N,\qquad
 \delta_N=\min_i(\theta_{i+1}-\theta_i),
\]
and define the first loss of real zeros by
\[
 A_N=\inf\{a>0:Z_{N,-a}\text{ has a nonreal zero}\}.
\]
Zeros are counted modulo $2\pi$; the divisor is periodic even when the function is antiperiodic. The notation $X_N=O_{\mathbb P}(c_N)$ means that $X_N/c_N$ is bounded in probability. A Poisson point process with intensity $\mu$ has independent Poisson counts of means $\mu(B)$ on disjoint measurable sets $B$ of finite intensity. Point-process convergence below is vague convergence in distribution on bounded time windows, with the circular position in $\mathbb R/(2\pi\mathbb Z)$.
\begin{maintheorem}[First collision and the early collision process]\label{thm-cue-collisions}
For $N\ge2$, almost surely $0<A_N<\infty$. Moreover,
\[
 \frac{8A_N}{\delta_N^2}=1+O_{\mathbb P}(N^{-1/3}),\qquad
 \lim_{N\to\infty}\mathbb P\left(
   \frac{8N^{8/3}A_N}{(72\pi)^{2/3}}>v\right)=e^{-v^{3/2}}
 \quad(v\ge0).
\]
With probability tending to one the first colliding pair starts at the smallest cyclic gap.
For each real double collision, let $a_{N,j}>0$ be its negative-time magnitude and $b_{N,j}$ its circular location. On bounded rescaled time intervals the point process
\[
 \sum_j\delta_{(8N^{8/3}a_{N,j}/(72\pi)^{2/3},\,b_{N,j})}
\]
converges to the Poisson process with intensity
\[
                  \frac32\sqrt v\,dv\,\frac{db}{2\pi}.
\]
With probability tending to one, every collision on such an interval is double, creates one nonreal conjugate pair, and that pair remains nonreal for the rest of the interval. In particular the number of nonreal pairs at rescaled time $v$ converges to $\operatorname{Poisson}(v^{3/2})$.
\end{maintheorem}
The collision time is the square of the extreme-gap scale, up to a controlled relative error. The last assertion is stronger than a first-collision statement: every zero is accounted for throughout the time window, including after some zeros have already left the real axis.

\subsection{An exterior phase and its local signs}
Choose an index $I$ uniformly from $\{1,\ldots,N\}$, independently after choosing the matrix. For fixed $r\in[0,1)$ and an arbitrary real offset $\alpha$, define
\[
 \phi_{N,r}(x)=\Im\sum_{l=1}^N\log(1-r e^{i(x-\theta_l)}),
 \qquad
 W_{N,i}=i-\frac{N\theta_i}{2\pi}-\alpha-
                   \frac{\phi_{N,r}(\theta_i)}\pi,
\]
\[
 \eta_{N,i}=\operatorname{sgn}\sin(\pi W_{N,i}),\qquad
 D_{j,N}=\frac{N(\theta_{I+j}-\theta_I)}{2\pi}.
\]
The logarithm is its power series in $r$. The value of $\operatorname{sgn}$ at zero is immaterial for the limits. Extend $W$ and $\eta$ using the unwrapped angles; they are periodic in the index. The parameter $\alpha$ is distinct from the heat-time magnitude $a$.

Set $k(x)=\sin(\pi x)/(\pi x)$, with $k(0)=1$. The unit-intensity sine process is the determinantal point process whose $m$-point correlation is $\det[k(x_u-x_v)]_{u,v=1}^m$. Its \emph{reduced Palm process at zero} means the process conditioned to have a point at zero, with that point removed. Its kernel is
\[
 K^0(x,y)=k(x-y)-k(x)k(y).
\]
Let $D_j$ be its $j$th point to the right of zero. A point uniform modulo two means Haar probability measure on $\mathbb R/(2\mathbb Z)$.
\begin{maintheorem}[The joint phase and gap limit]\label{thm-cue-labels}
For every fixed positive integer $j$, the pair
$(W_{N,I}\bmod2,D_{j,N})$ converges in distribution to $(V,D_j)$,
where $V$ is uniform modulo two and independent of the $j$th positive
point $D_j$ of the reduced Palm sine process. If
$d_2(v)=\min_{m\in\mathbb Z}|v-2m|$, then
\[
 \lim_{N\to\infty}\mathbb P(\eta_{N,I}=1)=\tfrac12,
 \qquad
 \lim_{N\to\infty}\mathbb E(\eta_{N,I}\eta_{N,I+j})
       =\mathbb E\{1-2d_2(j-D_j)\}.
\]
These limits hold uniformly when $r$ ranges in a fixed compact subset
of $[0,1)$.
\end{maintheorem}
The limiting phase is independent of the local gap, not merely uniform on its own. This is what permits the sign correlation to be calculated. The sign law is independent of the fixed offset $\alpha$ and of $r$ in the stated range. Corollary~\ref{cor-cue-distant-labels} also gives
\[
 \lim_{j\to\infty}\lim_{N\to\infty}
 \mathbb P(\eta_{N,I}=\varepsilon,\eta_{N,I+j}=\varepsilon')=\tfrac14
 \quad(\varepsilon,\varepsilon'\in\{-1,1\}).
\]
This is an iterated limit; no growing-$j$ uniformity in $N$ is asserted.

\subsection{The adjacent agreement probability}
Let $K_s$ be the integral operator with kernel $k(x-y)$ on $L^2(0,s)$, and put
$E(s)=\det(I-K_s)$. This Fredholm determinant is the probability that an interval of length $s$ contains no sine-process point. Define
\[
 A_{\rm adj}=\lim_{N\to\infty}
       \mathbb P(\eta_{N,I}=\eta_{N,I+1}).
\]
\begin{maintheorem}[Adjacent-label agreement]\label{thm-cue-agreement}
The adjacent agreement probability in Theorem~\ref{thm-cue-labels} is
\[
 A_{\rm adj}=1-2\sum_{n\ge1}(-1)^{n+1}E(n).
\]
The series converges absolutely, and rigorous bounds are
\[
 \begin{gathered}
 0.6665466018372107200719020708703781<A_{\rm adj},\\
 A_{\rm adj}<0.6665466018372107200719020708703783.
\end{gathered}
\]
\end{maintheorem}
The enclosure follows from finite determinants and explicit operator-norm error bounds. Its decimal width is not an estimate of an asymptotic or statistical error. The proof in Section~\ref{sec-cue-agreement} gives the exact finite expression, the truncation bounds and the arithmetic precision.

\subsection{Empirical balance in a single matrix}
The fair marginal in Theorem~\ref{thm-cue-labels} concerns one marked
point. The following result controls the proportion actually observed
among all eigenangles of one large matrix.
\begin{maintheorem}[Empirical half proportions]\label{thm-cue-empirical-balance}
Fix $r_0<1$. For each $N$, use the labels above with arbitrary
$0\le r_N\le r_0$ and arbitrary real offsets $\alpha_N$.
Almost surely no label is zero. There is a constant $C_{r_0}$,
independent of $N,r_N,\alpha_N$, such that, for $N\ge3$,
\begin{equation}\label{eq-cue-empirical-rate}
 \mathbb E\left[\left(\frac1N\sum_{i=1}^N\eta_{N,i}\right)^2\right]
                         \le C_{r_0}N^{-2/\pi^2}.
\end{equation}
In particular, for the observed positive-label fraction
$L_N=N^{-1}\#\{i:\eta_{N,i}=1\}$,
\[
 \mathbb E(L_N-1/2)^2\le\frac{C_{r_0}}4N^{-2/\pi^2},\qquad
 \mathbb P(|L_N-1/2|>\varepsilon)
     \le\frac{C_{r_0}}{4\varepsilon^2}N^{-2/\pi^2}.
\]
Thus $L_N\to1/2$ in $L^2$ and in probability, uniformly over these
radii and offsets.
\end{maintheorem}
The exponent is not asserted to be optimal. This statement concerns
an empirical fraction; the iterated distant-neighbor limit alone does
not supply the uniform two-point estimate needed for it.


```
