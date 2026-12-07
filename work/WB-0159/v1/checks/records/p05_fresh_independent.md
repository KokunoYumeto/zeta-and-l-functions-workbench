# Paper 05 — independent reconstruction from statements only

## Status and immutable-freeze declaration

**Conclusion.** I independently reconstructed Theorems A, B, and C, including the full-primary assertions, marked completed bases, absolute continuous cohomology, localization, explicit torsors, and counting assertions. No counterexample was found. Standard arithmetic-duality foundations and the published prime-constellation theorem are explicitly identified below; their general proofs are not claimed as new work. The passage from first Cassels–Tate pairings to the entire primary groups is proved here.

**Only pre-existing local mathematical input read:** /workspace/scratch/26bba572f9b0/audit_work/records/p05_statement_only_input.tex, 14,080 bytes, SHA256 15eefd438bed5f214879bec1b3a52a37bd189a819eb97e3c43e827d527c8fc04. The hash was checked before reading. Reconstruction began at **2026-12-07 00:07:31 UTC**. The target manuscript, its source directory, notes, overview, and other agents' proofs/audits have not been opened. collaboration.list_agents has not been called. No target-proof hints have been received. No proof work was delegated, because reading a delegate's proof before this freeze would breach the isolation boundary.

**Freeze UTC: 2026-12-07 00:36:01 UTC.**

**Reconstructor identity:** GPT-6 Astra, ChatGPT Pro mode; the runtime does not expose a separate reasoning-effort setting.

The actual SHA256 of this complete file is recorded in its sibling p05_fresh_independent.sha256; the output hash is not embedded in its own hashed contents. The freeze makes both files mode 0444. Supplementary arithmetic files are p05_independent_checks.py and p05_independent_checks.json. Public-source access receipts appear below. This record precedes any authorization to compare with the target proof.

## 1. Conventions and elementary geometry

Write \(A=A_D:y^2=x^3+16D^2\), \(C=C_D:y^2=x^3-432D^2\), with \(\phi:A\to C\) of kernel \(\langle T\rangle\simeq\mathbf Z/3\), \(T=(0,4D)\), and \(\psi:C\to A\) its dual. Thus \(\psi\phi=[3]_A\), \(\phi\psi=[3]_C\), and \(C[\psi]\simeq\mu_3\). Dimensions are over \(\mathbf F_3\).

The integral equation
\[
 \mathcal A_D:\quad Y^2+DY=X^3,\qquad x=4X,\quad y=8Y+4D
\]
is useful. One choice of the \(\psi\)-Kummer map is
\[
 \delta(X,Y)=[Y+D],\qquad \delta(T)=[D],\qquad
 \delta(-T)=[D]^{-1}.
\]
Indeed \(Y(Y+D)=X^3\). Reversing the identification \(C[\psi]\simeq\mu_3\) inverts all classes and changes none of the matrix kernels or independence assertions. The diagonal model has the corresponding inverse orientation; its identification is checked in §9.

The 3-division polynomial gives \(A_D(\mathbf Q)[3]=\langle T\rangle\) for positive \(D\): the other possible abscissae satisfy \(x^3=-64D^2\), and their ordinates have square \(-48D^2\). On \(C_D\), other nonzero 3-torsion abscissae satisfy \(x^3=1728D^2\), which is rational only if \(D\) is a rational cube; the abscissa zero has no rational ordinate. Hence \(C_D(\mathbf Q)[3]=0\) for positive cube-free \(D>1\).

For \(\lambda=a/b\) in lowest terms, \(b>0\),
\[
 \lambda(\lambda-1)=\frac{a(a-b)}{b^2}=\frac{ab(a-b)}{b^3}.
\]
Since \(-1\) is a rational cube, the positive cube-free representative is the cube-free part of \(|ab(a-b)|\). Direct substitution verifies the stated marked point. More generally, if \(uv(u+v)=k\), put
\[
 R(u,v)=\left(\frac{4k}{v},\frac{4k(2u+v)}v\right),\qquad
 \lambda=\frac{u+v}{v}.
\]
Then \(R(u,v)\in A_k(\mathbf Q)\), \(\lambda(\lambda-1)=k/v^3\), and \(R(u,v)\) is the normalized marked point. Its Kummer class is
\[
 \delta R(u,v)=[u(u+v)^2]. \tag{1.1}
\]

## 2. Reconstruction of both embedded Selmer matrices

### 2.1. Local \(\psi\)-images away from three

At \(\ell\nmid3D\), the integral equation has good reduction. Its local isogeny condition is unramified; in \(\mathbf Q_\ell^\times/\mathbf Q_\ell^{\times3}\) it is the subgroup represented by units. Thus a global representative's valuation is divisible by three at all such primes. This is the standard good-reduction Kummer condition, also obtained from smooth reduction and the invertibility of three on the formal group when \(\ell\ne3\).

For \(\ell\mid D\), \(\ell\ne3\), let \(e=v_\ell(D)\in\{1,2\}\). The local image is exactly \(\langle[D]\rangle\). To prove this use \(Y(Y+D)=X^3\):

* If \(v_\ell(Y)<e\), \(1+D/Y\) is a cube, and \(Y^2(1+D/Y)=X^3\) forces \([Y]=[Y+D]=1\).
* If \(v_\ell(Y)>e\), \(1+Y/D\) is a cube and \([Y+D]=[D]\).
* If \(v_\ell(Y)=e\) without cancellation, the product has valuation \(2e\), impossible for a cube. With cancellation, \(Y/D=-1+(Y+D)/D\) is a cube, so \([Y+D]=[D]^{-1}\).

The cube map is an automorphism of \(1+\ell\mathbf Z_\ell\), including at two. The torsion point supplies \([D]\). At inert \(\ell\equiv2\pmod3\), this is the entire local cube-class space. At split \(\ell\equiv1\pmod3\), its valuation/unit coordinates give the single equation
\[
 e_\ell\sum_{q\mid D,\ q\ne\ell}v_q\chi_\ell(q)
 -v_\ell\chi_\ell(D/\ell^{e_\ell})=0. \tag{2.1}
\]

### 2.2. The local image at three, proved directly

A nonzero \(x\in\mathbf Q_3\) is a cube exactly when its valuation is divisible by three and its unit part is congruent to \(1\) or \(-1\pmod9\). Thus \(h_3\) identifies the local cube-class group with \(\mathbf F_3^2\).

First suppose \(v_3(D)=0\). For nonintegral \(Y\), its valuation is a negative multiple of three, and \(1+D/Y\in1+27\mathbf Z_3\) is a cube. The equation makes \(Y\), and then \(Y+D\), a cube. For integral \(Y\), a positive valuation of \(Y+D\) is divisible by three, because \(Y\) is a unit. Thus the image lies in the unit line. If \([D]\ne1\), the torsion point generates that line. If \([D]=1\), change by a local cube to \(D=1\). Reduction modulo nine shows that \(Y(Y+1)\) can be a cube only when \(Y\equiv0\) or \(-1\pmod9\): its residue must be \(0,1,-1\). In the first case \(Y+1\) is a cube; in the second \(Y\) is a cube, so the equation makes \(Y+1\) a cube. The image is zero.

If \(D=3d\), \(3\nmid d\), the torsion class has valuation coordinate one. There is also a nonzero unit class. When \(d\equiv1\pmod3\), choose \(Y=2\); when \(d\equiv2\pmod3\), choose \(Y=5\). Then \(Y(Y+D)\equiv1\pmod9\), hence has a cube root in \(\mathbf Q_3\), whereas \(Y+D\equiv5\) or \(2\pmod9\), respectively. The two independent classes give all of \(\mathbf F_3^2\).

