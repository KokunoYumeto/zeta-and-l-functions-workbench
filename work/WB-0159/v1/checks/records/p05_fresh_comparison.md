# Paper 05 — authorized postfreeze comparison

## 1. Outcome, scope, and immutable independent record

**Outcome.** The incoming manuscript and the inspected revision agree with the independent reconstruction on Theorems A–C and their internal mathematical consequences. I found no mathematical counterexample or unresolved internal proof gap in those statements. The multiplicative Kummer coordinates are inverse conventions, and the norm-cubic coordinate maps induce opposite Jacobian identifications; both are reconciled explicitly below. In particular, the target's convention `sigma R = R + T_D` is correct. The target's pairing proof correctly uses a supported **difference** of primitives and cancels the common unrestricted primitive. No assumption that the latter is individually unramified is needed.

The current revision adds analytic rank, finiteness of the entire Sha group, and full BSD as applications of two separately cited October preprints. These additions were absent from the statement-only input. The formal implication to Selmer corank one is checked here. The truth and applicability of those external theorems are not independently certified by this statement-only reconstruction or this comparison; I did not open those other papers. They are explicitly not used to prove A–C. Section 12 records that boundary without promoting finite three-primary control into an independent proof of full BSD.

**Independent freeze, preserved unchanged:**

| Item | Exact value |
|---|---|
| Independent proof | `/workspace/scratch/26bba572f9b0/audit_work/records/p05_fresh_independent.md` |
| Size | 55,553 bytes; 577 lines |
| SHA256 | `9951a2beaf8e6c5a31d738be24899b43725186ca1d6f98620c472920f56d34e3` |
| Freeze | 2026-12-07 00:36:01 UTC |
| Mode | 0444 |
| Statement-only input | `audit_work/records/p05_statement_only_input.tex`, 14,080 bytes |
| Statement-only input SHA256 | `15eefd438bed5f214879bec1b3a52a37bd189a819eb97e3c43e827d527c8fc04` |

Root reported reading all 577 lines in three complete nontruncated chunks and checking the frozen hash before authorizing target comparison. Comparison began at **2026-12-07 00:38:53 UTC**. Nothing in this report is backdated into the independent proof. The reconstructor is GPT-6 Astra, ChatGPT Pro mode; the separate reasoning-effort setting is not exposed by the runtime.

The inspected target snapshots are:

| Snapshot | Path | Size | SHA256 |
|---|---|---:|---|
| Incoming original | `AUDIT_WAITING_PAPERS_20261206/WAITING/papers/05_E_SO_SELMER/source/paper.tex` | 82,619 bytes; 1,821 lines | `e48669de12b47ce843d0fde97a4987b011ba364b2d64187ff5c0f2843e94f16b` |
| Authorized revision | `audit_work/drafts/05_E_SO_SELMER/AUDIT_WAITING_PAPERS_20261206_E_SO_SELMER.tex` | 89,984 bytes; 1,967 lines | `6367e37903e773aa7556af3ba3c6aaf88fc6ebd0c6196105b8e1d62725708c19` |
| Final candidate, same revision path | Same path as authorized revision | 89,991 bytes; 1,967 lines | `211671d591fca84300b49c830256787c70e286dec3ce272ac6c291aed1dab1a1` |

All target locations below use stable TeX labels and section names. The final candidate was separately checked after root supplied its hash. Its complete difference from the inspected revision has three short hunks implementing two editorial changes: “removes ... from” becomes “imposes ... on” in the overview; the Koymans–Smith URL points to the PDF, with the method note correspondingly saying that the citation was pinned to its dated PDF. Neither changes A–C or their proof mathematics. All comparison conclusions therefore apply to the final candidate above.

## 2. Incoming original versus inspected revision

I read the entire authorized revision in five complete nontruncated chunks, then inspected the complete 459-line unified diff against the incoming original. The diff is saved separately as `audit_work/records/p05_target_comparison.diff`, SHA256 `215435e2715e4cd2d0a8c0cd120a04f5cdb2aadae38fc565114e68b2ae01f01d`. The incoming original was read computationally to form that diff; its mathematical text common with the current revision was inspected through the current revision, and all differing passages were inspected in the complete diff. I do not claim a second redundant sequential read of the original.

Theorems A–C, the local images, both matrices, the exact defect proof, the governing extensions, the cochain comparison, both prime constructions, the torsor maps, and the localization proofs are mathematically unchanged between these two snapshots. Changes consist of the title and abstract, more precise historical attribution, references, explanatory proof ideas, the scope/method descriptions, and the external analytic applications. The latter are substantive additional consequences and receive a separate status in Section 12.

For the final candidate I reconstructed the exact inspected snapshot from the incoming original and the saved unified diff, verified its SHA256 as `6367e379...`, and compared it with the actual final file. The complete final delta is saved as `p05_target_final_changes.diff`, SHA256 `4da236be9a2314541970b2e7f74b08ccd91ffe6c29c7eacf4f3c6922d9f29537`. This checks the actual final bytes rather than relying solely on a description of the changes.

The revision now credits Wu–Zhu with the rank-two rank, primary prescription, six forms, fixed-prime Selmer basis, count, and the completed bases deduced from their Kummer basis in the case `n=0`. This is consistent with the independently accessed primary source and with the elementary completed-basis deduction below. The simultaneous nonzero constant-character block is the additional construction being checked here. The revision calls the two matrices classical isogeny descent and adds Elkies–Rogers and Cohen–Pazuki references; I did not open those two newly cited sources during this comparison, and their precise bibliographic/typographical claims are not a new independent source verification by me.

## 3. Exact convention dictionary

Throughout, `A_D: y^2 = x^3 + 16 D^2`, `C_D: y^2 = x^3 - 432 D^2`, `T_D=(0,4D)`, and `phi:A_D -> C_D`, `psi:C_D -> A_D` have composites `[3]`. The coefficient modules and which Sha group each Selmer quotient measures are the same in both proofs:

| Object | Independent freeze | Target | Comparison |
|---|---|---|---|
| `A_D[phi]` | constant `F_3`, generated by `T_D` | same | Identical |
| `C_D[psi]` | `mu_3` | same | Identical module, inverse selected multiplicative coordinate |
| `S_phi` quotient | `Sha(A_D)[phi]` | same | Identical direction |
| `S_psi` quotient | `Sha(C_D)[psi]` | same | Identical direction |
| Integral model | `Y^2 + D Y = X^3`, `x=4X`, `y=8Y+4D` | same model in local proofs | Identical |
| Multiplicative Kummer coordinate | `delta_+ = [Y+D] = [y+4D]` | `delta_- = [Y] = [y-4D]` | `delta_- = delta_+^{-1}` |
| Torsion values | `delta_+(T)=[D]` | `delta_-(-T)=[D]` | Same vector comes from opposite torsion generator |
| Governing cochains | `dh=f cup g`, central coordinate `z=-h` | same | Identical group-coordinate convention |
| Comparison scalars | one nonzero scalar per direction | `epsilon_psi`, `epsilon_phi` | Numerical signs are unneeded; uniformity is needed and proved |
| Norm-cubic map | `F`, as below | `f`, as below | `F = [-1] o tau_T o f`, projectively |

