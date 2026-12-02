# Final targeted review of the endpoint criterion and its Hecke use

Date: 2026-11-25. This is a targeted review of the existing abstract proof and its use in the original Hecke upper section. It is not labeled a fresh statement-only reproof. No shared paper file was edited.

## Verdict and scope

**No blocking gap was found in the endpoint criterion or in the checked Hecke application.** The finite critical-line packet contributes its multiplicity-weighted scalar trace even though the multiplier does not commute exactly with the packet projection. The opposite-endpoint terms vanish by the compactness arguments stated in the proof. The pure Blaschke closure gives the stated Cauchy diagonal with the correct multiplicities and Fourier normalization.

The critical scalar assertion is compressed into a few lines in the Hecke section. Sections 2–4 below give the explicit calculation. It is valid and does not require an additional hypothesis.

The Hecke graph approximation, fixed-packet annihilation, and pure-Blaschke closure remain the stated inputs of that section. This review verifies their use in the endpoint argument; it does not re-prove the entire Hankel cutoff construction.

## 1. Reviewed locators

| Issue | Abstract criterion: paper/local_upper_asymptotic.tex | Hecke use: research/hecke_original_upper_independent.tex |
|---|---|---|
| Critical input and translated input projections | Lines 26–32 | Lines 323–326, 359–372, 490–495 |
| Fixed Hilbert–Schmidt boundary decomposition | Lines 33–41 | Lines 425–438 |
| Hardy range approximation and model packet annihilation | Lines 42–53 | Lines 440–465 |
| Strong endpoint limits composed with fixed boundaries | Lines 63–79 | Lines 467–475 |
| Bulk and opposite-boundary removal | Lines 84–103 | Lines 476–486 |
| Identification of \(P_KC_a\) | Lines 105–120 | Lines 483–486 |
| Boundary orthogonality and input splitting | Lines 122–136 | Lines 487–495 |
| Full-input outside boundary | Lines 150–154 | Lines 391–392 |
| Model-space diagonal | Lines 167–185 | Lines 440–452, 495–504 |

## 2. Critical window jets and their Gram matrices

Fix finitely many distinct critical ordinates \(\gamma\), with multiplicities \(m_\gamma\). For \(0\le j<m_\gamma\), define

\[
v_{\gamma,j,L}(t)
=(2L)^{-1/2}1_{[-L,L]}(t)e^{-i\gamma t}
\left(\frac{t+L}{2L}\right)^j.
\]

Let \(V_L:\mathbb C^r\to L^2(\mathbb R)\) be their column operator, \(G_L=V_L^*V_L\), and

\[
P_{0,L}=V_LG_L^{-1}V_L^*.
\]

For one ordinate, the Gram block is exactly the positive definite Hilbert matrix

\[
\langle v_{\gamma,j,L},v_{\gamma,k,L}\rangle
=\int_0^1x^{j+k}\,dx=\frac1{j+k+1}.
\]

For distinct ordinates, one integration by parts in the oscillatory integral on \([0,1]\) gives

\[
|\langle v_{\gamma,j,L},v_{\delta,k,L}\rangle|
\le \frac{C_{j,k}}{L|\gamma-\delta|}.
\]

Consequently

\[
G_L\longrightarrow G_\infty
=\bigoplus_\gamma
\left(\frac1{j+k+1}\right)_{0\le j,k<m_\gamma},
\qquad
\sup_{L\ {\rm large}}\|G_L^{-1}\|<\infty.
\]

The matrices are also nonsingular for every positive finite \(L\): a finite exponential polynomial vanishing on an interval is identically zero. No estimate uniform in the separation of different critical ordinates is being used; this is a fixed finite packet.

## 3. Multiplier action without exact commutation

Use the stipulated Fourier convention

\[
\widehat f(\tau)=\int f(t)e^{i\tau t}\,dt,
\qquad
\|f\|^2=\int|\widehat f(\tau)|^2\,\frac{d\tau}{2\pi}.
\]