If \(D=9d\), \(3\nmid d\), a unit \(Y\) satisfies \(Y^2\equiv1\pmod9\), whence \([Y+D]=1\). Negative valuations again give the trivial class; valuation one is impossible. If \(v_3(Y)>2\), the equation forces \(v_3(Y)\equiv1\pmod3\), at least four, and \((Y+D)/D\in1+9\mathbf Z_3\) is a cube. If \(v_3(Y)=2\), cancellation is necessary and \(v_3(Y+D)\equiv1\pmod3\), at least four; now \(Y/D\equiv-1\pmod9\), so \([Y+D]=[D]^{-1}\). The image is exactly \(\langle[D]\rangle\).

This proves all four cases of \(L_3(D)\). In particular, if \(3\nmid D\), no extra global factor three is permitted in a Selmer representative.

### 2.3. Global matrices, including the dual signs

The preceding conditions and the trivial odd-primary real condition show that every global \(\psi\)-Selmer class is uniquely represented by \(\prod_{p\mid D}p^{v_p}\), subject exactly to (2.1) and \(h_3(t)\in L_3(D)\). This proves necessity and sufficiency of the embedded \(\psi\)-matrix.

Local Tate duality makes the \(\phi\)-Kummer condition the exact annihilator of the \(\psi\)-condition under evaluation of a cubic character on a cube class. Global cubic characters unramified outside \(3D\) are generated by the conductor-nine character and one conductor-\(q\) character at each \(q\mid D\), \(q\equiv1\pmod3\). Away from three, a ramified cubic character requires \(q\equiv1\pmod3\) and has conductor exponent one; at three every such character factors through nine. Kronecker–Weber then gives all candidates and no others.

For arithmetic Frobenius normalization, the local value of the global conductor-\(p\) character on a \(p\)-adic unit is the negative of the stated residue character. Other global characters take their Frobenius values on the uniformizer \(p\). Evaluation on \(D\) gives
\[
 \sum_q c_q\chi_q(p)=0\quad(p\mid D,\ p\equiv2\pmod3)
\]
and
\[
 e_p\sum_{q\ne p}c_q\chi_q(p)-c_p\chi_p(D/p^{e_p})=0
 \quad(p\mid D,\ p\equiv1\pmod3).
\]
At three the local conductor-nine character is zero on the uniformizer and negative on the chosen unit coordinate; the other characters are unramified. Pairing with \((v,w)\in L_3(D)\) gives
\[
 v\sum_{q\ne3}c_q\chi_q(3)-wc_3=0.
\]
Support already enforces every good-prime condition, and there is no further real condition.

For \(D=1\), the cube-class support is empty and the only character candidate is unrestricted because \(L_3(1)=0\). Thus \(S_\psi=0\) and \(S_\phi=\langle\chi_3\rangle\). The isogeny index identity gives \(r+1\le s_\phi+s_\psi=1\), so \(r=0\), and both isogeny Sha kernels vanish. The composites being multiplication by three, both entire three-primary groups vanish.

## 3. Exact paired defect and the full-primary conclusion

For \(D>1\), put
\[
 X=\Sha(A_D)[3^\infty],\quad Y=\Sha(C_D)[3^\infty],\quad
 f=\phi:X\to Y,\quad g=\psi:Y\to X.
\]
Write \(a=\dim X[f]\), \(b=\dim Y[g]\), and let \(d_\phi,d_\psi\) be the rational isogeny Kummer dimensions. The Kummer exact sequences and rational torsion give
\[
 s_\phi=d_\phi+a,\quad s_\psi=d_\psi+b,\qquad
 d_\phi+d_\psi=r+1. \tag{3.1}
\]

The external arithmetic-duality foundations are: Cassels–Tate pairings are alternating on these elliptic curves, their kernels are the maximal divisible subgroups, and \(f,g\) are adjoint. No finiteness of \(X,Y\) is assumed.

Here is the annihilator argument with divisible parts retained. Finiteness of \(X[3]\) implies \(X\simeq(\mathbf Q_3/\mathbf Z_3)^d\oplus X_0\), with \(X_0\) finite, and similarly for \(Y\). This follows by compact Nakayama on the Pontryagin dual: its quotient by three is finite and it is a complete compact \(\mathbf Z_3\)-module. On the finite quotients by the divisible parts the pairings are perfect. Also \(g(Y_{\rm div})=X_{\rm div}\), \(f(X_{\rm div})=Y_{\rm div}\), because both composites are multiplication by three. Adjointness therefore gives
\[
 (X[f])^\perp=gY,\qquad (Y[g])^\perp=fX. \tag{3.2}
\]
There is no kernel-versus-quotient ambiguity: if \(f(x)\) is divisible, choose a divisible \(d\) with \(f(d)=f(x)\), so \(x-d\in X[f]\).

Intersecting (3.2) with the kernel gives
\[
 \operatorname{rad}(X[f])=g(Y[3]),\qquad
 \operatorname{rad}(Y[g])=f(X[3]). \tag{3.3}
\]
For example, \(x=g(y)\) and \(f(x)=0\) imply \(3y=fg(y)=0\), proving the equality in both directions. Thus
\[
 t_\phi=a-\dim g(Y[3]),\qquad t_\psi=b-\dim f(X[3]),
\]
and (3.1) proves exactly
\[
 s_\phi+s_\psi-1-t_\phi-t_\psi-r
 =\dim f(X[3])+\dim g(Y[3]). \tag{3.4}
\]

For completeness, the full 3-Selmer dimensions follow from the coefficient sequence \(0\to A[\phi]\to A[3]\to C[\psi]\to0\). Its Selmer kernel has dimension \(s_\phi\), since \(C[\psi](\mathbf Q)=0\). Its image in \(S_\psi\) is the preimage of \(f(X[3])\): lift a class of \(X[3]\) to \(\Sel_3(A)\), and adjust the remaining difference by a rational Kummer class. By (3.3) this image has dimension \(s_\psi-t_\psi\). Dually, the kernel coming from \(S_\psi\) has dimension \(s_\psi-1\), because \(A[\phi](\mathbf Q)/\psi C[3](\mathbf Q)\) has dimension one for \(D>1\). Therefore
\[
 \dim\Sel_3(A)=s_\phi+s_\psi-t_\psi,\qquad
 \dim\Sel_3(C)=s_\phi+s_\psi-t_\phi-1.
\]

**Why equality controls all primary torsion.** Equality in (3.4) means \(f(X[3])=g(Y[3])=0\). If \(x\in X\) had exact order nine, then \(3f(x)=f(3x)=0\), so \(f(x)\in Y[3]\) and \(3x=gf(x)=0\), contradiction. Every higher-order or nonzero divisible primary group contains an order-nine element. Thus \(X,Y\) are killed by three, and \(f,g\) are zero. Conversely the two killed-isogeny conditions give equality. These groups are finite because their 3-torsion is finite, and their dimensions are \(t_\phi,t_\psi\). Equation (3.3) now identifies the pullback radicals with the rational Kummer images.

Both pairings are exactly computable by finite descent, the relevant cubic norm equations, and finitely many local symbols. The norm and pairing procedures in van Beek and Fisher (2017) cover both rational-kernel types here. This is an algorithm for the pairings, not a purported algorithm deciding every rank-one specialization. This completes Theorem B.

## 4. Fixed primes and supported governing fields

Let \(r=2m,u=2n\). The prime lists exist: choose the \(u\) split primes successively to split in \(\mathbf Q(\zeta_9)\), all previous conductor-prime cubic fields, and all previous \(\mathbf Q(\zeta_3,\sqrt[3]{q_i})\). Complete splitting is compatible in the compositum, and Chebotarev gives infinitely many choices. This ensures both directions of the mutual residue conditions. Choose the remaining primes by Dirichlet in the progression \(8\pmod9\), \(1\pmod{\prod_{i\le u}q_i}\), avoiding earlier choices. There are an even number of inert fixed primes, so \(D\equiv1\pmod9\).