The identity `delta_- delta_+ = 1` follows from `(y-4D)(y+4D)=x^3`; the exceptional torsion values agree by continuity/divisor normalization. Multiplication by `-1` on an `F_3` vector space preserves every subspace, so the **embedded set** of multiplicative Selmer representatives and all homogeneous matrix kernels are unchanged. This is stronger than merely matching dimensions. All local lines and the four local spaces at three are invariant under inversion.

For `uv(u+v)=k` and `R(u,v)=(4k/v,4k(2u+v)/v)`, the two formulas are

\[
 \delta_+R=[u(u+v)^2],\qquad
 \delta_-R=[u^2(u+v)]=\delta_+R^{-1}.
\]

The target's marked formula `[lambda(lambda-1)^2]` is the second expression. No point, isogeny, or curve has changed. Bilinearity gives `Theta(-x,-y)=Theta(x,y)`, and any remaining coefficient or reciprocity choice is one global nonzero scalar in the corresponding governing formula, never an independently selectable sign for each entry.

### 3.1. The rank-one rational rows

In the freeze the moving-prime rows for `delta_+(T)` and `delta_+(P)` are

\[
 t=(1,1,1),\qquad p=(1,0,2).
\]

The target uses `delta_-(-T)` and `delta_-(P)`, whose rows are `t` and `-p=(2,0,1)`. On a fixed prime the corresponding coefficients are `1,2`, since the freeze's `delta_+(P)` has fixed coefficient `1`. Thus the target's Kummer rows at `eq-selmer-rankone-Kummer-rows` give exactly the same rational subspace. Their independence and trivial intersection with the fixed-prime subspace are unchanged.

### 3.2. The rank-two matrix and rational rows

Let the freeze's three moving equations be

\[
 S=(1,1,1,1,1,1),\quad
 L_2=(0,-1,1,1,2,0),\quad
 L_3=(0,0,1,0,1,1).
\]

The target's matrix at `eq-selmer-ranktwo-psi-matrix` has rows `L_2-S`, `L_3`, `S`, modulo three:

\[
 M=\begin{pmatrix}
 2&1&0&0&1&2\\
 0&0&1&0&1&1\\
 1&1&1&1&1&1
 \end{pmatrix}.
\]

This is an invertible row operation, so the kernels are identical, including their embeddings. The freeze's rational moving rows are

\[
 t=S,\quad p=(1,2,1,0,2,0),\quad q=(2,0,0,1,1,2),
\]

with fixed-prime coefficients `1,1,2`. The target chooses `delta_-(-T)`, `delta_-(P)/[k]`, and `delta_-(Q)/[k]`. Their rows are precisely

\[
 t,\ -p-t,\ -q-t
 =
 \begin{pmatrix}
 1&1&1&1&1&1\\
 1&0&1&2&0&2\\
 0&2&2&1&1&0
 \end{pmatrix},
\]

with fixed coefficients `1,1,0`. The change of these three rational generators has determinant one modulo three. Direct exact calculation confirms `M R^t=0`, the stated rank-three minor of `M`, and the stated rank-three minor of `R`. The postfreeze check program records these identities. There is no missing rational class or hidden conductor-nine coordinate.

## 4. Norm-cubic sign: coordinate conjugation versus point cocycle

This resolves the frozen phrase “up to the one fixed inverse convention” completely. Let `L/Q` be cyclic cubic, `chi(sigma)=1`, and let `theta` be a nonzero trace-zero element. Put

\[
 \alpha=U\theta+V\sigma\theta,\qquad
 \beta=\sigma\alpha,\qquad
 \gamma=-\alpha-\beta.
\]

The norm cubic is `27k Z^3 + alpha beta gamma=0`. The target map at `eq-selmer-norm-change` is

\[
 f=[12kZ:4k(\alpha+2\beta):\alpha]
\]

to `Y^2 W=X^3+16k^2 W^3`. On this model translation by `T=(0,4k)` is

\[
 \tau_T[X:Y:W]
 =[X:-Y/2+6kW:-Y/(8k)-W/2].
\]

Conjugating coefficients sends `(alpha,beta)` to `(beta,-alpha-beta)`, and exact substitution gives

\[
 \sigma(f)=\tau_{-T}\circ f.
\]

For the geometric point `R=f^{-1}(O)`, semilinearity gives

\[
 O=\sigma(f(R))=\sigma(f)(\sigma R)
   =\tau_{-T}(f(\sigma R)),
\]

so `f(sigma R)=T`, equivalently **`sigma R=R+T`** for the target action. A conjugated coordinate map with translation `-T` therefore gives point cocycle `+T`. Confusing these two signs would be an error; the target explicitly distinguishes them correctly.

The frozen map, written projectively, is

\[
 F=[-12kZ:4k(\alpha-\beta):\alpha+\beta].
\]

First calculate

\[
 \tau_T f=[12kZ:4k(\alpha-\beta):-(\alpha+\beta)].
\]

Negation on the elliptic plane is `[X:Y:W] -> [X:-Y:W]`. Multiplying all coordinates by `-1` then proves the exact projective relation

\[
 \boxed{F=[-1]\circ\tau_T\circ f.}
\]

Consequently `sigma(F)=tau_T F`, and the point cocycle for the Jacobian identification induced by **F** is `-T`. The frozen observation that cyclic permutation acts by translation `+T` describes conjugation of that coordinate map; it is not the sign of its point cocycle. Composing with elliptic negation yields

\[
 [-1]\circ F=\tau_T\circ f,
\]

which differs from the target map only by rational translation, induces the same Jacobian identification as `f`, and gives point cocycle `+T`. Thus the target's fixed convention is fully recovered. This is a reconciliation of the inverse identification left explicit in the frozen proof, **not an unresolved defect in the target**. The target did not need a correction.

The projective relation, both conjugation identities, `tau_T^3=1`, and the norm-cubic equation identity have now also been checked symbolically in the separate postfreeze program. The underlying curve is the same. Replacing `chi` by `-chi` changes `sigma` to `sigma^{-1}`; the two trace-zero bases differ over `Q`, so it gives the inverse action on that same curve after a rational change of plane coordinates.