For \(f_j(x)=1_{[0,1]}(x)x^j\), direct scaling gives

\[
\widehat v_{\gamma,j,L}(\tau)
=\sqrt{2L}\,e^{-iL(\tau-\gamma)}
\widehat f_j\bigl(2L(\tau-\gamma)\bigr).
\]

Therefore

\[
\|(C_a-a(\gamma))v_{\gamma,j,L}\|^2
=\int_{\mathbb R}
\left|a\left(\gamma+\frac{\xi}{2L}\right)-a(\gamma)\right|^2
|\widehat f_j(\xi)|^2\,\frac{d\xi}{2\pi}.
\]

Bounded continuity of \(a\) already gives convergence to zero by dominated convergence. Here \(a\in C_c^\infty\), so there is also a useful rate. Integration by parts gives

\[
|\widehat f_j(\xi)|\le C_j(1+|\xi|)^{-1},
\]

while boundedness and Lipschitz continuity give

\[
\left|a\left(\gamma+\frac{\xi}{2L}\right)-a(\gamma)\right|^2
\le C_a\min\{1,\xi^2/L^2\}.
\]

Splitting at \(|\xi|=L\) proves

\[
\boxed{\ \|(C_a-a(\gamma))v_{\gamma,j,L}\|^2
=O_{a,j}(L^{-1}).\ }
\]

Let \(D_a\) be the diagonal matrix having \(a(\gamma)\) repeated \(m_\gamma\) times. For the fixed packet,

\[
\|C_aV_L-V_LD_a\|_2=O(L^{-1/2}).
\]

This is the needed assertion. It is not an exact commutation identity between \(C_a\) and \(P_{0,L}\).

Since \(S_LV_L=V_L\), the same estimate holds after the output window:

\[
\|S_LC_aV_L-V_LD_a\|_2=O(L^{-1/2}).
\]

Using the stipulated \(\|Q_\Lambda P_{0,L}\|\to0\),

\[
\begin{aligned}
\|(1-Q_\Lambda)S_LC_aV_L-V_LD_a\|_2
&\le \|S_LC_aV_L-V_LD_a\|_2
+\|Q_\Lambda V_LD_a\|_2\\
&\longrightarrow0.
\end{aligned}
\]

The final term is bounded by \(\|Q_\Lambda P_{0,L}\|\|V_LD_a\|_2\); the second factor is uniformly bounded for the fixed packet.

Now \(V_LG_L^{-1/2}\) is an orthonormal column operator. Thus

\[
\begin{aligned}
\|(1-Q_\Lambda)S_LC_aP_{0,L}\|_2^2
&=\|(1-Q_\Lambda)S_LC_aV_LG_L^{-1/2}\|_2^2\\
&=\operatorname{Tr}
\left(G_L^{-1/2}D_a^*G_LD_aG_L^{-1/2}\right)+o(1).
\end{aligned}
\]

The limiting Gram is block diagonal by ordinate, and \(D_a\) is scalar on each block. Hence \(D_a\) commutes with \(G_\infty\), and

\[
\boxed{\ 
\|(1-Q_\Lambda)S_LC_aP_{0,L}\|_2^2
\longrightarrow\sum_\gamma m_\gamma|a(\gamma)|^2.
\ }
\]

This explicitly retains the inverse Gram matrix. It explains why a multiplicity-\(m\) block contributes \(m|a(\gamma)|^2\), not the sum of the nonorthogonal monomial norms.

The packet may include critical zeros in a slightly larger interval than the support of \(a\). Their contribution is zero when \(a(\gamma)=0\). As a consequence, one can also prove \(\|[C_a,P_{0,L}]\|_2\to0\): use the preceding estimate for \((1-P_{0,L})C_aP_{0,L}\), and apply it to \(C_a^*\) for the other block. This is a derived asymptotic statement, not an assumed exact commutation.

## 4. Translated critical projections and exact input splitting

Set

\[
P_L^+=\tau_{-L}P_{0,L}\tau_L,
\qquad
P_L^-=\tau_LP_{0,L}\tau_{-L}.
\]