The pairwise cups of the real-radical Kummer cocycles \(f_i\), valued in \(\mu_3^{\otimes2}\simeq\mathbf F_3\), vanish locally. At three each \(q_i\) is a cube; at an inert \(q_i\) every unit is a cube; at a split \(q_i\) the mutual residue condition supplies the cube; elsewhere both classes are unramified and unramified \(H^2\) is zero. The real place contributes no 3-cohomology. Restrict to \(K=\mathbf Q(\zeta_3)\), apply Brauer local-global injectivity, and corestrict: multiplication by two is injective on the relevant 3-group. The global cups vanish.

For \(\chi_i\smile\chi_j\) the same reasoning works: at \(q_i\) the other character is zero locally by mutual residuosity, at \(q_j\) vice versa, and elsewhere both are unramified. Restriction to \(K\) again proves global vanishing. Hence the two systems \(dh^-_{ij}=f_i\smile f_j\), \(dh^+_{ij}=\chi_i\smile\chi_j\) have global solutions.

Their support can be made exactly as required. A continuous finite-valued cochain factors through a finite quotient, so the associated group homomorphism cuts out a finite extension, initially perhaps ramified elsewhere. At an auxiliary \(\ell\nmid3D\), inertia has zero first coordinates and lies in the central exponent-three subgroup. It is tame. The tame Frobenius relation and centrality force nontrivial inertia to have \(\ell\equiv1\pmod3\). Subtract suitable multiples of the conductor-\(\ell\) cubic Dirichlet character, coordinate by coordinate, to cancel that inertia. This introduces no other ramification and preserves the coboundary equations. There are only finitely many auxiliary primes. This proves supported existence for both systems, without assuming away a supported lifting obstruction.

The inhomogeneous coboundary formula verifies the asserted homomorphisms to \(N_r\rtimes\langle\iota\rangle\) and \(N_u\). The involution preserves multiplication because its cross term is \(v_iw_j\). Valuations prove independence of the Kummer first coordinates over \(K\); distinct conductors prove independence of the constant character coordinates. Commutators of lifts of coordinate vectors span every central coordinate, so both group images are full. Complex conjugation has \(f_i(c)=0\) and \(h^-_{ij}(c)=0\), the latter from \(c^2=1\), hence maps to the stated \(\iota\).

The maximal abelian subextension of \(H^-/\mathbf Q\) is \(K\): commutators with \(\iota\) kill all first coordinates, and commutators of first coordinates kill the centre. The maximal abelian subextension of \(H^+\) is the compositum \(F^+\) of the conductor-\(q_i\) cubic fields. Further,
\[
 H^-\cap H^+=\mathbf Q.
\]
A nontrivial common quotient would be a nontrivial 3-group quotient of the minus group. Every nontrivial finite 3-group has a nontrivial abelian 3-quotient, but the minus group's abelianization is \(\mathbf Z/2\). Thus the paired prescriptions genuinely define classes in the compositum.

For C, valuation independence of \(2,3,q_i\) over \(K\) gives
\[
 \operatorname{Gal}(\widetilde H^-/K)=N_r\times\mathbf F_3^2.
\]
Indeed every abelian subextension of \(H^-/K\) lies in its first-coordinate Kummer field, and the two new radicals are independent of it. Conjugation negates all first and new Kummer coordinates. The maximal abelian subextension over \(\mathbf Q\) remains \(K\), and the intersection with \(H^+\) remains \(\mathbf Q\). All six prescribed classes therefore exist as actual classes.

## 5. Pairing variation, including the composite multiplier and both signs

The needed comparison is broader than a single-prime replacement. Let \(k=Dt\), with \(t\) supported on new primes \(R\), and assume:

1. \(t\) is a cube at \(S_0=\{\infty,2,3\}\cup\{q_i\}\).
2. The fixed classes belong to the relevant isogeny Selmer groups at both \(D\) and \(k\).
3. At \(R\) they can be represented by zero local cocycles, and the supported cochains are unramified.

Then fixed nonzero scalars \(\epsilon_-,\epsilon_+\in\mathbf F_3^\times\), common to every entry of their respective matrices, give
\[
 B_k^\pm=B_D^\pm+\epsilon_\pm\sum_{p\in R}v_p(t)Z_p^\pm, \tag{5.1}
\]
where \(Z_p^\pm\) is the central coordinate of a zero-first-coordinate Frobenius representative.

Here is the cochain justification, so a one-prime theorem is not misapplied. The relevant 3-division extensions are \(0\to M^D\to V_n\to M\to0\), with \(M=\mu_3\), \(V_n=A_n[3]\) for the minus pairing, and \(M=\mathbf F_3\), \(V_n=C_n[3]\) for the plus pairing; here \(M^D=\operatorname{Hom}(M,\mu_3)\). Under fixed additive splittings, the difference between the extension cocycles for \(k,D\) is a fixed nonzero scalar times \(a=[t]\in H^1(\mathbf Q,\mu_3)\).

This last assertion can be verified without an abstract deformation claim. For \(\alpha^3=n\), on \(A_n[3]\) take \(T=(0,4n)\) and \(Q=(-4\alpha^2,4n\sqrt{-3})\). On \(C_n[3]\) take \(S=(0,12n\sqrt{-3})\) and \(R=(12\alpha^2,36n)\). The CM automorphism \(\zeta\) sends \(Q\) to \(Q+cT\) and \(R\) to \(R+c'S\), with \(c,c'\in\mathbf F_3^\times\): \(\zeta-1\) has precisely the indicated isogeny kernel, and these chosen points are outside it. Thus the dependence on the Kummer cocycle of \(\alpha\) occurs in the off-diagonal action as twice that cocycle times a fixed nonzero coefficient. Replacing \(n\) by \(nt\) changes it by \(2a\), with the usual cyclotomic factor on the \(\mu_3\) line. The Weil pairing fixes the same scalar for every pair of Selmer classes.

For fixed cocycles \(f,g\), and \(dh=f\smile g\), the differential of the defining Cassels–Tate two-cochain consequently changes by \(\lambda a\smile f\smile g\), \(\lambda\ne0\). But
\[
 d(a\smile h)=-a\smile dh=-a\smile f\smile g,
\]
so the two-cochain can be changed by \(-\lambda a\smile h\). At \(S_0\), choose embeddings making the fixed cube root of \(t\) local: \(a=0\), and the local curves and full Kummer conditions are identified. At \(R\), use zero local lifts of \(f,g\). Elsewhere all data are unramified, with zero local invariants. The local correction terms cancel, leaving a nonzero uniform multiple of
\[
 \sum_{p\in R}\operatorname{inv}_p(a\smile h)
 =\frac13\sum_{p\in R}v_p(t)h(\operatorname{Frob}_p)
\]
up to one uniform reciprocity sign. The group coordinate is \(-h\), proving (5.1). This uses the standard Weil-pairing definition of Cassels–Tate as in Koymans and Smith (2024, §4.3), while explicitly extending the argument to the composite multiplier. For the plus pairing one can equivalently take their \(d=-432\) and rescale \(E_{11664,n}\) to \(A_n\); all coefficient identifications remain nonzero and uniform. A numerical sign is unnecessary here.

At an inert moving prime, conjugation can kill the first coordinate in \(N_r\rtimes\langle\iota\rangle\), because two is invertible. Among zero-first-coordinate representatives, \((0,Z)\iota\) is unique: its square is the central element \(2Z\). This is the representative making every Kummer cocycle zero locally. Split prescribed central elements already have this property. Constant characters at the moving primes are zero because their conductor-prime residue values are zero. Thus condition 3 holds for both signs.

A change of supported cochains adds global cubic characters supported at \(3D\). The total change in (5.1) is their evaluation on \(t\), zero by condition 1 and reciprocity. Therefore all permitted supported cochain choices work.