## 5. Theorem B: complete matrices, exact defect, and all primary groups

The target location is `thm-selmer-main-descent`; the independent reconstruction is §§2–3.

### 5.1. Every local and global matrix condition

The local calculation agrees in all cases. Away from `3D`, the integral model has discriminant `-27D^4` and good reduction, giving the unramified Kummer subgroup. At `p|D`, `p != 3`, the multiplicative image is `<[D]>`; the freeze proves this uniformly, including two, from `Y(Y+D)=X^3`. At three the image is exactly

\[
\begin{array}{c|c}
h_3(D)&L_3(D)\\\hline
(0,0)&0\\
(0,b),\ b\ne0&\langle(0,1)\rangle\\
(1,b)&\mathbf F_3^2\\
(2,b)&\langle(2,b)\rangle.
\end{array}
\]

The target establishes this by an exact modulo-27 test, while the independent proof gives a direct valuation argument treating nonintegral points as well. The target normalization is valid: after dividing by a repeated coefficient valuation and absorbing cubes, at least two coefficients are units, and a primitive local zero has a unit coordinate attached to a unit coefficient. Normalizing that coordinate to one gives a polynomial value divisible by `27`, with derivative of valuation one; the strict Hensel inequality `3>2` gives sufficiency. A modulo-nine test alone would not have justified the table. The freeze's independent 18-representative search supports, but is not a replacement for, its direct proof.

When `3` does not divide `D`, the local condition forces the valuation at three to be a multiple of three. Hence the proposed support on primes dividing `D` is complete; no extra factor three is missing. In the constant-character direction, global candidates are exactly the conductor-nine character and one conductor-`q` character for each `q|D`, `q=1 mod 3`. Arithmetic Frobenius on uniformizers and the negative local unit character give the target's minus own-prime coefficient and `-w c_3` at three. The freeze derives these same signs, not merely an unsigned transpose. The real condition is trivial. Thus both embedded kernels, including “no additional local equations,” agree exactly.

For `D=1`, both arguments give `S_psi=0`, `S_phi=<chi_3>`, rank zero, and trivial full three-primary Sha on both curves. The special rational point `(12,36)` on `C_1[3]` does not introduce an omitted term into the index formula. The full-three dimension formulas are stated only for `D>1`, as required.

### 5.2. Exact defect with divisible parts retained

Set `X=Sha(A_D)[3^infty]`, `Y=Sha(C_D)[3^infty]`, `f=phi`, `g=psi`, and `a=dim X[f]`, `b=dim Y[g]`. The rational Kummer dimensions sum to `r+1`, giving `a+b=s_phi+s_psi-r-1`. The frozen proof uses Cassels–Tate adjointness on the finite quotients by the maximal divisible subgroups, with divisible parts retained when lifting annihilators, to obtain

\[
 \operatorname{rad}(X[f])=g(Y[3]),\qquad
 \operatorname{rad}(Y[g])=f(X[3]).
\]

Therefore

\[
 U-r=\dim f(X[3])+\dim g(Y[3]).
\]

The target proves the same identity from the full-three Selmer exact sequences. Both give

\[
 \dim\operatorname{Sel}_3(A_D)=s_\phi+s_\psi-t_\psi,
 \qquad
 \dim\operatorname{Sel}_3(C_D)=s_\phi+s_\psi-t_\phi-1.
\]

The asymmetric final `-1` is the rational constant kernel on `A`; the absence of a corresponding term for `A_D` follows from `C_D[psi](Q)=0`. No exchange of `t_phi` and `t_psi` occurs.

The full-primary conclusion is proved, not inferred from dimensions of three-torsion alone. If `U=r`, both isogeny images of three-torsion vanish. If `x in X` had order nine, then `f(x)` would be killed by three because `f(3x)=0`, so `g f(x)=0`; but `g f(x)=3x != 0`, a contradiction. The same argument applies to `Y`. Every larger finite order reduces to order nine, and a nonzero divisible three-primary group contains order-nine elements. Thus `X=X[3]=X[f]` and `Y=Y[3]=Y[g]`, finite elementary groups of dimensions `t_phi,t_psi`.

The target's alternative order-nine argument uses nondegeneracy of the restricted Cassels–Tate form: `<3x,y>=<x,3y>=0` for every three-torsion `y`, contradicting `3x != 0`. Its premise is supplied by the vanishing defect. Both proofs are valid without assuming Sha finite. Conversely, if the full primary groups are killed by the respective isogenies, the two image terms vanish. Under equality, the pullback radicals are precisely the rational Kummer images. This verifies every equivalence and group-size conclusion of B.

### 5.3. Termination and the rank-one criterion

The target's `prop-selmer-pairing-termination` agrees with the independent proof's use of the van Beek–Fisher construction (2018). Local rational points kill the full-torsion lifting obstruction. For a `mu_3` obstruction, global Brauer injectivity applies; for a constant `F_3` obstruction, restriction to `Q(zeta_3)` followed by corestriction reduces to the same fact, since multiplication by two is injective on three-torsion. Consequently the required norm equations have solutions. Enumerating coefficients is a terminating algorithm, even without an efficient running-time assertion.

The target's descent of a norm witness is correct: if `M=K(cuberoot(D))`, `N_{M/K}(xi_0)=a`, and `tau` fixes the real cube root, then `xi=a/(xi_0 tau(xi_0))` lies in `Q(cuberoot(D))` and its norm is `a^3/(a a)=a`. Finite bad-prime support, existence of a nonsingular local point outside evaluation zeros/poles, strict Hensel certification, and exact Hilbert-symbol evaluation give terminating local searches. This does not assume knowledge of the rational rank.

For `cor-selmer-paired-rankone`, a known nontorsion point gives `1<=r<=U`; hence `U=1` is exactly rank one together with the killed-isogeny primary condition. Repeated rational solutions of `[3]Q=P+jT`, `j=0,1,2`, divide the nonzero free integral coefficient by three, so the saturation process terminates. Prime-to-three torsion is harmless because multiplication by three is an automorphism there. The conclusion is a completed basis, and does not claim that its integral index is one.

## 6. Supported governing fields and the two-direction pairing comparison

### 6.1. Support and full groups

