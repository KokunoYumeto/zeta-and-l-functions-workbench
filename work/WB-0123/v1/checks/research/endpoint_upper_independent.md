# Independent statement-only proof of the abstract endpoint upper theorem

Reviewer: GPT-6 Astra, `literature_gate`, same-model independent reasoning, 24 November 2026. The parent supplied only the target statement and hypotheses. I did **not** read `local_upper_asymptotic.tex` or any other new proof of this statement before deriving and writing this proof. The literature audit was already complete. This is an abstract conditional theorem; it does not establish the hypotheses for arithmetic prolate theta images.

## 1. Precise formulation and necessary interpretation

Let (H=L^2(\mathbb R)\), \((\tau_c f)(t)=f(t-c)\), and let (S_L\) be multiplication by (1_{[-L,L]}\). Let (C=C_a\) be the translation-invariant operator with Fourier multiplier (a\in C_c^\infty(\mathbb R)\). Write
\[
 H_- = L^2(( -\infty,0]),\qquad H_+=L^2([0,\infty)),
\]
as subspaces of (H\), with projections \(H_-\) and \(H_+\) also denoted by those symbols when no confusion results.

Let (Q_L\) be orthogonal projections on (H\). Fix a finite critical packet, of total multiplicity (r\), and let (P_{0,L}\) be its orthogonal jet projection, with range in (S_LH\). Require an orthonormal basis (e_{j,L}\), (1\le j\le r\), and ordinates \(\gamma_j\), repeated according to multiplicity, satisfying
\[
 \|Q_Le_{j,L}\|\to0,
 \qquad \|Ce_{j,L}-a(\gamma_j)e_{j,L}\|\to0.
 \tag{1}
\]
Also require
\[
 \tau_{\mp L}P_{0,L}\tau_{\pm L}\longrightarrow0
 \quad\text{strongly}.
 \tag{2}
\]
For the fixed finite collection of normalized truncated polynomial-exponential critical jets, (2) follows directly: their orthonormalized basis has supremum norm (O(L^{-1/2})\), since the finite Gram matrices have a uniformly bounded inverse. Pairing their translates with a fixed compactly supported vector tends to zero. Density extends this to every vector of (H\).

At the upper and lower endpoints assume orthogonal decompositions
\[
 H_-=M^{\mathrm u}\oplus K^{\mathrm u},
 \qquad H_+=M^{\mathrm l}\oplus K^{\mathrm l},
\]
with projections \(P_{K^{\mathrm u}}\), \(P_{K^{\mathrm l}}\), and the following endpoint approximation properties:
\[
\begin{aligned}
 &(1-Q_L)\tau_Lv\to0 &&(v\in M^{\mathrm u}),
 &Q_L\tau_Lw\to0 &&(w\in K^{\mathrm u}),\\
 &(1-Q_L)\tau_{-L}v\to0 &&(v\in M^{\mathrm l}),
 &Q_L\tau_{-L}w\to0 &&(w\in K^{\mathrm l}).
\end{aligned}
\tag{3}
\]
Suppose fixed Hilbert–Schmidt operators \(B^{\mathrm u},B^{\mathrm l}:H\to H\) satisfy
\[
 \operatorname{Ran} B^{\mathrm u}\subset H_-,
 \qquad \operatorname{Ran} B^{\mathrm l}\subset H_+,
\]
and there are operators (Y_L\) with \(\operatorname{Ran}Y_L\subset\operatorname{Ran}Q_L\) such that
\[
 S_LC(1-P_{0,L})
 =Y_L+\tau_L B^{\mathrm u}\tau_{-L}
       +\tau_{-L}B^{\mathrm l}\tau_L+R_L,
 \qquad\|R_L\|_{\mathrm{HS}}\to0.
 \tag{4}
\]

Then
\[
\begin{split}
\lim_{L\to\infty}\operatorname{Tr}
 \bigl[(S_L-S_LQ_LS_L)CC^*\bigr]
={}&\sum_{j=1}^r|a(\gamma_j)|^2\\
 &+\|P_{K^{\mathrm u}}C\|_{\mathrm{HS}}^2
  +\|P_{K^{\mathrm l}}C\|_{\mathrm{HS}}^2.
\end{split}
\tag{5}
\]
The endpoint operators on the right are automatically Hilbert–Schmidt under (2)–(4); it is harmless to assume this in advance.