For both families, \(t\) is a cube at \(S_0\). Its residues at three are \(-1\) and \(1\pmod9\), respectively. At a fixed split prime it is \(1\) or \(-1\), since \(a,b\equiv1\pmod D\). At fixed inert primes and two it is a unit cube; it is positive at infinity. At the reference parameter \(D\), the fixed blocks of both descent matrices are zero and \(L_3(D)=0\), so every \(q_i\) and every indicated \(\chi_i\) lies in its respective reference Selmer group. Sections 6–7 check their membership at \(k\), completing condition 2. The prescribed sums of central coordinates are exactly \(Z^-,Z^+\), so
\[
 B_k^-=B_D^-+\epsilon_-Z^-,\qquad
 B_k^+=B_D^++\epsilon_+Z^+.
\]
The radical of an alternating form on an even-dimensional space has even dimension. Decompose the space as that radical plus a nondegenerate complement. By construction \(Z\) is nondegenerate on the former and zero on the latter, so \(B+\epsilon Z\) is nondegenerate for every \(\epsilon\ne0\). This establishes the required pairing ranks without guessing the reference pairing or its sign.

## 6. The three-prime construction and rank one

Here \(c=27000D=D\,30^3\). All three moving primes are \(2\pmod9\), \(1\pmod D\), and inert in \(K\). Thus \(k\equiv-1\pmod9\).

At fixed split primes all off-diagonal residues in the \(\psi\)-matrix vanish, and there are no moving split rows. At three, \(\chi_3(p_j)=1\) and \(\chi_3(q_i)=0\), so the only moving relation is
\[
 v_1+v_2+v_3=0.
\]
Hence \(s_\psi=r+2\), with a direct \(r\)-dimensional fixed-prime subspace. In the dual matrix any moving inert prime kills the conductor-nine coefficient; all fixed conductor-\(q_i\) characters vanish there. All their remaining rows are zero by the hypotheses. Therefore
\[
 S_\phi=\langle\chi_{q_1},\ldots,\chi_{q_u}\rangle,\qquad s_\phi=u.
\]

Take \(v=b/30\), \(u_0=ca/30=D\,30^2a\). Then \(u_0v(u_0+v)=k\), and §1 gives exactly the point and marked parameter of A. Equation (1.1) yields
\[
 \delta(T)=[k],\qquad \delta(P)=[Dp_1p_3^2].
\]
Their moving exponent vectors \((1,1,1)\), \((1,0,2)\) are independent and form the moving kernel. Thus \(T,P\) and the \(q_i\) give a basis of \(S_\psi\).

This proves \(P\) is nontorsion. The rational 3-primary torsion has 3-rank one. Moreover \(\delta(T)=[k]\ne1\), so \(T\) cannot be three-divisible rationally, excluding order-nine torsion. Its entire Kummer contribution is the line of \(T\), outside which lies \(P\).

Section 5 gives \(t_\phi=u\) and \(t_\psi\ge r\). The two rational Kummer classes lie in the latter radical, so \(t_\psi\le(r+2)-2=r\). Thus \(t_\psi=r\), and \(U=1\). Since the rank is at least one, (3.4) forces rank one and zero defect. Therefore
\[
 \Sha(A_k)[3^\infty]\simeq(\mathbf Z/3)^u,\qquad
 \Sha(C_k)[3^\infty]\simeq(\mathbf Z/3)^r,
\]
with the killed-isogeny properties, not just 3-torsion dimensions.

## 7. The six-prime construction and rank two

Put \(t_0=ca\), \(c=54000D=2^4\,3^3\,5^3D\). The six residues modulo nine are \(5,4,4,5,5,5\), and their fixed-prime residues are \(1,1,1,-1,-1,-1\). Thus \(k\equiv1\pmod9\), and only \(p_2,p_3\) split in \(K\). The extra Kummer conditions give
\[
 \alpha=\chi_{p_2}(2)\ne0,\quad\chi_{p_2}(3)=0,\qquad
 \chi_{p_3}(2)=0,\quad\beta=\chi_{p_3}(3)\ne0,
\]
and every \(q_i\) is a cube at both split primes. Arbitrary primitive-root choices can change the signs of \(\alpha,\beta\); their nonzero values are sufficient.

Set \(A_0=\chi_{p_2}(a)\), \(A_1=\chi_{p_3}(a)\). Reduction of the linear forms gives
\[
 \begin{array}{c|ccccc}
 &p_1&p_3&p_4&p_5&p_6\\ \hline
 \chi_{p_2}&A_0&A_0+\alpha&A_0+\alpha&A_0+2\alpha&A_0
 \end{array}
\]
and
\[
 \begin{array}{c|ccccc}
 &p_1&p_2&p_4&p_5&p_6\\ \hline
 \chi_{p_3}&A_1&A_1&A_1&A_1+\beta&A_1+\beta.
 \end{array}
\]
Every moving prime has \(\chi_3\)-value two, every fixed prime value zero. Subtracting the three-row relation eliminates \(A_0,A_1\) from the split rows. The complete moving \(\psi\)-system is
\[
 S=\sum_{j=1}^6v_j=0,\qquad
 -v_2+v_3+v_4+2v_5=0,\qquad
 v_3+v_5+v_6=0. \tag{7.1}
\]
The three rows are independent, and all fixed columns are zero. Hence \(s_\psi=r+3\).

For the \(\phi\)-matrix the only extra candidates are \(\chi_3,\chi_{p_2},\chi_{p_3}\). Subtracting the inert equations at \(p_1,p_4,p_5\) gives
\[
 2c_3+A_0c_{p_2}+A_1c_{p_3}=0,\quad
 \alpha c_{p_2}=0,\quad \beta c_{p_3}=0.
\]
Thus all three extra coefficients vanish. The fixed characters satisfy every row, so \(S_\phi=\langle\chi_{q_i}:i\le u\rangle\), \(s_\phi=u\).

The two point formulas satisfy the cubic identity exactly:
\[
 u_P+v_P=-bp_5/30,\qquad u_Q+v_Q=-ca p_6/15,
\]
and each \(uv(u+v)=Dabp_3p_4p_5p_6=k\). Their Kummer classes are
\[
 \delta(P)=[Dp_1p_2^2p_3p_5^2],\qquad
 \delta(Q)=[D^2p_1^2p_4p_5p_6^2].
\]
Together with \(T\), their moving vectors are
\[
 (1,1,1,1,1,1),\quad (1,2,1,0,2,0),\quad (2,0,0,1,1,2).
\]
They satisfy (7.1) and are independent: the \(p_2,p_3\) coordinates first kill the coefficients of the first two, then the \(p_4\) coordinate kills the third. They form the moving kernel and, with the fixed \(q_i\), all of \(S_\psi\). Rational torsion contributes only the line of \(T\), so \(P,Q\) are independent modulo torsion. More formally, a dependence in the free quotient gives an integral relation with relatively prime coefficients, after allowing a torsion right-hand side. Applying \(\delta\) forces both coefficients divisible by three, a contradiction.

The pairing on the \(r\) fixed \(\psi\)-classes is nondegenerate by §5; its radical has the three rational classes, so \(t_\psi=r\). Also \(t_\phi=u\). Thus \(U=2\), and the rank is at least two. The exact defect proves rank two, zero defect, and precisely the two asserted finite elementary primary groups.

Finally
\[
 \frac{u_P+v_P}{v_P}=-\frac{bp_5}{p_4p_6},\qquad
 \lambda(\lambda-1)=k\left(\frac{30}{p_4p_6}\right)^3,
\]
so the marked identity also agrees exactly.

## 8. Completed global bases and exact local maps