The target's `lem-selmer-supported-inflation` proves a general support statement; the freeze independently removes auxiliary inertia for the particular governing fields. The target generalization is valid. For a normalized quotient two-cocycle pulled back to `db` on `G_Q`, the restriction of `b` to the kernel `N` is an invariant homomorphism. Outside `S`, its tame three-primary inertia restriction is zero unless `q=1 mod 3`; in that case the conductor-`q` cubic Dirichlet character spans the possible restriction. Continuity gives only finitely many nonzero restrictions. Subtracting these characters leaves the coboundary unchanged and kills the normal closure of all omitted inertia, so `b` descends to `G_{Q,S}`.

For the target's general independent Selmer classes in `lem-selmer-supported-governing`, local pairwise cups vanish. At a place containing `mu_3`, the multiplicative local Selmer image is a line and so is its dual annihilator; at a place not containing `mu_3`, `H^2(Q_p,F_3)=0` by local duality. This includes three. Restriction to `K` and Brauer reciprocity kill the global cup, and supported inflation supplies the desired primitive. The freeze's special fixed-prime proof uses the same reciprocity plus explicit residue conditions.

Independence of the first coordinates and commutators of their lifts supply every central coordinate, proving the full groups `N_r semidirect C_2` and `N_u`. Real cube roots give the specified complex conjugation `(0,0)iota`. The plus field is totally real because its group has odd order. Rational independent cube classes remain independent over `K`: a norm from a rational class cubed over `K` makes its square a rational cube, hence the class itself is a cube.

The maximal rational abelian subfield of the minus field is `K`; that of the plus field is the compositum `F^+` of the conductor-prime cubic fields. A common nontrivial quotient would be an odd-order quotient of the minus group, and therefore have a nontrivial abelian three-quotient, contradicting its abelianization `C_2`. Thus `H^- cap H^+=Q`. For rank two, valuation independence of `2,3,q_i` gives

\[
 \operatorname{Gal}(\widetilde H^-/K)=N_r\times\mathbf F_3^2,
\]

with conjugation negating both added coordinates. The abelianization over `Q` is still `C_2`, and disjointness with `H^+` still holds. In particular all prescribed conjugacy classes are actual nonempty classes of the compositum, not merely separately compatible projections.

### 6.2. The common unrestricted primitive cancels

The target's `prop-selmer-pairing-comparison` and the freeze's §5 both compare a **composite** multiplier `t`; neither needs to infer a product-prime result from an unjustified one-prime iteration.

With `V=mu_3` or `F_3` and `W=Hom(V,mu_3)`, the relevant sequences are

\[
 0\to\mathbf F_3\to A_n[3]\to\mu_3\to0,
 \qquad
 0\to\mu_3\to C_n[3]\to\mathbf F_3\to0.
\]

Their extension characters are `[n^2]` with compatible identifications; replacing `D` by `Dt` changes the extension by `2 chi_t`. The frozen calculation with the explicit nonrational torsion points establishes the same nonzero, uniform change. All scalar changes in coefficient identifications and Weil pairings are one fixed `kappa != 0` in each direction.

For fixed cocycles `f,g`, choose an abelian section `s_n`, full local point-Kummer lifts `Phi_{n,v}`, and a global two-cochain `e_n` with

\[
 de_n=d(s_n f)\smile g.
\]

The existence of a global full-torsion lift ensures such an `e_n` exists. The local pairing terms are

\[
 ((s_nf-\Phi_{n,v})\smile g)-e_n.
\]

For the supported central cochain `z=-h`, `dz=-f cup g`, so the graded differential gives

\[
 d(\chi_t\smile z)=\chi_t\smile f\smile g.
\]

One may consequently choose

\[
 \boxed{e_{Dt}=e_D+2\kappa\,\chi_t\smile z.}
\]

The **difference** is supported on the old and new ramification set. The individual primitive `e_D` may have other ramification; nothing permits assuming it is unramified there. When the two pairing formulas are subtracted, that same `e_D` cancels at every place. At an old place `t` is a local cube, so the twist identifies the point-Kummer data and the remaining difference is zero. At a new place the fixed classes may be represented by zero local cocycles, so their local lifts may be zero. At every other place the *remaining difference data*—the torsion module, fixed classes, `chi_t`, supported `z`, and selected local Kummer lifts—are unramified; their Brauer-class difference has invariant zero.

This is exactly what the target explicitly states around `eq-selmer-triple-primitive`. The freeze's phrase “Elsewhere all data are unramified” should be read as referring to the remaining comparison data after the common primitive cancels. Taken as a statement about `e_D` itself it would be too strong. This postfreeze report records the precise argument and does not silently alter the frozen text. There is no need to prove a stronger supported triple-primitive theorem, and the target does not assert one.

The surviving terms are a fixed nonzero scalar times

\[
 \sum_{p\mid t}\operatorname{inv}_p(\chi_t\smile z)
 =\frac{\pm1}{3}\sum_{p\mid t}v_p(t)z(\operatorname{Frob}_p).
\]

For an inert Frobenius `(v,z)iota`, squaring gives `(0,2z-B(v,v))`. Conjugation can kill the first coordinate, so its unique normalized central coordinate is `(2z-B(v,v))/2`, not the centre of its square itself. For the plus field, Frobenius is already central on the prescribed kernel of the first coordinates; no half-square normalization occurs. These match the frozen treatment and the target formulas. Changing a supported primitive adds a global supported character; reciprocity and the old-place cube hypothesis make its total new-prime contribution zero.

Finally, if `B` is alternating on an even-dimensional fixed block and `Z` is nondegenerate on `rad B` and zero on a nondegenerate complement, then `B+epsilon Z` is nondegenerate for either `epsilon in F_3^*`. Thus unknown uniform comparison signs cannot obstruct either prescription. Choosing `Z` in this manner avoids assuming the reference pairing is zero or guessing its entries.

## 7. Theorem A: every conclusion

The target location is `thm-selmer-main-rankone`; the frozen proof is §§4–6 and §§8–11.