On every fixed compact set, each translated critical column has amplitude \(O(L^{-1/2})\). Its polynomial factor is bounded there and its oscillatory phase has modulus one. For compactly supported \(f\in L^2\),

\[
\sum_{\gamma,j}
|\langle f,\tau_{\mp L}v_{\gamma,j,L}\rangle|^2
\le CL^{-1}\|f\|_1^2.
\]

The bounded inverse Gram matrix implies

\[
\|P_L^\pm f\|^2\le CL^{-1}\|f\|_1^2\longrightarrow0.
\]

Density and contractivity prove \(P_L^\pm\to0\) strongly on all of \(L^2\), as required by the abstract criterion.

Two exact decompositions address the possible noncommutation concern:

1. Since \(P_{0,L}\le S_L\),
   \[
   S_LC_a(1-P_{0,L})
   =S_LC_a(S_L-P_{0,L})+S_LC_a(1-S_L).
   \]
   Nothing is commuted past \(C_a\). This is the outside-input boundary retained in the Hecke construction.

2. For every Hilbert–Schmidt operator \(T\) and orthogonal projection \(P\),
   \[
   \|T\|_2^2=\|TP\|_2^2+\|T(1-P)\|_2^2.
   \]
   This follows by choosing an orthonormal input basis adapted to the two subspaces. The output ranges need not be orthogonal, and \(T\) need not commute with \(P\).

Taking \(T=(1-Q_\Lambda)S_LC_a\) gives the final exact input splitting in the criterion. This operator is Hilbert–Schmidt because the frequency multiplier is square integrable and the output window has finite measure.

## 5. Strong endpoint limits composed with fixed boundaries

Let \(\mathcal H_-=L^2((-\infty,0])\), \(\mathcal H_+=L^2([0,\infty))\), with the stipulated orthogonal decompositions \(M_\pm\oplus K_\pm\).

At the upper endpoint,

\[
T_L^+=\tau_{-L}(1-Q_\Lambda)\tau_L
\]

tends to zero on \(M_+\). On each fixed finite model packet it tends to the identity because \(Q_\Lambda\) annihilates that packet. Contractivity and density extend this to \(K_+\). Thus

\[
T_L^+v\longrightarrow P_{K_+}v
\qquad (v\in\mathcal H_-).
\]

Convergence is in the full target \(L^2\) norm. It is only asserted for inputs in the half-line, which is sufficient because the fixed boundary \(B_+\) has its range there. Approximate \(B_+\) by finite-rank operators with range in that half-line; uniform boundedness gives

\[
\|(T_L^+-P_{K_+})B_+\|_2\longrightarrow0.
\]

The lower endpoint is identical. This validates abstract lines 63–79 and Hecke lines 467–475.

The range conditions are respected in the Hecke construction. The upper boundary terms are restricted by \(1_{t\le L}\) before translation, and the lower terms by \(1_{t\ge-L}\). The principal polar corrections have the same restrictions. The bulk itself need not have a half-line range, and the criterion does not demand one.

The supplied window-packet estimates also give the stated estimates for untruncated model vectors. For instance

\[
k_{\alpha,\gamma,j}(t)
=1_{t\le0}e^{(\alpha-i\gamma)t}t^j,
\qquad \alpha>0,
\]

has translated tail below \(-L\) of norm \(O(L^j e^{-2\alpha L})\). The lower packet has the analogous tail above \(L\). Fixed-dimensional norm equivalence then gives the model-packet operator estimate. No uniformity as \(\alpha\downarrow0\) is required: the packet is fixed, and the critical case has already been separated.

## 6. Identification of the boundary as \(P_KC_a\)

### 6.1 The translated left side, with adjoints retained

At the upper endpoint write \(S_L^+=1_{[-2L,0]}\) and \(P_L^+=\tau_{-L}P_L\tau_L\). Translation invariance of the multiplier gives

\[
\tau_{-L}A_L(1-P_L)\tau_L
=S_L^+C_a(1-P_L^+).
\]

