# Targeted proof check of the cutoff estimates

Reviewer: GPT-6 Astra, `literature_gate`, 24 November 2026, approximately 23:29 UTC. This is a targeted reading of the supplied proof, not a statement-only independent derivation. The file reviewed was `workbench/paper/cutoff_estimates.tex` as first supplied in this turn. The arithmetic-local and abstract endpoint reviews are separate records.

## Verdict

The concentration, sharp-endpoint dilation Sobolev, finite Möbius inverse, and unconditional Gram absorption arguments check. The stated arithmetic bound is the actual specialization of the published Matomäki–Shao–Tao–Teräväinen Lemma 3.9(ii), opened in the downloaded primary PDF on printed pp. 46–47. No RH assumption is used. The principal Mellin proof needs the regularization clarification below; it is the usual split-integral continuation, not a new estimate.

## Checks

1. **Both concentration bounds.** Landau's logistic transition, monotonicity, and fixed offsets imply convergence to (1/2\) both at the last selected full index and the first omitted index of the prescribed parity. Thus selected eigenvalues are eventually at least (1/4\) and omitted ones at most (3/4\). This now explicitly supplies the previously omitted upper-gap input needed in the interior graph approximation.

2. **Band extension and raw mass.** For (A=P_\Lambda B_RP_\Lambda\) restricted to the full selected space, (w=B_RA^{-1}\psi\) satisfies (P_\Lambda w=\psi\) and
\[
 \|w\|^2=\langle\psi,A^{-1}\psi\rangle\le4\|\psi\|^2.
\]
Fourier inversion gives (\|w\|_\infty^2\le CR\|\psi\|^2\). A fixed small (d>0\) therefore leaves at least half the mass on ([d/R,\Lambda]\). The bound passes to the principal constrained subspace without changing constants.

3. **The sharp jump is included.** The logarithmic derivative is bounded in the interior by (C(1+c)\|\psi\|\). The zero extension has distributional derivative (f'1_{t<L}-f(L-)\delta_L\). The proof's high-frequency terms are respectively (M^{2s-2}\|f'\|^2\) and (M^{2s-1}|f(L-)|^2\), with (|f(L-)|^2\le2\|f\|\|f'\|\). Choosing (M=1+c\) gives the claimed (H^s\) bound for (s<1/2\). No false ordinary (H^1\) claim for the zero extension is used.

4. **Critical-line multiplier bound.** The functional equation on \(\Re s=-1/8\) gives growth exponent (5/8\) from the Euler bound on \(\Re s=9/8\); midpoint Phragmén–Lindelöf gives (5/16\). Cancelling zeta's pole by, for example, ((s-1)/(s+1)\) is valid on this strip and gives an equivalent bound on the critical line. Thus (H_D^{3/8}\to H^{1/16}\) follows by Plancherel, since (5/16+1/16=3/8\).

5. **Theta–Poisson constants.** With Fourier phase (e^{-2\pi iu\xi}\), the residue-class Poisson formula gives the finite coefficient \(\tau(\chi)\overline\chi(m)\). The parity condition turns both bilateral sums into twice the positive-index sums. The remaining factor is exactly \(\tau(\chi)/\sqrt q\), at argument ((qx)^{-1}\). In the principal even normalization, \(\widehat\psi(0)=2I\psi\) and (I\widehat\psi=\psi(0)/2\), giving the stated corrected identity.

6. **Mellin regularization detail.** For the principal corrected theta map with (I\psi\ne0\), its Mellin integral initially converges on (0<\Re s<1\), not in the absolute-convergence half-plane (\Re s>1\) of the uncorrected theta sum. To justify the proof's transition, split the uncorrected integral at (x=1\), subtract (I\psi/x\) on the lower interval, continue the resulting expression, and use \(\int_1^\infty x^{s-2}dx=(1-s)^{-1}\) on \(\Re s<1\). The two regularizing terms cancel and yield the corrected Müntz formula. This avoids an invalid direct interchange for the corrected map in \(\Re s>1\).

7. **Graph-domain Fourier symmetry.** The identity \(\mathcal F(u\partial_u+\tfrac12)=-(u\partial_u+\tfrac12)\mathcal F\) shows that raw Fourier transformation preserves every dilation Sobolev norm. Approximation in these spaces then transfers the Poisson identities. The selected band extension belongs to the same graph spaces: its Fourier transform is a compactly supported smooth interior vector with a single endpoint jump, and the preceding Sobolev argument applies with the two radii interchanged. Evaluation at zero on a fixed band space is continuous by Fourier Cauchy–Schwarz.

8. **MSTT specialization.** Their Lemma 3.9(ii) allows (|t|\le X\), intervals in ([X^\alpha,2X^\alpha]\), and fixed modulus eventually below \((\log X)^A\). On a dyadic block of size (Y\ge\sqrt N\), taking (X=Y^{2K}\), \(\alpha=1/(2K)\), (r=1\), covers every (|t|\le N^K\). The initial segment costs (O(N^{1/4})\); the square-root block lengths form a geometric sum (O(\sqrt N)\). The arbitrary logarithmic saving is therefore valid for each fixed (K\) and character. There is no claim of a modulus-uniform estimate outside this fixed-character regime.

9. **Finite Möbius identity.** On (x=e^t\in[d/R,\Lambda]\), all raw indices satisfy (k\le\Lambda/x\le N\). Expanding the finite translation sum gives the coefficient \(\chi(k)\sum_{n\mid k}\mu(n)\), hence exactly (U\psi\). In the principal space (I\psi=0\), so there is no uncancelled polar subtraction in this algebra. The upper theta tail is zero in both cases. Equality in local (L^2\) is enough; arbitrary point values are unnecessary.

10. **Absorption.** Splitting at frequency (N^{16}\) and using (H^{1/16}\) gives the tail factor (N^{-1}\). With (N\asymp c\), the trivial multiplier bound (2\sqrt N\) and the raw (H_D^{3/8}\) estimate yield (O(c^{-1/8})\|\psi\|\). The raw mass bound gives the lower bound for the full translated inverse. Absorption and squaring produce \(\|G_\Lambda^{-1}\|\ll c(\log c)^{-2B}\), as asserted.

## Scope of this check

These arguments discharge the concentration and Gram inputs used in the local theorem. They do not prove the compact-logarithmic-test compression error for the uncompressed trace, nor any height-uniform bound on the compact-frequency inverse construction. Those statements need their own proof. The principal constraint-restoration estimate remains the ordinary local Sobolev argument (E1)–(E3) in `arithmetic_local_independent_review.md`.