| Assertion | Independent comparison and conclusion |
|---|---|
| Fixed prime lists exist | The freeze chooses split primes first by Chebotarev in the compositum imposing both directions of cubic residuosity, then inert primes by a CRT progression. The target's inert-first order is equally compatible. The even number of inert fixed primes gives `D=1 mod 9`. |
| Fixed governing fields and arbitrary permitted primitive choices | Section 6 proves support, full groups, disjointness, and primitive-independence. Empty blocks give `H^-=K`, `H^+=Q` as stated. |
| Three moving primes and CRT congruences | With `c=27000D`, the forms are `a,b,ca+b`; their residues are all `2 mod 9`, and all are `1 mod q_i`. Thus `k=-1 mod 9` and all old-place cube requirements hold. |
| Full Selmer dimensions | Fixed rows and columns vanish. The only moving multiplicative relation is `v_1+v_2+v_3=0`, so `s_psi=2m+2`. The only possible extra constant character is conductor nine, and the inert moving condition kills it, so `s_phi=2n`. |
| Marked point and scaling identity | Directly `lambda=p_3/b`, `lambda(lambda-1)=k(30/b)^3`; scaling the given marked point gives exactly the target coordinates. |
| Nontorsion and rank | The rational Kummer rows in §3.1 are independent; only one rational three-torsion dimension is available. Hence rank is at least one. The two fixed nondegenerate pairing blocks have ranks `2m,2n`, so `U=1`. The exact defect gives rank one. |
| Entire primary groups | Equality `U=r` and §5.2 give the finite full groups `(Z/3)^(2n)` on `A_k` and `(Z/3)^(2m)` on `C_k`, not just their three-torsion. |
| Completed bases | Nondegeneracy of all of `S_phi` gives `C(Q)=phi A(Q)` and `psi C(Q)=3A(Q)`. The two independent rational rows form `A(Q)/3A(Q)`, so finite generation gives `Z_3 P + <T>` and `Z_3 phi P` exactly. |
| Absolute continuous cohomology | Positive rank and full-primary finiteness kill `T_3 H^1(Q,E)` by §9.2, yielding the asserted absolute `H^1_cts` groups. |
| Localization | `P-T` generates the local formal group. Therefore `A(Q)^wedge3 -> A(Q_3)` is an isomorphism; `C(Q)^wedge3` injects with image `C_1(Q_3)` and cokernel `(Z/3)^2`. Details are in §9.1. |
| All nonzero primary torsors | Nondegeneracy makes the fixed class spaces isomorphic to the entire primary groups. The diagonal and norm models, with the orientations in §§3–4, give exactly their classes. Local solubility and global insolubility follow from those nonzero Sha classes. |
| Prime-pair count and distinct twist/height counts | The fixed-field prime theorem applies after the compatibility checks in §10. It yields the stated `B^2/(log B)^3`, `X^(2/3)/(log X)^3`, and `H^2/(log H)^3` bounds. |

No additional source assumption on rank, BSD, or finiteness of the entire Sha group enters this table. The fixed-pairing rank is sufficient precisely because the independent defect argument controls all primary orders.

## 8. Theorem C: every conclusion

The target location is `thm-selmer-main-ranktwo`; the frozen proof is §§4–5, §7, and §§8–11.

| Assertion | Independent comparison and conclusion |
|---|---|
| Added radicals and six conjugacy classes | Section 6.1 proves the direct product over `K`, its rational abelianization, and disjointness from the plus field. At `p_2`, `2` is a noncube and `3` a cube; at `p_3`, the roles reverse. Simultaneous reversal under conjugation does not alter the centre. |
| Congruences and local cube multiplier | The six residues are `(5,4,4,5,5,5) mod 9`, so `k=1 mod 9`. At fixed split primes their residues are `(1,1,1,-1,-1,-1)`, giving multiplier `-1`, a cube. At two and fixed inert primes the multiplier is a unit cube. |
| Full multiplicative Selmer group | The exact row transformation in §3.2 identifies the freeze's equations with target `M`. Its rank is three, so `s_psi=2m+3`. Fixed columns are zero. |
| Full opposite Selmer group | Besides the `2n` fixed characters the candidates are conductor nine and conductors `p_2,p_3`. In the independent proof, differences of the inert-prime equations isolate a nonzero multiple of each moving coefficient, and then kill conductor nine. This independently verifies the target transpose argument and gives `s_phi=2n`. |
| Both rational points | Direct multiplication gives `u_P+v_P=-b p_5/30`, `u_Q+v_Q=-ca p_6/15`, and both products `uv(u+v)=k`. Therefore both target points lie on `A_k`. |
| Independent rational classes | The rows in §3.2 have rank three and intersect the fixed subspace trivially. They account for the one torsion direction and two free directions, so rank is at least two. |
| Rank and full primary groups | Only `p_2` contributes the prescribed old central coordinates. Both fixed blocks become nondegenerate, and the pairing bound gives `U=2`. Equality supplies rank two and the full elementary primary groups with dimensions `2n,2m`. |
| Exact completed bases | As in rank one, `C(Q)=phi A(Q)` and `psi C(Q)=3A(Q)`. The three rational rows are a basis modulo three; finite generation gives precisely the two displayed completed bases. |
| Absolute cohomology | The same argument in §9.2 applies to both positive-rank curves with finite full three-primary groups. |
| Local images and rank-one kernels | `P-T` is a formal generator, `Q+T` is formal, and `T` supplies the torsion coordinate. Section 9.1 also verifies the target's additional explicit logarithmic kernel generators. |
| Marked parameter | `lambda=(u_P+v_P)/v_P=-b p_5/(p_4p_6)` and `lambda(lambda-1)=k(30/(p_4p_6))^3`; the usual square/cube scaling gives `P`. |
| Every nonzero primary torsor | The fixed nondegenerate spaces map bijectively to the full primary groups, so the same diagonal/norm models work with this `k`. |
| Quantitative counts | Section 10 gives the `B^2/(log B)^6`, `X^(1/3)/(log X)^6`, and `H/(log H)^6` bounds with bounded fibers. |

The original restriction `m>=n>=0` is preserved. No assertion about realizing the reversed ordered pair was silently added. The empty case uses zero-dimensional symplectic blocks legitimately; the independent exact check also constructs a six-prime empty-block example with the stated auxiliary cube/noncube prescriptions.

## 9. Local three-adic and absolute cohomological consequences

### 9.1. Full local groups, formal generators, and explicit kernels

For either family `k=+1` or `-1 mod 9`, hence `k` is a cube of a unit in `Q_3`. The integral model `Y^2+kY=X^3` is a unit-scaled copy of `Y^2+Y=X^3`. Its singular reduction point `(2,1)` cannot lift: a prospective lift has `X^3=-1 mod 9` and `Y^2+Y=2 mod 9`. Every local point therefore lies in the identity component. Its nonsingular reduction group has the three points represented by `O,T,-T`, giving

\[
 A_k(Q_3)=A_{k,1}(Q_3)\oplus\langle T\rangle
 \simeq\mathbf Z_3\oplus\mathbf Z/3.
\]

For both displayed choices of `P`, its integral coordinates have `v_3(X)=1`, `v_3(Y)=3`. The frozen exact translation formula is

\[
 z_{\mathrm{int}}(P-T)=\frac{X}{Y+k},
\]