In both families \(t_\phi=s_\phi\), so the rational \(\phi\)-Kummer image is zero: \(C_k(\mathbf Q)=\phi A_k(\mathbf Q)\). Hence \(\psi C_k(\mathbf Q)=3A_k(\mathbf Q)\). The independent rational vectors above form a basis of \(A_k(\mathbf Q)/3A_k(\mathbf Q)\). Its rational 3-primary torsion is exactly \(\langle T_k\rangle\). Compact Nakayama, or the structure theorem for finitely generated abelian groups, gives the asserted completed bases on \(A\). Since \(C_k(\mathbf Q)[3]=0\) and \(\phi\) is onto, its completion has exactly the asserted \(\phi P\), or \(\phi P,\phi Q\), basis. This proves saturation, not merely point independence.

For the local structure, \(k\equiv\pm1\pmod9\) is a cube in \(\mathbf Q_3\); the local curves are unit-scaled copies of \(A_1,C_1\), preserving formal subgroups. The only singular reduction point of \(Y^2+Y=X^3\) modulo three is \((2,1)\). It has no lift: \(X=-1+3t\), \(Y=1+3s\) give \(X^3\equiv-1\pmod9\) but \(Y^2+Y\equiv2\pmod9\). Every local point therefore reduces nonsingularly or to infinity. The nonsingular reduction group has the three points \(O,(0,0),(0,2)\), generated by \(T\). The formal logarithm identifies \(A_{1,1}(\mathbf Q_3)\) with \(3\mathbf Z_3\). Hence
\[
 A_k(\mathbf Q_3)=A_{k,1}(\mathbf Q_3)\oplus\langle T_k\rangle
 \simeq\mathbf Z_3\oplus\mathbf Z/3. \tag{8.1}
\]

For both choices of \(P\), its coordinates on \(Y^2+kY=X^3\) have \(v_3(X)=1\), \(v_3(Y)=3\): in A, \(X=30k/b\), \(Y=kca/b\); in C's rank-two construction, \(X=30k/(p_4p_6)\), \(Y=-kca p_3/(2p_4p_6)\). The chord formula for translation by \(-T\) gives the exact formal parameter
\[
 z(P-T)=\frac{X}{Y+k}.
\]
It has valuation one, so its logarithm generates \(3\mathbf Z_3\). Thus \(P,T\) generate the whole group (8.1), in either rank.

For \(C\), use \(Y^2+kY=X^3-7k^2\), obtained by the same \(x=4X,y=8Y+4k\) change. Both equations are minimal at three: they are unit twists of those for \(k=1\), with discriminant valuations three and nine, less than twelve. The Vélu map \(A\to C\) has invariant-differential multiplier one, and the coordinate changes have the same scaling. Its formal power series has unit linear coefficient and is an isomorphism of the two formal groups. Since it kills \(T\),
\[
 \phi A_k(\mathbf Q_3)=C_{k,1}(\mathbf Q_3),
\]
generated by \(\phi P\). The local \(\psi\)-image is zero by §2.2. Duality therefore makes
\[
 C_k(\mathbf Q_3)/\phi A_k(\mathbf Q_3)
 =H^1(\mathbf Q_3,\mathbf F_3)\simeq(\mathbf Z/3)^2. \tag{8.2}
\]

The rank-one map on \(A\) is an isomorphism by its explicit basis; that on \(C\) is injective with image \(C_1\) and cokernel (8.2). In rank two the same local generators give surjections onto \(A_k(\mathbf Q_3)\) and \(C_{k,1}(\mathbf Q_3)\). Their kernels have rank one over \(\mathbf Z_3\) and are torsion-free, because the only global 3-primary torsion \(T\) injects locally.

## 9. Explicit torsors and every nonzero primary class

Nondegeneracy on the fixed \(\psi\)-classes makes their span disjoint from the rational Kummer image. Its dimension equals \(\dim\Sha(C_k)[3^\infty]=r\), so it identifies that entire primary group. The same argument for the fixed characters identifies the entire \(u\)-dimensional primary group of \(A_k\).

For a cube class \(d\), consider
\[
 V^3-d^2U^3-8kdW^3=0. \tag{9.1}
\]
On \(W=1\), set \(y+4k=V^3/d\), \(y-4k=dU^3\), \(x=UV\); the difference is \(8k\), the product \(x^3\), giving its isogeny-covering map to \(A_k\). Over \(\mathbf Q(\sqrt[3]d)\), rescale \(U\) by \(d^{2/3}\), \(W\) by \(d^{1/3}\); it becomes \(V^3-U^3=8kW^3\), a copy of the Fermat cubic \(C_k\). Its deck action, in the rescaled coordinates and up to a projective scalar, is \((V,U,W)\mapsto(\zeta^2V,\zeta U,W)\). Its only projective eigenpoints are coordinate points, none lying on the smooth cubic. It is therefore a fixed-point-free order-three automorphism, hence a translation by a nonzero point of the \(\mu_3\) isogeny kernel. Translation descent preserves the Jacobian, proving that it is \(C_k\). Relative to \(\delta=[y+4k]\) its class is \(d^{-1}\); with the inverse Kummer identification it is \(d\), as in the statement. Inverting \(d\) exchanges the cubic terms after rational rescaling and a sign on \(W\), giving the same underlying curve and inverse Jacobian identification.

For \(0\ne\chi=\sum e_i\chi_i\), let \(L\) be its cyclic cubic field. A nonzero trace-zero \(\theta\) has \(\theta,\sigma\theta\) as a rational basis of the trace-zero plane: otherwise \(\sigma\theta=a\theta\), \(a\in\mathbf Q\), would imply \(a^3=1\), \(\theta\in\mathbf Q\), and then \(\theta=0\). Put
\[
 l_1=U\theta+V\sigma\theta,\quad
 l_2=U\sigma\theta+V\sigma^2\theta,\quad l_3=-l_1-l_2.
\]
The change from \(U,V\) to \(l_1,l_2\) is invertible over \(L\): determinant zero would make the successive ratios of conjugates equal and rational, giving the same contradiction. Then
\[
 27kZ^3+N_{L/\mathbf Q}(U\theta+V\sigma\theta)=0 \tag{9.2}
\]
becomes \(l_1l_2(l_1+l_2)=27kZ^3\), a smooth cubic. The map
\[
 x=-\frac{12kZ}{l_1+l_2},\qquad
 y=\frac{4k(l_1-l_2)}{l_1+l_2}
\]
identifies it with \(A_k\) over \(L\). The cyclic permutation \((l_1,l_2)\mapsto(l_2,-l_1-l_2)\) sends the point corresponding to \(O\) to \(T_k\) and is fixed-point-free; hence it is translation by \(T_k\). This verifies the character-twist interpretation, up to the one fixed inverse convention. Replacing \(\chi\) by \(-\chi\) replaces \(\sigma\) by \(\sigma^{-1}\); the trace-zero bases differ by a rational invertible change, so the underlying curve stays the same and the Jacobian identification reverses.

Selmer membership proves local solubility of all these models. Their images in Sha are the corresponding nonzero classes; a rational point would trivialize a nonzero torsor class. Thus the stated choices of \(d_e,\chi_e\) give all nonzero primary classes, and each is a failure of the Hasse principle.

## 10. Absolute continuous cohomology

Inverse Kummer theory gives
\[
 0\longrightarrow E(\mathbf Q)^{\wedge3}
 \longrightarrow H^1_{\rm cts}(\mathbf Q,T_3E)
 \longrightarrow T_3H^1(\mathbf Q,E)\longrightarrow0. \tag{10.1}
\]
The inverse systems of rational finite torsion groups satisfy Mittag–Leffler, so no \(\varprojlim^1\) obstruction is omitted in degree one.

For \(v\ne3\), local Tate duality makes \(H^1(\mathbf Q_v,E)[3^\infty]\) finite (zero at the real place). An infinite compatible 3-division chain in the global Weil–Châtelet group therefore localizes to zero at every such place. At three, global reciprocity says each element of the chain annihilates the image of \(E(\mathbf Q)\) under local Tate duality. That image has open closure by §8. The annihilator of an open subgroup of the compact group \(E(\mathbf Q_3)\) is finite, so an infinite compatible division chain localizes to zero there too. It lies in \(T_3\Sha(E)\), which vanishes by the full-primary finiteness already proved. Thus (10.1) identifies the completion with the **absolute** cohomology group.