Its adjoint is

\[
(1-P_L^+)C_a^*S_L^+.
\]

For \(w\in K_+\subset\mathcal H_-\), \(S_L^+w\to w\), and

\[
P_L^+C_a^*S_L^+w
=P_L^+C_a^*(S_L^+w-w)+P_L^+C_a^*w\longrightarrow0.
\]

The first term is controlled by boundedness and the second by strong convergence on the fixed vector \(C_a^*w\). Consequently

\[
(1-P_L^+)C_a^*S_L^+w\longrightarrow C_a^*w.
\]

Summing over an orthonormal basis of a fixed finite output packet gives

\[
\left\|P_{K_{+,n}}\tau_{-L}A_L(1-P_L)\tau_L
-P_{K_{+,n}}C_a\right\|_2\longrightarrow0.
\]

This is the precise justification for abstract lines 105–113. It does not commute \(C_a\) with \(P_L^+\), and does not require \(C_a\) to preserve either half-line.

### 6.2 The bulk term

Writing \(F_L=Q_\Lambda F_L+(1-Q_\Lambda)F_L\),

\[
\|P_{K_{+,n}}\tau_{-L}F_L\tau_L\|_2
\le
\|Q_\Lambda\tau_LP_{K_{+,n}}\|\,\|F_L\|_2
+\|(1-Q_\Lambda)F_L\|_2.
\]

The first factor has every inverse-logarithmic power for the fixed packet, whereas the bulk has a fixed polynomial size in \(L\). Choose a power larger than that polynomial exponent. The second term tends to zero by hypothesis. In the Hecke application, the supplied negative power of \(\Lambda=e^L\) is more than sufficient.

The bulk need not lie exactly in the image. The inequality retains its graph approximation error and introduces no untracked image-Gram factor.

### 6.3 The opposite boundary

After upper-endpoint conjugation, the lower boundary becomes

\[
\tau_{-2L}B_-\tau_{2L}.
\]

For an orthonormal basis \(w_1,\ldots,w_m\) of the fixed output packet,

\[
\|P_{K_{+,n}}\tau_{-2L}B_-\tau_{2L}\|_2^2
=\sum_{j=1}^m\|B_-^*\tau_{2L}w_j\|^2\longrightarrow0.
\]

Translations of a fixed \(L^2\) vector tend weakly to zero; this follows by approximating the two vectors in an inner product by compactly supported functions. Since \(B_-^*\) is compact, these translates are sent to norm-zero sequences. The finite sum is legitimate. No pointwise decay rate or compact support of the model vectors is presumed.

### 6.4 Exhaustion of the model space

The translated decomposition now implies

\[
P_{K_{+,n}}B_+=P_{K_{+,n}}C_a.
\]

As \(n\to\infty\), the increasing projections converge strongly to \(P_{K_+}\). Both relevant passages hold in Hilbert–Schmidt norm:

\[
\|(P_{K_+}-P_{K_{+,n}})B_+\|_2\to0,
\qquad
\|(P_{K_+}-P_{K_{+,n}})C_a\|_2\to0.
\]

For the second use \(P_{K_+}C_a\in\mathcal S_2\) and \(P_{K_{+,n}}\le P_{K_+}\). Hence

\[
P_{K_+}B_+=P_{K_+}C_a.
\]

The lower endpoint is identical. The identified operator has the full input space. Dropping \(S_LC_a(1-S_L)\) would lose its other input-half-line contribution; that term is explicitly present at Hecke line 391.

## 7. Orthogonality of the final endpoint contributions

Let \(C_+=P_{K_+}C_a\) and \(C_-=P_{K_-}C_a\). The residual is

\[
\tau_LC_+\tau_{-L}
+\tau_{-L}C_-\tau_L+o_{\mathcal S_2}(1).
\]

Their output ranges need not be orthogonal at finite \(L\). Truncate the fixed output of \(C_+\) to \([-R,0]\), and that of \(C_-\) to \([0,R]\). These truncations converge in Hilbert–Schmidt norm as \(R\to\infty\), by dominated convergence over an orthonormal input basis.