which has valuation one and therefore generates the formal group under the logarithm. The target uses the short-model parameter `z_short=-x/y` after the addition formula, whereas the freeze uses `z_int=-X/Y`. Their ratio near infinity is `Y/(2Y+k)`, a three-adic unit with limiting residue `1/2=2 mod 3`. Thus their identical valuation-one conclusions use compatible formal parameters, not conflicting exact formulas.

The integral companion model `Y^2+kY=X^3-7k^2` and the first model have discriminant valuations nine and three, hence are minimal at three. The isogeny `phi` has invariant-differential multiplier one, and induces a formal-group isomorphism. Since it kills `T`, its full local image is `C_{k,1}(Q_3)`. The local `psi` Kummer image is zero by the local-three table. Thus `psi:C_k(Q_3)->A_k(Q_3)` is onto and has trivial rational kernel, while `psi phi=[3]`. It follows that

\[
 C_k(Q_3)/C_{k,1}(Q_3)
 \simeq A_k(Q_3)/3A_k(Q_3)
 \simeq(\mathbf Z/3)^2.
\]

The freeze obtains the same quotient by local Tate duality. These are assertions about the full local point groups: no unaccounted prime-to-three factor is lost by completion.

In rank two, `v_3(u_Q)=v_3(v_Q)=-1` and `v_3(u_Q+v_Q)=2`, so `Q` reduces to `-T`. Put `a=P-T`, `b=Q+T`. Then `a` generates the local formal group, `b` lies in it, and

\[
 \eta=\frac{\log_A b}{\log_A a}\in\mathbf Z_3.
\]

The global completed group has basis `a,b,T` after an invertible torsion adjustment of `P,Q,T`. Locally `b=eta a`, with the torsion coordinate independent. Consequently its kernel is exactly `Z_3(b-eta a)`, the target formula. Applying the formal isomorphism `phi` preserves the logarithmic ratio, kills `T`, and gives exactly `Z_3(phi Q-eta phi P)` on the companion. Both kernels are free rank one, and the asserted images and second cokernel follow. This explicit logarithmic formula is an ancillary target conclusion beyond the shorter statement-only kernel-rank assertion; it has been checked here rather than assumed covered by the freeze.

### 9.2. Absolute, rather than only Selmer, cohomology

The inverse Kummer exact sequence has quotient `T_3 H^1(Q,E)`:

\[
0\longrightarrow E(Q)^{\wedge3}
 \longrightarrow H^1_{\mathrm{cts}}(Q,T_3E)
 \longrightarrow T_3H^1(Q,E)\longrightarrow0.
\]

Surjective rational quotient transitions and the Mittag–Leffler property for finite rational torsion prevent an omitted inverse-limit correction. The target's general positive-rank proposition uses Çiperiani and Stix (2013, Theorem A(3)) to identify maximal divisible Weil–Châtelet and Sha subgroups. The freeze independently gives the needed local-global argument: a compatible three-division chain localizes to zero away from three because local three-primary Weil–Châtelet groups there are finite. At three it annihilates the image of rational points by reciprocity. That image has open closure, so its annihilator is finite and the chain is again zero locally. Therefore the chain lies in `T_3 Sha(E)`, which is zero for these families.

For the general positive-rank ancillary proposition, a nontorsion rational point has a nonzero formal logarithm after taking a suitable multiple, so its closure is open in the one-dimensional local Lie group. The same argument establishes `T_3 H^1(Q,E)=T_3 Sha(E)`. This checks the target's general statement as well as its applications to the two families. Finiteness of `Sha[3^infty]`, which was already proved algebraically, is sufficient; finiteness of the entire Sha group is not an input.

## 10. Artin compatibility and all counting assertions

The analytic input is the independently accessed fixed-field theorem of Frei and Tinková (2025, Theorem 1.4 and Corollary 1.6). Individual Chebotarev theorems would not supply simultaneous primes in these forms. Both proofs check the hypotheses of the prime-constellation theorem.

Put `M=90D` and restrict `(a,b)` to the displayed CRT class. At each prime dividing `M`, every form is a unit: modulo fixed `q_i` the values are all `1` for rank one and `(1,1,1,-1,-1,-1)` for rank two. Modulo 90 they have the stated unit residues. For `ell` not dividing `M`, all pairwise determinants are units because their prime factors lie among `2,3,5` and the divisors of `D`. Thus the forbidden lines are distinct. Their complements have exactly `(ell-1)(ell-2)` or `(ell-1)(ell-5)` points, respectively, and are nonempty since `ell>=7`. The freeze gives the weaker sufficient estimate `ell^2-6ell>0`. Both establish local admissibility.

All first-coordinate and congruence restrictions agree on the maximal abelian subfield `K F^+`. The split/inert pattern is determined by the residue modulo three; every moving prime is `+1` or `-1` modulo each conductor `q_i`, so its cubic character there is zero. Central data are invisible in abelianization. The independence/disjointness arguments in §6 guarantee no further intersection obstruction. Equivalently, after adjoining `Q(zeta_M)`, restrictions agree on its intersection with the governing field. The positive congruence-class density remains compatible with every stated conjugacy class.

A fixed positive box such as `B/2<a,b<B` lies inside the positivity cone, since `c>=54000` in rank two. The forms have finite complexity. Coincident prime values occupy finitely many lines and cost only `O_D(B)` pairs. The fixed-field asymptotic gives positive weighted main terms of order `B^2`; after removing prime powers and logarithmic weights it yields precisely the two prime-pair lower bounds.

The notation `>>_D` is justified even though the definition permits cochain and symplectic choices. For fixed first cocycles, supported primitives differ by characters in a finite-dimensional supported `H^1`; there are only finitely many choices. Orientations, orderings, and symplectic choices are also finite. The minimum of the finitely many positive constants is positive.

The moving primes are distinct and avoid `D`, so `k` is square-free. A fixed `k` has at most `3!` or `6!` assignments to the moving forms, each determining `(a,b)`. Since `k=O_D(B^3)` or `O_D(B^6)`, this gives the stated distinct-twist exponents `2/3` and `1/3`. Distinct positive square-free parameters cannot be related by a rational cube, so they give distinct twists.

In rank one, `lambda=p_3/b` is reduced, determines `(a,b)`, and has height `O_D(B)`. In rank two it is reduced because the six primes are distinct, and has height `O_D(B^2)`. The target bounds each fiber by four through the two numerator and two denominator prime choices. The independent proof gives the stronger bound two: for `s=ca/b`,

\[
 \lambda=-\frac{2(2s-1)}{(s-1)(s-2)}.
\]