This also agrees with the independently consulted Çiperiani–Stix theorem (2013, Theorem A(3)): positive rational rank identifies the maximal divisible subgroups of the Weil–Châtelet and Sha groups. The direct localization argument above supplies the particular implication needed here.

## 11. Prime-class compatibility and quantitative counts

The deep analytic input is the unconditional fixed-field Frobenius prime-constellation theorem of Frei and Tinková (2025, Theorem 1.4). Its hypotheses must hold after imposing the congruence progression; individual Chebotarev densities alone would be insufficient.

Put \(M=90D\) and \(a=a_0+Mx\), \(b=b_0+My\) in the required CRT class. In either system the linear parts are pairwise nonproportional. At primes dividing \(M\), every form is a unit: modulo 90 the three residues are all 11, and the six residues are \(41,31,31,59,59,59\); at fixed \(q_i\), the residues are all 1 in A and \(1,1,1,-1,-1,-1\) in C. If \(\ell\nmid M\), then \(\ell\ge7\), and at most six lines in \(\mathbf F_\ell^2\) are forbidden; their union has at most \(6\ell<\ell^2\) points. Thus there is no local prime-divisor obstruction.

The abelian subextensions are exactly \(KF^+\), by §4. Residues modulo three give the stated split/inert coordinates, and residues \(\pm1\pmod{q_i}\) make every conductor-\(q_i\) character zero. Central prescriptions are invisible in abelianization. Hence all Frobenius prescriptions are compatible with the progressions. More formally, adjoining \(\mathbf Q(\zeta_M)\) yields nonempty classes because restrictions to the intersection \(KF^+\) agree; its maximal abelian subfield is \(\mathbf Q(\zeta_M)\). The progression provides positive density there. This checks compatibility for both signs and arbitrary supported cochain choices.

Choose \(a,b\in[B/2,B]\), a convex box of area comparable with \(B^2\). All forms are positive there, including \((c/2)a-b\), since \(c\ge54000\). Equalities between forms lie on finitely many lines and cost \(O(B)\) lattice points. The prime-constellation theorem supplies a positive weighted main term of order \(B^2\); prime-power contributions are \(o(B^2)\), and division by the logarithmic weights yields the two lower bounds
\[
 \gg_D B^2/(\log B)^3,\qquad \gg_D B^2/(\log B)^6.
\]
The fields and congruence choices are fixed before taking the limit. The notation \(\gg_D\) is legitimate even with the permitted choices: for fixed cocycles, two supported cochains differ by a character in the finite-dimensional \(H^1(G_{\mathbf Q,S},\mathbf F_3)\). Thus there are finitely many supported choices; the character orientations, prime orderings, and symplectic choices are finite as well. If needed, take the minimum of the finitely many positive constants.

Moving primes are distinct and avoid \(D\), their residues at its prime factors being \(\pm1\). Thus \(k\) is square-free. A given \(k\) admits at most \(3!\), respectively \(6!\), assignments of its moving factors to the forms, each determining \(a,b\). Since \(k\ll_D B^3\) or \(k\ll_D B^6\), the distinct-twist counts are
\[
 \gg_D X^{2/3}/(\log X)^3,\qquad
 \gg_D X^{1/3}/(\log X)^6.
\]
Positive square-free parameters give distinct cubic twists: a rational isomorphism of these \(j=0\) models requires a parameter ratio that is a rational cube, up to sign.

In A, \(\lambda=p_3/b\) is reduced, has height \(\ll_D B\), and determines \(a,b\) uniquely. In C, \(\lambda=-bp_5/(p_4p_6)\) is reduced and has height \(\ll_D B^2\). Writing \(s=ca/b\),
\[
 \lambda=-\frac{2(2s-1)}{(s-1)(s-2)}.
\]
This degree-two rational function gives at most two values of \(s\) for each fixed negative \(\lambda\). Each \(s\) determines the reduced fraction \(a/b\) and hence its distinct prime numerator and denominator. Thus fibers are bounded by two, giving both claimed height counts.

## 12. Counterexample attempts, checks, and proof dependencies

The attempted failure mechanisms were: an extra factor three in the cube-class support; the conductor-nine character surviving the moving rows; a dual-matrix sign error; unsupported cup-product lifts; an intersection obstruction between the governing fields; incompatible classes after congruences; applying a one-prime comparison to a composite multiplier; confusing finite Selmer control with all primary Sha; marked points of nontrivial three-adic index; an incorrect absolute \(H^1\) identification; a prime-to-three factor in the local point group; wrong Jacobians of the norm cubics; and unbounded fibers in the parameter counts. Sections 2–11 address all of them. No counterexample was found.

The supplementary program made the following finite checks; none substitutes for a proof:

* It tested **18 representatives covering all nine local cube classes**, \(D=3^e u\), \(e=0,1,2\), \(u\in\{1,2,4,5,7,8\}\). For each it enumerated \(-3^7\le Y\le3^7\), tested exactly whether \(Y(Y+D)\) is a \(\mathbf Q_3\)-cube, and compared the resulting \(h_3(Y+D)\) with the table. All observed images agreed exactly. Section 2 separately proves the claim for nonintegral \(Y\).
* It enumerated both finite moving kernels and their asserted rational spans: their sizes were nine and 27, with exact equality.
* For \(m=n=0\), a three-prime example is \((a,b,p_3)=(11,191,297191)\), \(k=624398291\), \(P=(392292120,7769881569164)\). Exact arithmetic checked the curve equation.
* A six-prime example is \((5081,84631,274458631,274289369,548663369,137102369)\), with \(k=2435092485761640808954331492912550383595769\), \(\lambda=-46433929581839/37605722281415161\). Primality, the prescribed cubic residue/nonresidue conditions on 2 and 3, both point identities, the marked identity, and \(h_3(k)=(0,0)\) were checked exactly.
* A separate prime search found \(q_1=19,q_2=487\) as an explicit split pair satisfying both mutual cubic-residue conditions and the residues \(1\pmod9\).

No numerical Cassels–Tate matrix or defining polynomial of a governing field was computed for \(m>0\). Their existence, support, full group, compatibility and implications were checked structurally. The only deep imported analytic conclusion is the fixed-field prime-constellation asymptotic. The duality, reciprocity, good-reduction Kummer condition, formal logarithm, and Cassels–Tate cochain definition are explicitly named standard foundations, not claims to have reproved their general theories.

### References (APA style; exact accessed versions)

Çiperiani, M., & Stix, J. (2013). *Weil–Châtelet divisible elements in Tate–Shafarevich groups I: The Bashmakov problem for elliptic curves over \(\mathbf Q\)* (arXiv:1106.4255v2). https://arxiv.org/pdf/1106.4255

Frei, C., & Tinková, M. (2025). *Linear constellations in primes with arithmetic restrictions* (with an appendix by C. Frei, J. König, and M. Tinková; arXiv:2408.17441v3). https://arxiv.org/html/2408.17441v3

Koymans, P., & Smith, A. (2024). *Sums of rational cubes and the 3-Selmer group* (arXiv:2405.09311v1, exact requested locator). https://arxiv.org/html/2405.09311v1

Milne, J. S. (2026, February 28). *Arithmetic duality*. https://jmilne.org/math/xnotes/Tate100.pdf

van Beek, M., & Fisher, T. (2017). *Computing the Cassels–Tate pairing on 3-isogeny Selmer groups via cubic norm equations* (arXiv:1711.02432v1). https://arxiv.org/pdf/1711.02432

Wu, H., & Zhu, L. (2026). *Rank-two twists of the Fermat cubic with 3-primary Tate–Shafarevich group \((\mathbf Z/3\mathbf Z)^{2m}\)* (arXiv:2611.29541v1). https://arxiv.org/html/2611.29541v1