After translation their output supports lie in \([L-R,L]\) and \([-L,-L+R]\), disjoint for \(L>R\). Their Hilbert–Schmidt inner product is zero, regardless of their input translations. The omitted tails are uniformly small under translations. Cauchy–Schwarz proves

\[
\left\langle\tau_LC_+\tau_{-L},
\tau_{-L}C_-\tau_L\right\rangle_{\mathcal S_2}
\longrightarrow0.
\]

Therefore the squared residual norm tends to

\[
\|P_{K_+}C_a\|_2^2+\|P_{K_-}C_a\|_2^2.
\]

Adding the exact orthogonal input splitting and the critical scalar limit proves the abstract conclusion. The input orthogonality is exact; the endpoint output orthogonality is asymptotic. The proof correctly distinguishes these two uses.

## 8. Closure and the model-space diagonal

### 8.1 Right-half-plane kernels and multiplicities

For functions supported in \(t\le0\), use

\[
\mathcal Lf(w)=\int_{-\infty}^0 f(t)e^{wt}\,dt,
\qquad \Re w>0.
\]

Its boundary at \(w=i\tau\) is the stipulated Fourier transform. For a zero \(\lambda=a+i\gamma\), \(a>0\), the normalized kernel is

\[
k_\lambda(t)=\sqrt{2a}\,1_{t\le0}e^{(a-i\gamma)t},
\qquad
g_\lambda(i\tau)=\frac{\sqrt{2a}}{a+i(\tau-\gamma)}.
\]

For a finite list \(\lambda_j=a_j+i\gamma_j\), repeated according to multiplicity, set

\[
b_j(w)=\frac{w-\lambda_j}{w+\overline{\lambda_j}},
\qquad
g_j(w)=
\left(\prod_{k<j}b_k(w)\right)
\frac{\sqrt{2a_j}}{w+\overline{\lambda_j}}.
\]

Multiplication by an inner factor is isometric. A reproducing kernel is orthogonal to functions divisible by its own Blaschke factor. Induction gives an orthonormal basis of the finite model space. Repeated factors impose the derivative conditions, and partial fractions identify the same space with the corresponding exponential jets.

Every boundary factor has modulus one, so

\[
\sum_{j=1}^n|g_j(i\tau)|^2
=\sum_{j=1}^n\frac{2a_j}{a_j^2+(\tau-\gamma_j)^2}.
\]

The trace does not require commuting \(C_a\) with the model projection. Use its adjoint and an orthonormal model basis:

\[
\begin{aligned}
\|P_{K_n}C_a\|_2^2
&=\|C_a^*P_{K_n}\|_2^2
=\sum_{j=1}^n\|C_a^*g_j\|^2\\
&=\sum_{j=1}^n\int |a(\tau)|^2
\frac{a_j\,d\tau}{\pi(a_j^2+(\tau-\gamma_j)^2)}.
\end{aligned}
\]

This verifies the Cauchy probability normalization and the multiplicity count.

### 8.2 Exhaustion of a pure Blaschke space

The zero count and \(0<a_j<1/2\) imply the Blaschke condition. Normalize the finite products so that \(B_n\to B\) locally uniformly. Then \(K_{B_n}\) increases, and

\[
\bigcap_n B_nH^2=BH^2.
\]

The right-to-left inclusion is immediate. Conversely, if \(f\) belongs to every \(B_nH^2\), the functions \(f/B_n\) have uniformly bounded \(H^2\) norm, equal to \(\|f\|\). A weakly convergent subsequence has pointwise limits because Hardy evaluation is bounded. Local convergence of \(B_n\) identifies the limit as \(f/B\), first away from the zeros and then by analytic continuation. Thus \(f=Bg\) for some \(g\in H^2\).