This degree-two rational function has at most two values of `s` for a fixed negative `lambda`; each determines the reduced fraction `a/b` and hence the prime pair. Either bound proves the stated parameter counts. No assertion counts tuples as distinct twists or parameters without bounding these fibers.

## 11. Remaining internal ancillary statements and examples

| Target location or assertion | Comparison status and justification |
|---|---|
| `lem-selmer-rational-three-torsion` | Verified for all positive cube-free `D`. The three-division polynomial gives `A[3]=<T>` and `C[3]=0` for `D>1`; `C_1[3]` is generated by `(12,36)`. The triplication numerator reduces the possibility `[3]R=+T` or `-T` to `u^3-96u^2+48u+64=0`. Its residues at `0,...,4 mod 5` are `4,2,4,1,4`, so it has no rational root. Higher three-primary torsion is excluded. The all-`D` no-nine-torsion argument is additional target material, checked postfreeze. |
| `ex-selmer-D6` | Verified: `120^2=24^3+16*6^2`; target Kummer class `96` is `12` modulo cubes and independent of `6` on the prime coordinates `2,3`. The matrices give `s_psi=2`, `s_phi=0`, hence rank one and both full primary groups trivial. |
| `prop-selmer-identified-torsors`, diagonal model | The map `(x,y)=(UV,t U^3+4D)` gives `delta_-=t`. Over a cube root of `t`, it becomes the Fermat cubic and the order-three deck map is fixed-point-free translation. The Jacobian is `C_D`; with the freeze's inverse Kummer identification its class is `t^{-1}`. |
| `prop-selmer-identified-torsors`, norm model | Verified with the exact target point cocycle `+T` in §4. The trace-zero basis and the projective coordinate map are invertible. Translation descent preserves the Jacobian `A_D`. |
| Local and global torsor solubility | Local solubility is equivalent to Selmer membership; a rational point is equivalent to the corresponding class being in the rational Kummer image. The fixed nondegenerate blocks meet those images trivially, so every stated nonzero primary model has no rational point. |
| Opposite vectors | For the diagonal equation, the substitution `(U,V,W)->(V,U,-W)` identifies the parameter `t` model with the `t^{-1}` model up to a nonzero scalar; cube representative adjustments are rational rescalings. For the norm equation the cyclic field is unchanged and the two trace-zero bases are rationally related. In each case the Jacobian identification is inverted. |
| `rem-selmer-opposite-norm-cubics` | Correct: substituting `D=abc`, `t=-a^2/b^2`, `U->-bU/a`, `W->W/(2a)` in the diagonal model gives `(aU^3+bV^3+cW^3)/b`. Its Jacobian coefficient is `-432(abc)^2`. It cannot be `Q`-isomorphic to a positive-coefficient `A_D`, since a rational sixth power cannot change that sign. Thus the opposite classes require the norm models. |
| `ex-selmer-empty-fixed-primes` | The same tuple was found independently before freeze: `(11,191,297191)`, `k=624398291`, point `(392292120,7769881569164)`, and `lambda=297191/191`. Postfreeze exact arithmetic again confirms primality, the curve equation, and the marked scaling identity. |
| `prop-selmer-ranktwo-localization` | The additional explicit `eta` formulas, beyond the main theorem's kernel ranks, are proved in §9.1. |
| “Positive defect” scope statement | Exactly the two nonnegative image dimensions in Theorem B; it neither decides every rank-one specialization nor claims to do so. |
| Overview phrase “removes one relation” | The actual rank-one moving matrix has one independent equation, so “imposes one relation” is the precise wording. This editorial repair is present in the verified final candidate; the displayed matrix and proof were already correct. |
| Computational method note | The manuscript reports other programs and counts, including 81 local pairs, 98 empty-block tuples, and 48,925 height-bounded parameters. I have read those claims as target text but have not read or rerun those other programs. My independent and postfreeze programs are distinctly identified in this record. |

## 12. External analytic additions and bibliographic boundaries

The revised text immediately after Theorem A uses the exact sequence

\[
0\to E(Q)\otimes Q_3/Z_3\to\operatorname{Sel}_{3^\infty}(E/Q)
 \to\Sha(E)[3^\infty]\to0.
\]

Rank one and finite three-primary Sha give Selmer corank one. This deduction is sound and follows from A without any additional analytic input. The next deductions are expressly attributed to:

1. OpenAI (2026a), *The Selmer converse for elliptic curves at every prime*, Theorem 1.1, p. 3, dated 7 October 2026: analytic rank one and finiteness of the entire Sha group.
2. OpenAI (2026b), *Exact Birch–Swinnerton-Dyer formula from low Selmer corank*, Theorem 1.1, p. 3, dated 7 October 2026: the full BSD leading-term formula with that theorem's conventions.

Those title/locator/date exposures come only from the authorized target's text and bibliography. I did not retrieve these papers, read their hypotheses or proofs, or verify those external claims. The initial isolation task prohibited later-paper work, and root's comparison request did not ask me to audit those sources. Accordingly, the present record verifies the arithmetic input to such an application and the fact that A–C do not depend on it; it does not certify the external application unconditionally on my own independent reconstruction. Root's separate source/proof review remains responsible for that added content.

The revised caveats are mathematically appropriate: a completed marked basis controls the three-part of its integral index, so it alone does not determine the full integral Mordell–Weil regulator. This construction likewise does not evaluate the prime-to-three Sha factors. The rank-two families do not acquire a low-corank-one analytic conclusion from the displayed argument.

The Koymans–Smith representation mismatch is also a source-version matter, not an unexplained mathematical sign: my independently accessed HTML endpoint `https://arxiv.org/html/2405.09311v1` displayed an internal manuscript date of 24 August 2026 despite the arXiv-v1 identifier. Root reported that the downloaded PDF v1 has title-page date 16 May 2024, and is handling this separately. The independent proof retains its exact HTML exposure receipt unchanged. This comparison does not pretend that I had instead read the PDF before freezing. A citation pinned to the PDF and its actual date addresses the target bibliography; it does not retroactively change the source representation I saw.

The target additionally cites the 2027 journal issue/26 November 2026 online publication of Frei–Tinková. My independent use was of arXiv v3, 5 November 2025, Theorem 1.4 and Corollary 1.6, whose exact location is retained below. No new journal-page access was made in this comparison. Historical/source claims about Elkies–Rogers, the Cohen–Pazuki missing square, and the other audit runs are target exposures, not independent postfreeze verifications by me.

## 13. Access receipts and postfreeze validation

### 13.1. Complete local and collaboration exposure disclosure