## 13. Source-access receipts and complete exposure disclosure

### 13.1. Local and collaboration exposures

The sole pre-existing local mathematical file opened was the statement-only input identified at the start. The supplementary program, JSON output, and this record are my own newly written p05 files. Environment checks inspected only whether sympy and cypari2 were importable (True and False), and read the UTC clock. No target repository was searched or fetched. Progress messages to the parent contained only my own findings. The parent's received response requested preservation of isolation and a complete or honestly partial freeze; it supplied no mathematical hint. No other agent summaries or proofs were viewed.

One attempted large file-creation patch failed before writing anything because a JavaScript string interpreted LaTeX escapes. The successful reconstruction file was then written using raw strings. This was an output-formatting failure, not a mathematical or source-access event.

### 13.2. Public full-text exposures, in access order

1. https://arxiv.org/html/2408.17441v3 — opening metadata/introduction; then §1.2, Theorem 1.4, Remark 1.5, Corollary 1.6 and nearby material. A find for “Corollary 1.6” also exposed surrounding hits in the application and appendix. This supplies the fixed-field constellation theorem and abelian compatibility requirement.
2. https://arxiv.org/html/2405.09311v1 — opening metadata/introduction; a find for “Proposition 4.1”; opens around tool-rendered lines 1030, 1080, 1121, and 300. These exposed §§4.1–4.3 and part of §2 on generalized Rédei symbols, including the cochain comparison. The requested locator says v1/15 May 2024; returned HTML also displayed an internal manuscript date “August 24, 2026.” This version-label discrepancy is recorded, not silently resolved.
3. https://arxiv.org/html/2611.29541v1 — opening metadata/introduction and main assertions; a find for “6.1.”; opens around lines 270, 284, and 291. These exposed the end of §5, §§6.1–6.2 through the beginning of its cochain calculation, and brief find-result snippets of §§7–8. This public primary paper was expressly permitted. Its result has \(n=0\); it was not treated as proving simultaneous plus/minus control. Its support argument and composite comparison were independently checked above.
4. https://www.dpmms.cam.ac.uk/~taf1000/papers/ctp-3isog.html — opening failed with an inaccessible-URL error; no full text returned.
5. https://arxiv.org/pdf/1711.02432 — PDF opening and an open around rendered line 86 exposed the introduction, Kummer/isogeny diagrams, radical assertion, and norm-equation pairing algorithms.
6. https://www.jmilne.org/math/Books/ADT.pdf and https://jmilne.org/math/Books/ADT.pdf — both openings failed; no book text returned.
7. https://arxiv.org/pdf/1106.4255 — PDF opening exposed the introduction, Theorem A, and the beginning of §§2.1–2.3. It confirms the distinction between divisible elements and a maximal divisible subgroup and the positive-rank consistency check used in §10.
8. https://jmilne.org/math/xnotes/Tate100.pdf — opening exposed metadata, local duality and the beginning of global duality.

All accesses occurred after 00:07:31 UTC and before the recorded freeze. No browser, signed-in service, unpublished target, or derivative target proof was opened.

### 13.3. Search-result snippet exposures

Search results automatically displayed additional snippets. They were not opened, except for the primary full texts listed above, and were not used as technical authorities. Search batches were:

* Engine 2: “Koymans Smith cubic twists Selmer groups 3 isogeny”; “Frei Tinková primes linear forms Frobenius Chebotarev”; “Wu Zhu elliptic curves cubic twists rank two Tate Shafarevich”.
* Engine 1: “site.arxiv.org "Frei" "Tinková" "2408.17441"”; “site.arxiv.org "2611.29541"”; “site.arxiv.org "2405.09311"”.
* Engine 2: “"Computing the Cassels–Tate pairing on 3-isogeny Selmer groups" author”; “"Computing the Cassels-Tate pairing" "3-isogeny" arxiv”; “"3-isogeny" "Cassels" "radical" "image" Selmer”.
* Engine 2: “site.jmilne.org Arithmetic Duality Theorems Tate Shafarevich pairing divisible subgroup elliptic curves”; “site.math.harvard.edu Cassels Tate pairing isogeny annihilators image dual isogeny”.

The automatic snippet locators, including irrelevant/secondary results and duplicates consolidated to one locator, were:

- https://arcxiv.org/abs/2611.29541
- https://arxiv.cnoctave.top/pdf/2611.29541#page=1
- https://arxiv.cnoctave.top/abs/2611.29541
- https://arxiv-troller.com/paper/3396033/
- https://arxiv.org/abs/2405.09311
- https://www.research-collection.ethz.ch/server/api/core/bitstreams/778edf93-9d44-4aa3-a6d3-25f2b8dddfa3/content#page=2
- https://pith.science/paper/2611.29541
- https://www.research-collection.ethz.ch/entities/publication/ee850734-4c95-4d98-a395-7ed03002a444
- https://link.springer.com/article/10.1007/s00222-010-0252-0
- https://xitter.gq/PQBW/status/2125366345252454635
- https://scixplorer.org/abs/2024arXiv240509311K/abstract
- https://link.springer.com/content/pdf/10.1007/s00208-024-03054-w.pdf#page=9
- https://www.sciencedirect.com/science/article/pii/S0022314X2500112X
- https://mathoverflow.net/questions/315836/linear-equations-in-primes
- https://sporadic.stanford.edu/reference/arithmetic_curves/sage/schemes/elliptic_curves/sha_tate.html
- https://msp.org/ant/2025/19-1/ant-v19-n1-p02-s.pdf#page=4
- https://arxiv.org/pdf/1809.04244#page=15
- https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html
- https://pith.science/paper/2507.16785
- https://www.math.uzh.ch/sepp/magma-2.18.5-cr/html/text1352.htm
- https://pith.science/paper/2405.09311
- https://www.math.uzh.ch/sepp/magma-2.26.5-dm/html/text1513.htm
- https://www.mpim-bonn.mpg.de/node/14090
- https://webspace.science.uu.nl/~koyma001/AbstractSmith.html
- https://www.cambridge.org/core/journals/mathematika/article/abs/on-selmer-groups-and-tateshafarevich-groups-for-elliptic-curves-y2x3n3/6965D1B703EA9BCAEF1BA59D19D09F6E
- https://pith.science/paper/2611.38422
- https://www.tandfonline.com/doi/full/10.1080/00927872.2013.830731
- https://www.tandfonline.com/doi/abs/10.1080/00927872.2013.830731
- https://www.mpim-bonn.mpg.de/de/node/14090/index.html
- https://www.repository.cam.ac.uk/items/45784e3e-5e22-45cb-896c-0fd45133e46d
- https://www.researchgate.net/publication/362277431_3-Selmer_group_ideal_class_groups_and_cube_sum_problem
- https://www.dpmms.cam.ac.uk/~taf1000/papers/ctp-3isog.html
- https://www.math.uzh.ch/sepp/magma-2.19.8-cr/html/text1389.htm
- https://arxiv.org/abs/2303.05058
- https://arxiv.org/abs/2405.13408
- https://arxiv.org/abs/1709.09790
- https://cbirkbeck.github.io/chebotarev-density/Decomposition___-inertia___-Frobenius/
- https://manvirjaswal.github.io/papers/z-totally-real-cubic/
- https://www.academia.edu/107584873/Chebotar%C3%ABv_and_his_density_theorem
- https://www.sciencedirect.com/science/article/am/pii/S0022314X20300901
- https://taucetiproject.org/docs/TauCeti/NumberTheory/Chebotarev/PrimeCounting/Chebotarev.html
- https://riemann.tamnd.com/learn/analytic-number-theory/
- https://en.wikipedia.org/wiki/Twists_of_elliptic_curves
- https://en.wikipedia.org/wiki/Tate%E2%80%93Shafarevich_group
- https://repositorio.usp.br/directbitstream/1ead662f-ba83-4762-a08b-f88e5ee5c751/3244822.pdf#page=11
- https://www.alphaxiv.org/abs/2408.17441
- https://www.alphaxiv.org/uk/abs/2405.09311
- https://scixplorer.org/abs/2024arXiv240817441F/abstract
- https://accelresearching.com/accel-zinc-picolinate-50mg/?_=%2Fabs%2F2611.29541%23nLw79nwZb1b3uPkZUsgpm5M%3D
- https://accelresearching.com/accel-zinc-picolinate-50mg/?_=%2Fsearch%2F%23nLw79nwZb1b3uPkZUsgpm5M%3D&query=K%C3%B6nig%2C+J&searchtype=author
- https://scirate.com/search?q=au%3ATinkova_M+in%3Amath
- https://orcid.org/0000-0002-7582-4149
- https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/185/4/112589/computing-the-cassels-tate-pairing-on-3-isogeny-selmer-groups-via-cubic-norm-equations
- https://www.dpmms.cam.ac.uk/~taf1000/papers/ctp-3isog.pdf#page=1
- https://www.dpmms.cam.ac.uk/~taf1000/papers/ctp-3isog.pdf#page=25
- https://www.dpmms.cam.ac.uk/~taf1000/papers/ctp-3isog.pdf#page=27
- https://www.dpmms.cam.ac.uk/~taf1000/papers/ctp3.pdf#page=1
- https://arxiv.org/abs/1711.02432
- https://scixplorer.org/abs/2017arXiv171102432V/abstract
- https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1259.pdf#page=1
- https://www.impan.pl/pl/wydawnictwa/czasopisma-i-serie-wydawnicze/acta-arithmetica/all/185/4/112589/computing-the-cassels-tate-pairing-on-3-isogeny-selmer-groups-via-cubic-norm-equations
- https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/185/4
- https://www.researchgate.net/publication/320920309_Computing_the_Cassels-Tate_pairing_on_3-isogeny_Selmer_groups_via_cubic_norm_equations
- https://www.numdam.org/articles/10.5802/jtnb.1259/
- https://archive.numdam.org/articles/10.5802/jtnb.1259/
- https://api.repository.cam.ac.uk/server/api/core/bitstreams/3acbab22-c02f-4b67-8fb5-c93ad36bd359/content#page=3
- https://www.dpmms.cam.ac.uk/publications?page=85%2CCONCAT%280x716b767071%2C%28SELECT+%28ELT%282383%3D2383%2C1%29%29%29%2C0x7178767871%2CFLOOR%28RAND%280%29%2A2%29%29x+FROM+INFORMATION_SCHEMA.PLUGINS+GROUP+BY+x%29a%29%2F%3F%27123
- https://www.dpmms.cam.ac.uk/publications?authors_op=word&page=83
- https://pith.science/paper/1711.02432
- https://www.dpmms.cam.ac.uk/person/taf1000?page=2
- https://www.researchgate.net/publication/303383990_Computing_the_Cassels-Tate_pairing
- https://www.researchgate.net/publication/237054284_Computing_the_Cassels-Tate_pairing_on_the_3-Selmer_group_of_an_elliptic_curve
- https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/computing-the-casselstate-pairing-for-genus-two-jacobians-with-rational-twotorsion-points/B9AA2B02FE48E8308119D74444CC868E
- https://www.webkkk.net/TauCetiProject/TauCetiRoadmap/blob/main/TauCetiRoadmap/ArithmeticStatisticsPartVII/README.md
- https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/elements-of-prime-order-in-tateshafarevich-groups-of-abelian-varieties-over-mathbb-q/5591E877ABEDBB1D56F0A5D1986074AF
- https://pith.science/paper/2611.27040
- https://www.webkkk.net/TauCetiProject/TauCetiRoadmap/blob/main/TauCetiRoadmap/SelmerIwasawaCohomology/README.md
- https://jmilne.org/math/xnotes/Tate100.pdf#page=7
- https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf#page=464
- https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf#page=88
- https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf#page=90
- https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf#page=100
- https://www.imo.universite-paris-saclay.fr/~david.harari/articles/motive.pdf#page=1
- https://doi.org/10.1016%2FS0022-314X%2802%2900038-0
- https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/div-classtitleweilchatelet-divisible-elements-in-tateshafarevich-groups-i-the-bashmakov-problem-for-elliptic-curves-over-span-classinlineformulaspan-classalternativesimg-classmathjaxaltimg-data-mimesubtypegif-data-typesimple-srcstaticdomainresourceidurncambridgeorgidbinary1818820160412100809163-0606s0010437x12000747inline1gifspan-classmathjaxtex-data-mathjax-typetexmath-mathbbq-texmathspanspanspandiv/D14FE02CBB5A91690D1E6EE565BCB2A2
- https://doc-gitlab.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/sha_tate.html
- https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/sha_tate.html
- https://docs.magma-maths.org/ArithmeticGeometry/EllipticCurvesOverFiniteFields/pairings.html
- https://www.researchgate.net/publication/47758350_Parity_conjectures_for_elliptic_curves_over_global_fields_of_positive_characteristic
- https://mathoverflow.net/questions/464650/proof-of-remark-6-14b-of-milnes-arithmetic-duality-theorems
- https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/weilchatelet-divisible-elements-in-tateshafarevich-groups-i-the-bashmakov-problem-for-elliptic-curves-over-mathbbq/D14FE02CBB5A91690D1E6EE565BCB2A2
- https://doi.org/10.1017/S1474748024000392
- https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/arbitrarily-large-ptorsion-in-tateshafarevich-groups/ADBC2856EDAB8638EABC8A9ECFF466D9
- https://www.sciencedirect.com/science/article/pii/S0022314X10000430
- https://dokumen.pub/number-theory-and-algebraic-geometry-london-mathematical-society-lecture-note-series-series-number-303-1nbsped-0521545188-9780521545181.html
- https://www.researchgate.net/publication/305856802_Local-global_principles_for_Weil-Chatelet_divisibility_in_positive_characteristic
- https://www.aimath.org/WWN/qptsurface2/articles/html/17a/
- https://public.websites.umich.edu/asnowden/teaching/2013/679/L02.html
- https://doi.org/10.1007/s40993-024-00545-2
- https://link.springer.com/article/10.1007/s40879-022-00567-z
- https://www.math.uzh.ch/sepp/magma-2.25.2-ds/html/text1488.htm
- https://en.wikipedia.org/wiki/Tate_duality
- https://arxiv.org/abs/1308.4528
- https://arxiv.org/abs/1106.4255
- https://arxiv.org/abs/2109.08257
- https://arxiv.org/abs/1304.3971
- https://en.wikipedia.org/wiki/Tate_pairing
- https://en.wikipedia.org/wiki/N%C3%A9ron%E2%80%93Ogg%E2%80%93Shafarevich_criterion
- https://en.wikipedia.org/wiki/Honda%E2%80%93Tate_theorem
- https://en.wikipedia.org/wiki/Weil_pairing
- https://www.youtube.com/watch?v=NccM5hPY2Po

In particular, snippets from mirrors, social sites, MathOverflow, general software documentation, and roadmap repositories were incidental search exposures only. No such snippet is a proof dependency.

## 14. Coverage and remaining limitations

All three main statements and every ancillary mathematical conclusion in the provided input are covered. No missing hypothesis or unresolved internal mathematical step has been identified. The foundational imports are delineated above; especially, no general reproof of Frei–Tinková, Cassels–Tate duality, or the norm-equation algorithms is claimed. Explicit torsor labels have the expected one global inverse-convention choice, which is addressed in §9 and does not change the enumerated torsors or conclusions.

The next permitted action is for the parent to read this entire frozen record. Only after that read should any target-proof comparison be authorized. Nothing here compares with that unread proof.