Taking orthogonal complements proves density of the finite model spaces in \(K_B\). Their projections increase strongly to \(P_{K_B}\), and monotone summation of the nonnegative basis contributions gives the full diagonal. It is finite for compact \(a\): nearby zeros are finite, and a distant zero contributes \(O_a((1+|\gamma|)^{-2})\), uniformly in \(0<a<1/2\). The unit-height zero count makes the sum converge.

### 8.3 The lower endpoint retains the original left-zero ordinate

For the Hecke application, the dual closure is reflected by \(J\). A left zero \(\rho=\beta+i\gamma\) of the original character corresponds under the functional equation to

\[
1-\rho=(1-\beta)-i\gamma
\]

of the dual character, with the same multiplicity. Reflection turns its normalized model vector into

\[
\sqrt{2|\alpha|}\,1_{t\ge0}e^{(\alpha-i\gamma)t},
\qquad \alpha=\beta-\tfrac12<0.
\]

Its squared Fourier transform is

\[
\frac{2|\alpha|}{|\alpha|^2+(\tau-\gamma)^2}.
\]

The final center is therefore the original ordinate \(\gamma\), also for complex characters. The Hankel Poisson identity has no conductor translation, and its root number is a scalar of modulus one, which changes neither the subspace nor its diagonal.

### 8.4 Principal core and absence of an extra model factor

The principal core \(\psi=(u\partial_u+1)\phi\), with \(\phi\in C_c^\infty((0,1))\), satisfies \(I\psi=\psi(0)=0\) and has Mellin factor

\[
(1-s)\zeta_K(s)\mathcal M\phi(s).
\]

At \(s=1\) the apparent zero cancels the pole and leaves the nonzero value \(-r_K\). There is no additional inner zero there. Narrow bumps make their Mellin transforms nonzero at any prescribed point, so the common zero divisor is exactly that of the nontrivial \(L\)-zeros, including multiplicity.

The remaining checks are consistent with the stated pure-Blaschke closure. Analytic continuation of each generator across the finite boundary excludes a common finite singular inner measure. A common exponential inner factor would impose a fixed logarithmic delay. Profiles supported arbitrarily near raw radius one have nonzero target output arbitrarily near logarithmic zero; the mean subtraction vanishes on the principal core, and the unit-ideal term supplies this endpoint output. Thus no common delay occurs.

Critical-line zeros are boundary zeros, not zeros of the strict right-half-plane Blaschke product. Their masses are supplied by the finite window packet. There is no double counting between the critical input and the endpoint model spaces.

## 9. Application conclusion and presentation recommendation

The Hecke construction supplies exactly the hypotheses of the abstract criterion:

1. The critical scalar limit and strong-zero translated projections follow from Sections 2–4.
2. Its fixed Hilbert–Schmidt boundaries have the required half-line ranges and retain the outside-input contribution. Its bulk has polynomial size and vanishing distance to the actual theta image.
3. The stated closures and fixed-profile graph approximation give convergence on \(M_\pm\); the fixed-packet annihilation, with the exponentially small opposite tails removed, gives the required rates on \(K_{\pm,n}\).
4. The pure Blaschke diagonal gives the model traces with original left/right ordinates and full multiplicities.
5. Compactness and output truncation remove opposite-endpoint interference, and exact input orthogonality adds the critical and off-line terms.

The resulting limit is

\[
\sum_{\Re\rho=1/2}m_\rho|a(\Im\rho)|^2
+\sum_{\Re\rho\ne1/2}m_\rho
\int|a(\tau)|^2
\frac{|\Re\rho-1/2|\,d\tau}
{\pi((\tau-\Im\rho)^2+|\Re\rho-1/2|^2)},
\]

as claimed. No step checked here assumes exact multiplier/projection commutation, uniform separation between zeros, or the Riemann hypothesis.

**Recommended presentation change, not a blocking repair:** expand the critical-input sentence in the Hecke section with the Fourier-scaling formula and limiting Gram trace in Section 3. In the finite-output identification, make the adjoint \((1-P_L^+)C_a^*S_L^+\) explicit. These additions would expose the two operator-order issues most liable to be misread. This review does not modify the paper files.