The prefreeze exposure history, including every public search snippet, failed request, full-text page, and selected section, remains in §§13–14 of the immutable independent record. After freezing and before receiving comparison authorization, I did not open the target proof. After authorization the following exposures occurred:

1. Root's message stating it had read all 577 frozen lines, verified the hash, and authorized comparison; it specifically requested the norm-map/Kummer sign reconciliation and common-primitive cancellation check.
2. The current TeX path and expected hash from root. I checked the frozen hash and current hash, and read the current file's size.
3. A filename-only `rg --files` search for `*E_SO_SELMER*`. It exposed the current TeX/PDF filenames, the filename `audit_work/records/REFEREE_E_SO_SELMER.md`, and build-artifact filenames. The referee file, PDF, and build artifacts were **not opened**.
4. The entire current TeX, in ranges 1–400, 401–800, 801–1200, 1201–1600, 1601–1967, each nontruncated. This necessarily exposed its overview, proof, bibliography, method claims, and quoted descriptions of other audit work; no underlying other-agent records were opened.
5. Root's message supplying the incoming original path and hash, the independent frozen hash, the two forthcoming editorial changes, and its separate Koymans–Smith representation review.
6. Incoming original hash and size. An attempted single full diff output was truncated by context; I did not rely on that as a complete read.
7. At 00:42:14 UTC, a Python read of both target snapshots to save the complete 459-line unified diff under my own p05 record path. I read it completely in bounded chunks 1–160, 161–320, 321–459. Its full hash is in §2.
8. Target-label searches, selected re-reads of the already-read current TeX, and selected re-reads of my own frozen proof to make the comparison precise. No other proof/audit record was read.
9. Creation and execution of my own postfreeze convention/example check program. It imports the installed SymPy 1.14.0; it does not access the network or other agents' programs.
10. Messages to root reporting the reconciled signs and supported-difference result. These are internal team messages, not external publication or transmission.
11. Root's final-candidate message supplied TeX SHA256 `211671d5...`, PDF SHA256 `65eef357...`, its 24-page count, and root's own page-inspection report. I then read the final TeX bytes and complete short delta from the exact reconstructed `6367e379...` snapshot, as described in §2. I did not inspect the final PDF or claim root's visual review as my own. A first string-reversal reconstruction omitted the accompanying method-note and preposition changes and therefore failed its expected-hash comparison; it was discarded in favor of exact reconstruction from the saved diff, which passed. No final comparison relied on the failed approximation.

There have been **no new public-source fetches or searches after the independent freeze**, no `collaboration.list_agents` call, no delegate's proof read, no target edits, no global-ledger edits, no later-paper proof inspection, and no library upload. The complete comparison and its checks reside in p05-specific records only.

### 13.2. Separate postfreeze check artifacts

`p05_comparison_checks.py` and `p05_comparison_checks.json` are explicitly postfreeze artifacts. Their exact checks are:

* The projective relation `F=[-1] o tau_T o f`, both conjugation signs, the cubic equation identity, and `tau_T^3=1`.
* The rank-two descent-row transformation and rational-row transformation modulo three, both target minors, and `M R^t=0`.
* The no-rational-root residues for the all-`D` torsion lemma.
* The `D=6` point and Kummer independence.
* The three-prime empty-block example, primality, point, and marked scaling identity.
* The degree-two rank-two parameter map.

All checks passed. They verify algebraic comparisons and examples; they do not replace reciprocity, arithmetic duality, supported cochain arguments, the full-primary proof, or the prime asymptotic. The earlier independent program and JSON remain unchanged and retain their original SHA256 hashes.

### 13.3. Primary literature actually used in the independent reconstruction

The exact prefreeze access scopes and all snippets are in the frozen receipts. These are the principal technical references supporting the reconstruction; no new access is claimed here.

* Çiperiani, M., & Stix, J. (2013). Weil–Châtelet divisible elements in Tate–Shafarevich groups I: The Bashmakov problem for elliptic curves over Q. *Compositio Mathematica, 149*(5), 729–753. Theorem A(3); independently accessed arXiv PDF `https://arxiv.org/pdf/1106.4255v2`.
* Frei, C., & Tinková, M. (2025). *Linear constellations in primes with arithmetic restrictions* (arXiv:2408.17441v3). Theorem 1.4 and Corollary 1.6. `https://arxiv.org/html/2408.17441v3`.
* Koymans, P., & Smith, A. (2024). *Sums of rational cubes and the 3-Selmer group* (arXiv:2405.09311v1, HTML representation as actually served). Sections 2 and 4.1–4.3, especially Proposition 4.1. `https://arxiv.org/html/2405.09311v1`. The internally displayed 2026 date is disclosed in §12 and the frozen receipt.
* van Beek, M., & Fisher, T. (2018). Computing the Cassels–Tate pairing on 3-isogeny Selmer groups via cubic norm equations. *Acta Arithmetica, 185*(4), 367–396. Introductory pairing/radical formulation and explicit construction; accessed PDF `https://arxiv.org/pdf/1711.02432`.
* Wu, H., & Zhu, L. (2026). *Rank-two twists of the Fermat cubic with 3-primary Tate–Shafarevich group (Z/3Z)^(2m)* (arXiv:2611.29541v1). Theorems A–B, relevant construction passages, Lemma 6.2 and Corollary 6.3. `https://arxiv.org/html/2611.29541v1`.

## 14. Final disposition

**Comparison freeze UTC: 2026-12-07 00:50:32 UTC.** The final SHA256, line count, and mode are recorded in the sibling `p05_fresh_comparison_manifest.json` and `p05_fresh_comparison.sha256`; the output hash is not embedded in its own hashed contents.

The main statements and all internal ancillary mathematical conclusions have been compared, including claims broader than the statement-only input: the general supported-inflation lemma, all-parameter no-nine-torsion lemma, terminating pairing searches, finite rank-one criterion and saturation, the general absolute-cohomology proposition, explicit logarithmic localization kernels, diagonal-Jacobian obstruction, and both displayed examples. They agree with the independent reasoning or have been separately verified in this postfreeze comparison.

The two requested delicate comparisons are resolved: the inverse norm-map identification gives exactly the target point cocycle after elliptic negation, and only the supported primitive difference is needed because the same unrestricted `e_D` cancels. Neither is an unresolved target defect. The frozen independent proof is preserved byte for byte, with its original source-representation disclosure and its original convention wording available for audit.

The only conclusions not independently certified by this record are the newly added applications of the two external low-corank analytic theorems, the newly added bibliographic metadata/source typo claims, and the reports of other agents' computations. Their exact scope and exposure are recorded above. No internal mathematical change to A–C is requested by this comparison.
