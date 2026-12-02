# Review of the all-pole uniform-frequency argument

Reviewer: GPT-6 Astra, `literature_gate`, 24 November 2026, approximately 23:35 UTC.

## Independence record

The parent first supplied only the two kernel-bound statements. Before reading `unconditional_tightness.tex`, I derived the following necessary mechanism and reported it to the parent: choose adaptive transition strips on which the reciprocal is polynomially bounded; make the cutoff equal one near the enclosed zero projections; estimate the **combined** residue polynomial by one contour integral; use all-zero input jets to move the positive-time residue contribution to negative time, leaving a bounded boundary triangle. I also independently identified successive zero division on a finite interval, with norm at most (2L\) per factor, as a way to bound the bulk without root-separation denominators.

I then read the full proof in `workbench/research/unconditional_tightness.tex`. The verdict below is a targeted proof check of that text, not a claim to have independently written its complete proof.

## Verdict

The proof contains the uniform mechanisms identified in the statement-only attack. I found no fatal gap in the rectangle parametrix, all-pole cancellation, principal-row continuation, or final height/cutoff split. Its application depends on the previously checked local prolate graph approximation and ordinary local evaluation estimate used to restore the principal constraints. It does not need the zeros to be on, or a fixed distance from, the critical line.

## Specific checks

1. **Polynomial reciprocal on a suitable contour.** The disk centered at (s=2+iT\) has a polynomial upper bound for (L\), while its center has a fixed Euler-product lower bound. Removing all zeros in the chosen Blaschke disk gives a zero-free factor. Its boundary upper bound and its center lower bound give a polynomial reciprocal on a fixed inner disk by Harnack. The inner disk contains the required frequency rectangle. The number of removed zeros is (O(\log H)\), uniformly in multiplicity.

2. **Adaptive vertical strips.** Averaging the sum of logarithms of projected distances over each side interval gives a point where their product is at least (e^{-CN_0}\). Because every truncated distance is at most one, each individual distance is also at least (e^{-CN_0}\). Taking a neighborhood smaller by a fixed factor preserves the product up to another factor (C^{N_0}\). Thus its width is at least (H^{-C}\), and the reciprocal and every fixed derivative cost only a fixed power of (H\). This is not an assumption of zero separation. The horizontal contour at imaginary height (3/4\) stays a fixed distance from the whole nontrivial strip.

3. **Remainder estimates.** The Cauchy integral of (z^j/F(z)\) on this contour represents the holomorphic difference after subtracting all principal parts. Moving the vertical contour within the zero-free strips controls the transition region. Outside the compact cutoff, the remainder is the negative of a proper rational function. Its numerator coefficients in powers of (z-T\) have bounds (H^C C^N\); the roots remain in a fixed bounded rectangle relative to (T\). Fixed derivatives therefore have (L^2\) bounds polynomial in (H\). No division by a difference of two roots occurs.

4. **Residue signs.** With inverse Fourier phase (e^{-izt}\), negative time gives (+i\) times upper-half-plane residues and positive time gives \(-i\) times lower-half-plane residues. Consequently their entire-polynomial difference is exactly ((2\pi)^{-1}\int_\Gamma z^je^{-izt}/F(z)\,dz\). On a fixed negative-time interval this is polynomially bounded by the contour estimate, even when individual residues are large.

5. **All-zero cancellation.** The entire positive-time residue polynomial, extended to all real times, vanishes after right composition with the all-zero jet projection. Its replacement leaves the kernel (1_{t-s<0}(R_--R_+)(t-s)\). On (t\ge-A\), (s\le0\), its support is the bounded triangle (-A\le t\le s\le0\). This is the decisive uniform boundary estimate. Fixed weighted (L^2\) estimates for the smooth remainder follow from fixed frequency-derivative bounds. The proof never asks for a Schwartz derivative budget growing like (N\).

6. **Bulk inverse.** A first-order inverse on a zero-constrained input can be given its decaying orientation. The zero condition makes the output vanish beyond the other endpoint too. Its kernel has modulus at most one, operator and Hilbert–Schmidt norms at most (2L\), and division removes one zero while preserving the others. Newton coefficients of a polynomial require no separation denominators; their combinatorial factors are (C^N\), hence polynomial in (H\). This proves the proposed (H^{C_j}(1+L)^{N+C_j}\) bulk bound.

7. **Fourier-dual endpoint.** Reflection and the functional equation convert the gamma multiplier times the original reciprocal into the dual reciprocal times an analytic conductor factor. The reflected jet packet is exactly the dual packet. On a fixed-height large-frequency rectangle the analytic numerator has polynomial bounds. This is why the same contour proof applies without separately estimating near-zero gamma or (L\)-ratios.

8. **Principal rows.** For \(\theta_k(t)=e^{t/2}p(e^t)^k\), the function ((\partial_t-1/2)\theta_k\) is compactly supported. Hence its transform continuation has only the possible pole at (z=i/2\), away from the large-(T\) rectangles. The normalized mean row is the restriction to (s\le0\) of the inverse transform at (-s\) of (b_T\widehat\theta_2(-\cdot)\). Its positive-time residue polynomial becomes a linear combination of precisely the input moments annihilated by (W_{L,T}\). The smooth remainder has the required (L^2\) bound. The value row uses the reflected version. This verifies the stated principal correction without requiring a nonexistent global raw mean of (T_{L,T}\).

9. **Uniform final split.** The strict-margin approximation uses only a fixed derivative budget. Its error is (H^C(1+L)^{C\log H+C}e^{-c_0L}\), which is bounded by one above a fixed polynomial threshold (L\ge H^D\). Below it, the elementary defect-density bound (d\mu_\Lambda/d\tau\le L/\pi\) gives a polynomial local-mass bound. The removed input packet contributes at most its rank because \(\|a_T\|_\infty\le1\). Orthogonal input decomposition avoids an uncontrolled cross term.

10. **Passage to Schwartz tests.** Uniform polynomial mass on unit intervals makes the Schwartz tails summable uniformly in the cutoff. Local convergence then gives convergence for every Schwartz frequency test. At bounded heights the local theorem gives bounded mass for large cutoffs, and the elementary density bound handles the remaining bounded cutoff range.

## Scope

The strongest conclusion supported by these checked arguments is the actual positive-defect convergence once the preceding prolate construction, graph-domain theta identities, Gram control, and principal constraint restoration are assembled with consistent notation. Returning to an uncompressed renormalized trace still uses its separate compression estimate. This review is same-model; it does not supply a different-model validation or machine-checked proof.