The fixed-rank condition in (1) matters. If the critical packet grows with (L\), pointwise convergence for each jet does not imply convergence of the sum of squared norms. An explicit uniform Hilbert–Schmidt estimate for the critical block is then required. When (a\) has compact support and the critical zero set is discrete, the intended packet can be the fixed finite set of critical ordinates on which (a\) is nonzero, including multiplicities.

## 2. The tested trace is a squared Hilbert–Schmidt norm

Put (D_L=S_L-S_LQ_LS_L=S_L(1-Q_L)S_L\). Since (C\) has a Schwartz kernel, (S_LC\) is Hilbert–Schmidt. Therefore
\[
 \operatorname{Tr}(C^*D_LC)
   =\|(1-Q_L)S_LC\|_{\mathrm{HS}}^2.
 \tag{6}
\]
The displayed trace in (5) has the same value. If an ordinary trace-class justification is desired instead of the positive tested-trace convention, (S_LCC^*\) is trace class: the multiplier \(|a|^2\) maps (L^2(\mathbb R)\) boundedly into (H^m([-L,L])\) for every (m\); the embedding of that Sobolev space into (L^2([-L,L])\) has summable singular values for (m>1\). Extension by zero is bounded. Consequently (D_LCC^*\) is trace class, and cyclicity yields (6).

The input decomposition (P_{0,L}+(1-P_{0,L})=1\) is orthogonal, so
\[
\begin{split}
 \|(1-Q_L)S_LC\|_{\mathrm{HS}}^2
 ={}&\|(1-Q_L)S_LCP_{0,L}\|_{\mathrm{HS}}^2\\
 &+\|(1-Q_L)S_LC(1-P_{0,L})\|_{\mathrm{HS}}^2.
\end{split}
\tag{7}
\]
Equation (1), (S_Le_{j,L}=e_{j,L}\), and contractivity give
\[
 (1-Q_L)S_LCe_{j,L}-a(\gamma_j)e_{j,L}\longrightarrow0.
\]
Since (r\) is fixed, the first term in (7) tends to the critical sum in (5).

## 3. Strong endpoint limits upgrade to Hilbert–Schmidt limits

Equation (3) implies, on (H_-\),
\[
 \tau_{-L}(1-Q_L)\tau_L\longrightarrow P_{K^{\mathrm u}}
 \quad\text{strongly},
\]
and gives the analogous lower-endpoint limit on (H_+\). All operators are uniformly bounded. If (T_n\) are uniformly bounded and converge strongly on the range of a fixed Hilbert–Schmidt operator (B\), finite-rank approximation of (B\) gives
\[
 \|(T_n-T)B\|_{\mathrm{HS}}\to0.
\]
Applying this lemma to the fixed operators in (4) yields
\[
\begin{aligned}
 &(1-Q_L)\tau_LB^{\mathrm u}\tau_{-L}
       =\tau_LA^{\mathrm u}\tau_{-L}+o_{\mathrm{HS}}(1),
 &&A^{\mathrm u}=P_{K^{\mathrm u}}B^{\mathrm u},\\
 &(1-Q_L)\tau_{-L}B^{\mathrm l}\tau_L
       =\tau_{-L}A^{\mathrm l}\tau_L+o_{\mathrm{HS}}(1),
 &&A^{\mathrm l}=P_{K^{\mathrm l}}B^{\mathrm l}.
\end{aligned}
\tag{8}
\]
The term (Y_L\) vanishes exactly after multiplication by (1-Q_L\). Thus the second term in (7) is the squared Hilbert–Schmidt norm of the sum of the two translates in (8), plus (o(1)\).

Their Hilbert–Schmidt inner product tends to zero. To check this, first use rank-one operators. The inner product then contains an ordinary matrix coefficient of translation by (2L\), which tends to zero in (L^2(\mathbb R)\). Finite-rank approximation in Hilbert–Schmidt norm proves the assertion for the fixed (A^{\mathrm u},A^{\mathrm l}\). It follows that the second term in (7) tends to
\[
 \|P_{K^{\mathrm u}}B^{\mathrm u}\|_{\mathrm{HS}}^2
 +\|P_{K^{\mathrm l}}B^{\mathrm l}\|_{\mathrm{HS}}^2.
 \tag{9}
\]

