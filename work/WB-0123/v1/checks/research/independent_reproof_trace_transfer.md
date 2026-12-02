# Independent re-proof of the uncompressed trace transfer

Date: 2026-11-24. Model: GPT-6 Astra Pro. Effort: inherited; a numerical setting was not exposed. Worker: `/root/extensions_audit`.

The parent supplied three statements and requested a re-proof before opening `paper/trace_transfer.tex`. This document was written without reading that file. Earlier work had already supplied the definitions, Gram estimate, theta–Poisson identity, prolate band extension, and principal constraint repair. This is a same-model statement-only independent re-proof, not a human check or a different-model check.

## Setup

Fix a primitive Dirichlet character χ of conductor q. Let P be time restriction to [−Λ,Λ], B band restriction to [−Λ/q,Λ/q], A=PBP, c=Λ²/q, and L=log Λ. Let Π select the unconstrained parity prolate eigenspace, with eigenvalues at least ν>0. In the principal sector use its subspace with Iψ=ψ(0)=0. The theta column operator is E, its Gram matrix is G=E*E, Z=EG^(−1/2), Q=ZZ*, and S=1_[−L,L]. Assume ||G^(−1)||≤C_B c(log c)^(−2B) for every fixed B.

Convolution is V(g)f(t)=∫g(t−s)f(s)ds. Put W=B A^(−1) on the unconstrained selected span. Then PWψ=ψ and ||W||≤ν^(−1/2). For constrained principal ψ, the continuous extension Wψ satisfies Wψ(0)=ψ(0)=0.

## 1. Smoothed tail estimate

The upper theta tail vanishes in every sector under consideration: in the principal case this uses Iψ=0. The lower theta tail of Wψ vanishes by Poisson and the band cutoff, using Wψ(0)=0 in the principal case. Thus

    1_(t<−L)Eψ=−1_(t<−L)E((1−P)Wψ).

For u>Λ the kernel of the smoothed operator on the right is, up to an immaterial overall sign,

    K_g(t,u)=u^(−1/2) Σ_(n>Λu) χ(n)n^(−1/2)
                          g(t−log u+log n).

In the principal case the same expression is regularized by subtracting its continuous integral over n>Λu. This integral is exactly the principal mean subtraction after the change of variable n=u e^(−s). Smooth compact-band approximations justify the identity first; the estimates below extend it to the actual band extension in L².

Let N=Λu and v=t+L. Abel summation uses bounded partial sums of χ in the nonprincipal case and the bounded discrepancy floor(x)−x in the principal case. It gives

    |K_g(t,u)|≤Cχ Λ^(−1/2)u^(−1) F_g(v),

where one may take

    F_g(v)=|g(v)|+∫_0^∞ e^(−y/2)
                           (|g(v+y)|+|g′(v+y)|)dy.

Young's inequality gives ||F_g||₂≤C(||g||₂+||g′||₂). Consequently

    ||K_g||HS²≤Cχ Λ^(−1)∫_Λ^∞u^(−2)du ||F_g||₂²
                ≤Cχ,g Λ^(−2).

The proof applies to g in W^(1,2)(R); the functions requested in the statement belong to this class, including g₀(t)=.5e^(−|t|), whose first weak derivative is in L². Composing with W and G^(−1/2) yields

    ||V(g)(1−S)Z||HS
      ≤Cχ,g Λ^(−1) ||W|| ||G^(−1/2)||
      =O_B(L^(−B))

for every B. The estimate is dimension-free. No zero-location input is used.

## 2. From the compressed trace to the full projection

Let h∈Cc∞(R), g₀(t)=.5e^(−|t|), and a=(1−∂_t²)h. Then g₀*a=h because (1−∂²)g₀=δ₀. Write T=1−S. Since Z is an isometry,

    ||V(g₀)Z||HS
      ≤||V(g₀)SZ||HS+||V(g₀)TZ||HS
      ≤||V(g₀)S||HS+O_B(L^(−B))=O(sqrt L).

The last equality follows directly from the convolution kernel:
||V(g₀)S||HS²=2L||g₀||₂².

Use Q−SQS=TQ+SQT and cyclicity for finite-rank factors. The first trace term can be written as the Hilbert–Schmidt pairing of V(g₀)Z and V(a)TZ. The second is the pairing of V(a)*TZ and V(g₀)SZ. The reflected conjugate kernel defining V(a)* remains in Cc∞, so Part 1 applies to it as well. Both terms are O_B(L^(1/2−B)). Therefore

    Tr((Q−SQS)V(h))→0.

## 3. Principal polar completion

Let Jψ=(Eζψ,ψ(0),Iψ) in H⊕C². Let P_full project onto J(Ran Π), while Q denotes the embedded constrained theta projection. The constraints are independent for large Λ by the assumed normalized repair. The Gram lower bound implies J is injective: Jψ=0 places ψ in the constrained space, where Eζ is injective. Thus P_full−Q is an orthogonal projection of rank two.

Take a fixed smooth even β supported in 1/4<|u|<1/2 with Iβ=1. With D_r f(u)=r^(−1/2)f(u/r), set

    b_+=D_Λβ,              b_−=.5 F D_Λβ.

The normalized constraint pairs (I/√Λ,ev₀/√Λ) of these profiles form the identity matrix. Their theta norms are bounded uniformly in Λ, by dilation covariance and principal theta–Poisson. Strict-margin graph approximation and the normalized constraint repair imply

    JΠb_+/√Λ→(0,0,1),     JΠb_−/√Λ→(0,1,0).

Because Q has zero polar coordinates, subtracting Q from these vectors preserves their limits. They belong to the rank-two range of P_full−Q. Their Gram matrix tends to the identity, so the orthogonal projection onto their span tends in operator norm to the coordinate projection P_(C²). The difference has rank at most four, whence

    ||P_full−Q−P_(C²)||₁→0.

Dilation D_(e^t) acts on evaluation and mean by e^(−t/2) and e^(t/2), respectively. Its integrated action therefore has polar trace

    ∫_R h(t)(e^(−t/2)+e^(t/2))dt.

Trace-norm convergence permits passage to this trace against the bounded integrated action. This proves the third supplied statement, including the two pole contributions.

## Outcome and scope

All three supplied transfer statements have independent proofs under their explicit inputs. The first holds for the larger smoothing class W^(1,2)(R). The proof uses no RH, no separation or simplicity of zeros, and no dimension-dependent estimate. It does not independently verify the external arithmetic theorem supplying the Gram estimate. The root's proof file had not been read when this record was completed.

## Subsequent targeted check of the manuscript proof

After completing the independent record, this worker opened `paper/trace_transfer.tex` and checked its proof. The manuscript uses a bounded smoothed half-line theta operator, established by a Hilbert–Schmidt multiplier commutator. Its strip interpolation gives exponent 5/16, and the off-diagonal power in the squared commutator kernel is −11/8, which is integrable. In multiplicative variables the Abel bound is |K(y,u)|≤C sqrt(y)u^(−1)A(Λy); integration with du dy/y gives the stated Λ^(−2) squared Hilbert–Schmidt estimate. For the exponential Green kernel, the asserted A(s)=1 below one and A(s)=s^(−3/2) above one are exact. Polarization of k*(h−h′′) supplies general compact tests. The principal density argument, corrected moment vectors, and rank-two projection formula also pass. No correction was required. This later check is targeted review and is separate from the statement-only re-proof above.