## 4. Identification of the projected endpoint terms

The potentially delicate step is to prove that the operators in (9) are (P_KC\) on the **whole input space**, rather than on the interior half-line alone.

A useful observation is that (4) already implies
\[
 \sup_L\|Y_L\|_{\mathrm{op}}<\infty.
 \tag{10}
\]
Indeed, (\|S_LC(1-P_{0,L})\|\le\|C\|\), both endpoint terms have fixed operator norms, and \(\|R_L\|\le\|R_L\|_{\mathrm{HS}}\to0\). Consequently the parent's proposed polynomial Hilbert–Schmidt growth bound, rapid packet rates, and additional finite-packet testing condition are unnecessary for the identification once (4) is assumed exactly as written.

Conjugate (4) by \(\tau_{-L},\tau_L\). Translation invariance of (C\), (2), and
\[
 \tau_{-L}S_L\tau_L=1_{[-2L,0]}\longrightarrow H_-
 \quad\text{strongly}
\]
show that its left side tends strongly to (H_-C\). The remote endpoint term
\[
 \tau_{-2L}B^{\mathrm l}\tau_{2L}
\]
tends strongly to zero: \(\tau_{2L}f\rightharpoonup0\) for every fixed (f\), and (B^{\mathrm l}\) is compact. The error tends to zero in operator norm. Hence
\[
 \tau_{-L}Y_L\tau_L\longrightarrow H_-C-B^{\mathrm u}
 \quad\text{strongly}.
 \tag{11}
\]
For (w\in K^{\mathrm u}\), (f\in H\), use \(Y_L=Q_LY_L\) to write
\[
 \langle w,\tau_{-L}Y_L\tau_Lf\rangle
 =\langle Q_L\tau_Lw,Y_L\tau_Lf\rangle\longrightarrow0
\]
by (3) and (10). Equation (11) therefore gives
\[
 P_{K^{\mathrm u}}(H_-C-B^{\mathrm u})=0,
 \qquad P_{K^{\mathrm u}}B^{\mathrm u}=P_{K^{\mathrm u}}C.
 \tag{12}
\]
The lower endpoint gives the other identity. Combining (7), (9), and (12) proves (5).

## 5. The outside-input boundary is essential

Because (4) decomposes (S_LC(1-P_{0,L})\), its input space is all of (H\). At the upper endpoint, the strong limit of the full left side is (H_-C\), not (H_-CH_-\). The outside-input piece has limiting operator
\[
 H_-CH_+,
\]
and the lower endpoint has (H_+CH_-\). After projection onto (K\), these terms generally survive. For example,
\[
 \|P_{K^{\mathrm u}}C\|_{\mathrm{HS}}^2
 =\|P_{K^{\mathrm u}}CH_-\|_{\mathrm{HS}}^2
  +\|P_{K^{\mathrm u}}CH_+\|_{\mathrm{HS}}^2,
\]
since the two **input** projections are orthogonal. There is no unaccounted cross term.

If one proves only a decomposition of (S_LCS_L(1-P_{0,L})\), (12) would identify the interior part (P_{K^{\mathrm u}}CH_-\), and a separate treatment of (S_LC(1-S_L)\) is mandatory. The whole-input formulation in (4) is sufficient and incorporates both pieces.

## 6. Audit conclusion and remaining risks

The abstract theorem is valid with the fixed finite critical-packet interpretation and with (2)–(4) in the stated strong/Hilbert–Schmidt topologies. No hidden exchange of an infinite zero sum is used in this proof. The conditions are strong: (4) is a compact boundary-remainder assertion for the actual operator, not a consequence of density in a Hardy closure. Establishing it for arithmetic prolate cutoffs remains the substantive upper-bound task.

Three shortcuts would invalidate an application: replacing the fixed Hilbert–Schmidt endpoint operators by merely bounded ones; allowing a growing critical packet with only pointwise jet estimates; or proving an interior-input decomposition and omitting (S_LC(1-S_L)\). Conversely, the proposed rapid packet rates and polynomial Hilbert–Schmidt bound for (Y_L\) can be deleted from this abstract theorem, because (4) supplies the uniform operator bound needed in (12).
