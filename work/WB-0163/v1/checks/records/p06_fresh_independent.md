# Paper 06: independent statement-led reconstruction

> **Separate packaging gate:** The mathematical reconstruction and the prior exact executions documented here are complete. A portable empty-folder re-execution is pending at this mathematical freeze and will have a separate immutable receipt. This record does not claim that later packaging gate has passed.

## 0. Status, isolation, and the precise claim proved

This is a reconstruction from the statement-only input, not a review of the target manuscript. The authorized input was /workspace/scratch/26bba572f9b0/audit_work/records/p06_statement_only_input.tex (19,856 bytes; SHA256 96e73eafd6ca32c6f52ceb81c012da832ed7abab2c91c2d94ae60c43ac25a238; mode0444), read in full after verification at 2026-12-07 02:17:38 UTC. No target manuscript, sibling reconstruction, or other target notes or programs were read. The final manifest records the actual freeze time and hashes; drafting time is not a freeze.

The input exposed more than theorem headlines: all fifteen proposed cover polynomials, all121 proposed CM values and their order discriminants and squareclasses, all122 proposed soluble-twist abscissae, the proposed positive-index coefficient formula, the normalized vector principal parts, four vertical inputs, the zero-index counting rule, the conductor correction, and the Hecke recurrence. These were hypotheses to test. Their presence is expressly disclosed; this reconstruction is not a blind discovery of those data.

Six statements have separate completion statuses:

|Statement|Status|Proof route|
|---|---|---|
|Fifteen covers|Complete with stated standard modular-curve and exact modular-form inputs|Construct the normalized coordinate from modular forms, prove an eta-trace identity by its polar divisor, and take an exact squarefree decomposition.|
|All121 rational CM values|Complete with the unconditional class-number classification as an imported theorem|Prove the rational-orbit criterion, enumerate every admissible order and isogeny, and isolate the unique integer value using rigorous rational intervals.|
|Opening finite CM-difference statement|Complete|All505 differences are factored exactly; all502 formula reductions and all zero-index cancellations are verified by exact rational arithmetic; three remaining vertical pairs are explicit integers.|
|Level17 twists|Complete with the analytic-rank0/1 theorem as an imported theorem|Classify all local squareclasses, certify122 points, prove analytic nonvanishing for57 ELS cases, and exclude points by a trace argument and five explicit halving obstructions.|
|General fundamental-discriminant factorization|Complete with Kim, Schofer, and Kudla–Yang theorem inputs precisely stated below|Normalize the unsquared Borcherds product, compute the lattice projections and gluing, and apply the CM average and local coefficient theorem. No coprimality assumption is introduced.|
|Detailed finite505 statement|Complete on its stated finite domain|Exact integral vector principal parts, conductor transfers, cancellation sums, and valuations are retained pair by pair.|

The general auxiliary conductor-correction identity for arbitrary formal combinations, outside these502 evaluations, is not asserted to have been independently proved here. Nor does the finite verification establish an unrestricted Hecke-conductor identity outside its stated admissible setting. This distinction does not leave any of the six theorem statements incomplete: the finite theorem is proved by exhaustive certificates, while the separate fundamental-discriminant theorem has a general proof.

All computations described as completed have retained outputs. The independent scripts use integer or rational arithmetic except when constructing outward rational intervals; the intervals themselves are stored as integers or finite decimal rationals. A failed early interval implementation at elliptic points and an interval-wrapping failure were corrected before the final CM certificate completed. A PARI stack overflow in an optional class-polynomial control was resolved by allocating a larger stack. None of those partial runs is used as evidence.

## 1. Imported theorems and computational primitives

The proof imports the following mathematical results, not the target paper's conclusions.

1. For the fifteen listed primes, the Fricke quotient has genus zero and the genera of X0(p) are respectively 0,0,0,0,1,0,1,1,2,2,2,3,4,5,6. The Fricke action on holomorphic differentials is therefore minus the identity. Ogg (1974), Theorem2, published p451, is the source for this modular-curve input. The ordinary genus formula is also directly checkable from the index p+1 and the elliptic-point counts.

2. Complex multiplication identifies the roots of a ring class polynomial with the ideal classes of the order, transitively under its ring class group; its degree is the order class number. Prime-degree CM isogenies are horizontal when given by an invertible ideal of norm p, and otherwise change the conductor by p. The orbit argument used below is supplied explicitly. Galbraith's1996 thesis, Chapter8, published pp79–82, was consulted for the CM framework and as a comparison only after the independent enumeration and interval computations had completed.

3. The unconditional imaginary quadratic class-number classification gives maximal absolute fundamental discriminants163 for class number1 and427 for class number2. Watkins (2004), final classification table and completeness paragraph, author preprint display pp22–23, supplies these two bounds. The order class-number formula is
   h(Δf²)=h(Δ) f/[O_K^×:O_f^×] product_{ℓ|f}(1−(Δ/ℓ)/ℓ).
   This formula is standard CM theory; the official Sage CM documentation was consulted for its precise convention and citation to Cox, Theorem7.24.

4. A normalized weight2 newform has |a_n|≤d(n)√n. Deligne (1974), Theorem8.2, published p302, gives the prime coefficient bound; multiplicativity and the prime-power recurrence give the displayed inequality. All prime-level weight2 cuspforms here are new because the level1 cusp space is zero. This supplies rigorous tails, not merely floating-point error estimates.

5. Kim's original normalized Borcherds product, arXiv:math/0305183v2 (14May2003), §3, particularly Eq.(15), has principal part q^{-d/(4p)}(e_β+e_{−β}) and equals the CM cycle polynomial in the normalized Fricke coordinate, with the appropriate elliptic weights. For fundamental d>4 the weights are1. The scalar-vector coefficient factor is 1/2 for β≠−β and1 for β=−β, applied to2f_{d,p}; thus the vector coefficients are1 and2 respectively. The p=2 conversion is covered by Remark3.2.

6. Schofer (2009), author preprint arXiv:math/0603714v1 (30March2006), Corollary3.5(i), gives the average of log|Ψ|² over the CM0-cycle. In the maximal-order situation used here that cycle has degree2h, and the coefficient on the contracted Fourier sum is −h. The nonintersection hypothesis must hold; it does here because distinct fundamental discriminants give disjoint CM loci.

7. Kudla and Yang (2010), §7, Theorem7.2, published pp2304–2305, gives the derivative coefficients for the negative norm lattice of any imaginary quadratic field, with arbitrary fundamental discriminant, including even discriminants. With Λ(0,χ)=2h/w, its positive-index coefficient is the inert/ramified formula displayed in §5 below. It vanishes unless Diff has exactly one member. The local formula includes v_q(mD) in the ramified case.

8. For an elliptic curve over Q with analytic rank at most1, its algebraic rank equals its analytic rank and its Tate–Shafarevich group is finite. The exact imported statement is Jetchev, Lauter, and Stein (2009), Theorem1.1, p1 of the final author PDF, summarizing Gross–Zagier and Kolyvagin. The earlier arXivv1 states a shorter rank-only version; the final author version was separately read to verify the finiteness clause.

PARI/GP2.19.1, at the executable path expressly authorized by the parent, supplied exact rational cuspform bases, Hecke matrices, elliptic Fourier coefficients, and initial rational point searches. Its official help and documentation were consulted. These are computational inputs with fully retained exact outputs, not target-specific code. In particular, no analytic-rank answer or numerical BSD answer from PARI is used as a proof of rank or Sha finiteness. Initial ellrank bounds were sometimes [0,2]; the rigorous analytic certificate below closes that gap.

SymPy1.14.0 supplied exact integer factorization, Kronecker symbols, polynomial arithmetic, and finite-field irreducibility checks. The final five irreducibility certificates also retain Frobenius remainders and gcds, so their conclusion can be verified without trusting an opaque irreducibility answer.

## 2. Reconstruction of all fifteen covers

Write g=g(X0(p)), δ=gcd(12,p−1), k=24/δ, a=(p−1)/δ, and b=p^{k/2}. Set
G(τ)=(η(τ)/η(pτ))^k.
The eta transformation law gives div(G)=a([0]−[∞]) and G(w_pτ)=b/G(τ). The usual eta-quotient congruences are satisfied because k(p−1) is divisible by24; k is even, so the character is trivial. Thus G+b/G is Fricke invariant with a pole of order a at each cusp and no other pole.

Here is an independent construction of the normalized invariant t.

For g=0, a=1 and
t=G+b/G+k.
The constant k cancels the constant −k in G=q^{-1}−k+O(q). This gives t=q^{-1}+O(q).

For g=1, let f=q+O(q²) be the normalized cuspform and put
H=(pE2(pτ)−E2(τ))/(p−1).
Both H and f have Fricke eigenvalue−1. The differential f dτ has no zero on the compact genus1 curve. Consequently H/f has exactly a simple pole at each cusp and no other pole. Subtracting its constant term gives t. The constants are22/5,5/2,4/3 for p=11,17,19.

For g≥2, exact rational row reduction of the cuspform basis produces
f_i=q^i+O(q^{g+1}), 1≤i≤g.
The determinant of their first g Fourier coefficients is nonzero in the retained computation. The differential f_g dτ has order g−1 at∞. Fricke acts by−1 and interchanges the cusps, so it has order g−1 at0 as well. These two zeros exhaust its canonical divisor of degree2g−2. Hence f_{g−1}/f_g has only two simple poles, at the cusps. It is Fricke invariant. Subtract its constant term to obtain t=q^{-1}+O(q).

In all cases t descends to a degree1 coordinate on the genus-zero quotient: its pullback has a degree2 pole divisor. This also proves uniqueness of its normalization. No comparison of a few Fourier coefficients alone is being used to identify an unknown function.

There is therefore a unique monic polynomial P_p of degree a with
G+b/G=P_p(t).
It is computed by successively cancelling the polar powers of q and the constant term. After that cancellation the difference is a global holomorphic function on the compact modular curve, with value0 at∞, and hence is identically zero. This proves the identity from a finite exact computation.

The exact polynomial factorization is
P_p(t)^2−4b=R_p(t)^2 F_p(t),
with R_p and F_p monic and F_p squarefree. Define
y=(G−b/G)/R_p(t).
Then y²=F_p(t), and Fricke sends y to−y. G has a pole at∞ and a zero at0, so G is not invariant; thus Q(X0(p))=Q(t,y). The retained exact squarefree factorizations give precisely the fifteen polynomials in the statement, of degree2g+2.

The factors P_p,R_p,F_p and discriminants are reproduced in AnnexA. One useful independent check is
P_31=t^5−4t^4−13t^3+41t²+40t−46,
R_31=t²−6t+8,
which gives the coefficient +4t^5 in F_31. A minus sign occurs in the consulted1991 published equation table; the exact construction here resolves that version-level discrepancy in favor of the statement-only polynomial. That published table was an exposure, not computational input.

Since F_p is monic of even degree2g+2, the smooth projective double cover has two unramified points over t=∞, with y/t^{g+1}=±1. These are the two rational cusps. For a finite rational t0 with F_p(t0)≠0, the fiber is defined over Q(√F_p(t0)); the squareclass of F_p(t0) therefore gives exactly the quadratic twist in which that fiber becomes rational. At F_p(t0)=0 the point is a branch point, explaining the separate branch notation in the table.

This proves the full cover statement, including the normalization, involution, degree, cusps, and twist interpretation.

## 3. Complete rational CM classification

### 3.1 Why class number at most2 is necessary

A point of X0(p) is an elliptic curve with a cyclic subgroup of orderp, equivalently a directed p-isogeny. Fricke reverses that isogeny. Above a rational point of the quotient there are at most two geometric points. Therefore the source and target j-invariants have at most two Galois conjugates. If either has CM by an order O, CM reciprocity gives exactly h(O) conjugates; hence h(O)≤2.

For a vertical isogeny the source and target endomorphism orders differ. Galois preserves the order, so it cannot interchange the two endpoints. Each endpoint j must therefore be rational: both orders have class number1. The complete class-number1 order list leaves exactly four conductor-changing edges:
(−3,−12,p2), (−4,−16,p2), (−7,−28,p2), and (−3,−27,p3).
Automorphisms of the curves with j=0 or1728 may identify cyclic subgroups, but do not produce additional coarse modular points. The resulting four values are the exposed vertical rows.

For a horizontal isogeny p is prime to the conductor. It corresponds to an invertible ideal 𝔭 of normp. If the class number is1, every admissible split or ramified p gives a rational Fricke value: ideal-class Galois action is trivial and complex conjugation exchanges the two split orientations, which Fricke identifies.

Suppose h(O)=2. The nontrivial ideal-class action must interchange the endpoints if the quotient point is rational. This requires [𝔭] to be the nontrivial ideal class. It also must identify the directed isogeny with its dual. When p splits, the two distinct ideals 𝔭 and 𝔭̄ define distinct kernels, even if they lead to isomorphic target curves; the class-group action does not turn one kernel into the other. Thus a split prime cannot give the necessary rational quotient orbit. When p ramifies, 𝔭=𝔭̄, and the nontrivial ideal class does give exactly the dual edge. Consequently the necessary and sufficient class-number2 criterion is: p is prime to the conductor, p ramifies in the CM field, and the norm-p ideal is nonprincipal. If that ideal is principal the two order classes instead give two distinct conjugate values.

This argument proves both inclusion and exclusion, including the possible split-loop ambiguity. It applies to every order, not merely those later found in the table.

### 3.2 Exhaustive enumeration of the orders

The imported fundamental-discriminant bounds reduce the field search to |Δ|≤427. The order class-number formula and the bound on unit indices, [O_K^×:O_f^×]≤3, give
h(Δf²)≥h(Δ)φ(f)/3.
Thus h≤2 implies φ(f)≤6. Enumerating this elementary condition gives conductors at most18; every such f is tested.

The independent primitive reduced-form enumeration uses
|b|≤a≤c, b²−4ac=−d, gcd(a,b,c)=1,
with b≥0 when |b|=a or a=c. The bound a≤√(d/3) makes the enumeration finite and exact.

The resulting absolute order discriminants are:

h=1:
3,4,7,8,11,12,16,19,27,28,43,67,163.

h=2:
15,20,24,32,35,36,40,48,51,52,60,64,72,75,88,91,99,100,112,115,123,147,148,187,232,235,267,403,427.

For each of the fifteen primes the horizontal criterion above is applied. Principality of an ideal of normp is checked by solving
u²+d v²=4p
with the parity condition defining the order. The search is finite because |v|≤√(4p/d). The calculation produces117 horizontal values and four vertical values, with counts
16,14,10,10,9,8,8,6,7,6,6,6,6,4,5.
No bound on the numerical size of a CM value is used to establish completeness.

### 3.3 Exact identification of the121 integer values

First prove integrality independently. G and b/G are integral over Z[j]. Indeed their expansions at∞ have integral coefficients, and after applying a matrix sending∞ to the other cusp their q^{1/p}-expansions have coefficients in cyclotomic integers, multiplied, where appropriate, by the integer p^{k/2}. The elementary symmetric functions of all SL2(Z)-translates are level1 modular functions holomorphic away from∞ with integral q-expansions; hence they are polynomials in j with integer coefficients. This gives monic equations for G and b/G. Since P_p is monic and P_p(t)=G+b/G, t is an algebraic integer at a CM point. The rational-orbit argument therefore upgrades rationality to t∈Z.

For each horizontal order, choose b with b²≡−d mod4p and evaluate at
τ=(-b+i√d)/(2p),
represented by [p,b,(b²+d)/(4p)]. For a vertical row use the corresponding source order represented by [1,b,(b²+d)/4]. Evaluate the independently constructed t of §2.

The evaluation is rigorous interval arithmetic, with scale10^70. Square roots are enclosed by integer square roots. π is enclosed using Machin's identity16 arctan(1/5)−4 arctan(1/239), with alternating rational-series bounds. Exponential and trigonometric functions use rational Taylor bounds. Fourier terms are evaluated in polar form r^n exp(inθ); this avoids the repeated rectangular interval multiplication that made an earlier implementation unusable.

For each cuspform, a fully explicit coefficient bound is obtained as follows. T2 has distinct eigenvalues λ_i with |λ_i|<3. Its monic integer characteristic polynomial has nonzero integer discriminant. For b_j=a_1(T2^j f), interpolation gives
sum_i |c_i| ≤ g·4^{g−1}·6^{(g−1)(g−2)/2} max_{0≤j<g}|b_j| = C,
where f=sum_i c_i f_i in normalized eigenforms. To verify the denominator bound, write the square root of the discriminant as the product of all pairwise eigenvalue differences, bound the pairs not involving i by6, and solve for product_{j≠i}|λ_i−λ_j|. The numerator coefficient sum of the Lagrange polynomial is at most4^{g−1}. Therefore |a_n(f)|≤2Cn.

With M=1500 terms and r=|q|<1, the tail after applying (q d/dq)^j is bounded by
2C (M+1)^{j+1}(j+1)! r^{M+1}/(1−r)^{j+2}.
The analogous Eisenstein numerator bound is
96 (M+1)^{j+2}(j+2)! r^{M+1}/(1−r)^{j+3}.
These follow by writing n=M+1+k and bounding powers of1+k by factorial multiples of binomial coefficients. The eta-product logarithmic tail is at most
k r^{M+1}/((1−r)(1−r^{M+1})).

At elliptic points of orders2 or3, numerator and denominator may both vanish in the upper-half-plane coordinate. The computation applies the first or second q-derivative to both, respectively, and uses the corresponding derivative tails. Every final denominator interval avoids0.

Every final real interval contains a single integer, and every imaginary interval contains0. The integer was selected from the interval and only then compared with the exposed table. All121 match. The full intervals, forms, discriminants, and resulting integers are retained; AnnexB lists all values. Direct exact substitution into F_p gives every proposed squareclass, including all branch cases.

This establishes every part of the CM classification: completeness of the order and isogeny list, rationality, integrality, exact normalized value, and twist squareclass.


## 4. General fundamental-discriminant factorization

This section proves the separate infinite statement. It does not infer a general identity from the505 finite checks.

Let −D and −d be distinct fundamental discriminants with D,d>4. Choose μ,β modulo2p with μ²≡−D and β²≡−d modulo4p. Let H_{D,μ},H_{d,β} be the positive primitive Γ0(p)-classes with first coefficient divisible byp and middle coefficient congruent to μ,β. Each has h(−D),h(−d) members. Multiplicities are retained even when two classes have the same Fricke image. Put
N_p(D,d)=product_{Q∈H_{D,μ},R∈H_{d,β}} |t(τ_Q)−t(τ_R)|.

### 4.1 The normalized Borcherds product and the factor of two

Use the weight1/2 input with zero constant term and principal part
q^{-d/(4p)}(e_β+e_{−β}).
The coefficient is2, not1, when β=−β. The Weil-representation convention is the one dual to the theta lattice of signature(1,2), equivalently Kim's lattice of signature(2,1); this avoids a sign ambiguity in the quadratic form on the discriminant group.

Kim's scalar form f_{d,p}=q^{-d}+O(q), converted from2f_{d,p}, has exactly this vector principal part. Its normalized product is
Ψ_d(τ)=product_{R∈H_{d,β}}(t(τ)−t(τ_R)).
For d>4 there are no elliptic stabilizer denominators.

One can also verify the multiplicity directly. If β≠−β, the two vector components give the two Fricke orientations, and the factor1/2 in the divisor formula for Ψ rather than Ψ² removes the duplicate sign of a lattice vector. If β=−β, the vector coefficient2 compensates for that coincidence; the cycle polynomial already counts the corresponding class multiplicities. At a Fricke fixed point its pullback has a double zero, exactly as required. The q-leading coefficient is1, so equality of divisors fixes the scalar as1. There is no square on the right-hand side.

This normalization is consequential. Ye's arXiv:1707.09712v2, Theorem2.5 and Proposition4.3, prints a squared cycle product and an eighth power in the ensuing norm. That version was read and is disclosed. The argument here uses Kim's original Eq.(15), Schofer's original average, and Kudla–Yang's local coefficients. It does not silently import the inconsistent global normalization.

Distinct fundamental discriminants give disjoint CM divisors: a point cannot have two distinct endomorphism fields. Hence Ψ_d has neither zero nor pole on the evaluation cycle, and Schofer's nonintersection hypothesis holds.

### 4.2 The lattice and its negative norm ideal

Take
V={x∈M2(Q):tr(x)=0},  Q(x)=p det(x),
and
L={[[b,−a/p],[c,−b]]:a,b,c∈Z}.
Then L'/L is represented by η_β=diag(β/(2p),−β/(2p)), with quadratic value −β²/(4p).

Set
m0=−(D+μ²)/(4p),
x=[[μ/(2p),1/p],[m0,−μ/(2p)]].
Thus Q(x)=D/(4p)>0. A basis of U=x^⊥ is
e1=[[1,0],[−μ,−1]],   e2=[[0,1/p],[−m0,0]].
Direct substitution gives
Q(Ae1+Be2)=−pA²+μAB+m0B².
The map Ae1+Be2 ↦ pA+((-μ+√−D)/2)B identifies L_−=L∩U with the integral ideal
𝔞=[p,(-μ+√−D)/2],
of normp, equipped with Q(z)=−N(z)/p. This ideal is invertible because the order is maximal, including when p ramifies. Its dual is ∂^{-1}𝔞.

Write g0=gcd(μ,2p). Then
L_+=L∩Qx=Z·(2p/g0)x,
and the quotient L/(L_++L_−) has order D/g0. Representatives are
λ(y)=(2py/D)x−(μy/D)e1−(2py/D)e2,  y mod D/g0.
Indeed this expression is the integral matrix [[0,0],[−y,0]], and the determinant of the basis change is D/g0. In particular g0 dividesD; this follows as well from the fundamental-discriminant congruence.

The projections of η_β are
η_{β,+}=−μβ x/D,
η_{β,−}=−2m0β e1/D+μβ e2/D.
Thus the positive component of a gluing term is
ℓ=((2py−μβ)/D+2pn/g0)x,  n∈Z.
Define
r=μβ−2py−2pDn/g0.
Then
Q(ℓ)=r²/(4pD),   d/(4p)−Q(ℓ)=(Dd−r²)/(4pD)=m_r.
The map (y mod D/g0,n)↦r is a bijection onto the integers congruent to μβ modulo2p: write (μβ−r)/(2p)=y+(D/g0)n. This proves that no index or gluing multiplicity is omitted.

The negative coset is represented in the e1,e2 basis by
η(y,β)=((-2m0β−μy)/D,(μβ−2py)/D).
The congruence m_r≡Q(η(y,β)) modZ follows from the quadratic decomposition of η_β+λ(y). Therefore every term meets the local coefficient theorem's required congruence. Also m_rD=(Dd−r²)/(4p) is an integer.

Since D and d are distinct fundamental discriminants, Dd is not a square. Thus m_r cannot be0. Negative indices contribute0. The whole contraction is therefore the finite positive sum over r²<Dd.

### 4.3 The local coefficient and CM mass

For m>0 put
Diff_D(m)={q finite:(−mp,−D)_q=−1},
o_D(m)=#{q|D:v_q(mD)>0},
ρ_D(n)=sum_{a|n}(−D/a)
for n a positive integer, and0 otherwise.

The local theorem of Kudla–Yang, applied to the norm-p ideal above, gives κ_η(m)=0 unless Diff_D(m)={q}. In that case
κ_η(m)=−2^{o_D(m)−1}·w_D/h_D·B_{D,q}(m) logq,
where
B_{D,q}(m)=
(v_q(m)+1)ρ_D(mD/q) if q is inert,
v_q(mD)ρ_D(mD) if q ramifies,
0 if q splits.
Here h_D=h(−D) and w_D=|O_K^×|. The coefficient is independent of η once the required congruence holds. The theorem covers even D; no odd-discriminant restriction is inserted. Since D>4, w_D=2.

The ideal-count formula forρ follows by multiplication of its local factors: a split prime gives e+1 ideals of normq^e, an inert prime gives1 for even e and0 for odd e, and a ramified prime gives1. Thus the representation-count expression is exactly the divisor sum in the statement.

Let S_q(D,d) denote the prescribed sum of2^{o_D(m_r)}B_{D,q}(m_r) over r²<Dd, r≡μβ mod2p, Diff_D(m_r)={q}. The lattice calculation gives
K_β(d/(4p))=−(1/h_D) sum_q S_q(D,d) logq.
Replacing β by−β sends r to−r, so K_{−β}=K_β. This remains true when the two components coincide; the principal coefficient is then2.

The maximal-order torus has h_D ideal classes and two real orientations. Its CM0-cycle consequently has degree2h_D. The two orientations give the same t-values with multiplicity, because Fricke identifies the reversed p-isogeny. Hence
sum_{z∈Z(U)}log|Ψ_d(z)|²=4 log N_p(D,d).
Schofer's formula, with zero constant term and the now-verified nonintersection condition, gives
4 log N_p(D,d)
=−h_D(K_β+K_{−β})
=2 sum_q S_q(D,d)logq.
Exponentiating yields exactly
N_p(D,d)=product_q q^{S_q(D,d)/2}.

All sums are finite. Hilbert reciprocity gives odd cardinality of Diff for positive m because the real Hilbert symbol is−1. Outside primes dividing2pD and the numerator of m the symbols are1. No coprimality between D and d was used at any step; common ramified primes are included by the ramified coefficient. If each CM cycle has a constant rational Fricke value, the norm is |t_D−t_d|^{h_D h_d}, so division by h_D h_d gives the stated rational-value exponent formula.

This completes the general theorem at its full stated strength.

### 4.4 Controls that were performed, and their limited role

As checks on normalization,450 additional fundamental-discriminant pairs,30 at each prime, were evaluated arithmetically; every exponent vector was symmetric under D↔d and integral. These checks do not prove the theorem.

A stronger optional control used27 fundamental discriminants at level2, with class numbers up to6, giving351 nonconstant-cycle pairs. Let u=(η/η2)^24. The exact identities
j(τ)=(u+256)^3/u²,
j(2τ)=(u+16)^3/u,
t=u+4096/u+24
allow the horizontal cycle polynomial to be recovered by gcd and resultant operations on exact Hilbert class polynomials. Split and ramified multiplicities were handled separately. Every absolute resultant agreed with the general exponent product. The cycle polynomials and all351 comparisons are retained. The proof above, rather than these controls, supplies universality.

## 5. All505 finite CM differences, including cancellation

### 5.1 What is proved exhaustively

There are exactly sum_p binomial(n_p,2)=505 unordered same-level pairs. The calculation does not choose favorable pairs or omit repeated-discriminant situations.

For a horizontal rational value of order discriminant−d=−Df², the exposed input was
F_t=(bar w_d/h(−d)) sum_{k|f} μ(k)F_{d/k²},
where bar w_d=w_d/2.
The four vertical inputs were also exposed:
F_{2,−248}=F_12/2,
F_{2,544}=(F_16−F_4)/2,
F_{2,−4073}=F_28/2−F_7,
F_{3,−234}=(F_27−F_3)/2.

Their divisor interpretation can be checked using Kim's weighted product. The principal part F_d includes imprimitive forms of discriminants d/k². Möbius inversion removes those lower conductors. The remaining primitive cycle has h(−d) classes, all with the same rational Fricke value; its elliptic weight is1/bar w_d. Multiplication by bar w_d/h(−d) therefore gives exactly one factor t−t0. For the four vertical inputs the same weighted-divisor calculation leaves just the corresponding vertical Fricke point. Their q-leading coefficient is1. This explains Ψ_{F_t}=t−t0 for this finite list.

For the proof of the505 arithmetic exponent identities, it is sufficient and stronger as a verification record to evaluate both sides exactly for every pair. No unproved universal conductor correction is used as a logical premise for those equalities.

### 5.2 The specified reduction and zero-index terms

For each pair with at least one horizontal member, select a horizontal evaluation point A. Write its discriminant as−Df². Every conductor in these117 rows is a powerℓ^k of a single primeℓ, and ℓ≠p whenever k>0. This hypothesis was checked, not assumed from the recurrence.

The exposed Hecke operator on principal parts is
H_ℓF_d=F_{dℓ²}+(−d/ℓ)F_d+ℓF_{d/ℓ²},
where the last term is absent if its index is not an allowed order discriminant. Put
χ=(−D/ℓ), a=ℓ−χ, b=1+χ,
P0=1, P1=X−b, P2=X²−bX−a,
Pj=XP_{j−1}−ℓP_{j−2} for j≥3.
Transform the principal part of the other member B by P_k(H_ℓ). Divide the resulting exponent vector by aℓ^{k−1}; for k=0 the divisor is1.

The lattice count for a zero index is explicit. It can occur only for d=Df² and r=±Df. Retain those r satisfying r≡μβ mod2p. Put
y=(μβ−r)/(2p) mod D/g0,
and count the instances for which
((-2m0β−μy)/D,(μβ−2py)/D)
is integral. This is precisely z_D(d), with no numerical limiting procedure.

For a transformed combination sum_d c_d F_d, the tested exponent is
w_D/(4h_D) sum_d c_d S_q(D,d)
+sum_{d=Df²}c_d z_D(d)v_q(f),
followed by the stated Hecke divisor. Every coefficient is computed as an exact rational number. The sum sum_d c_d z_D(d) is also computed exactly.

The factor1/2 in some scalar coefficients does not violate vector integrality. At a self-opposite residue β=−β the two symbols e_β+e_{−β} coincide and give2c_d. At the other residues the coefficient is c_d. The final control enumerates every nonzero term in all502 combinations and proves that these actual vector coefficients are integers.

### 5.3 Exhaustive certificate and the three direct pairs

For all502 reduced pairs:

- the vector principal part is integral;
- the total zero-index coefficient is exactly0;
- every predicted valuation is integral;
- the predicted prime-exponent dictionary equals the exact factorization of |t_A−t_B|;
- no unmatched prime or exponent remains.

Fifty pairs contain nonzero individual zero-index terms whose weighted sum cancels. Their complete signed terms and conductor corrections are retained. Thus checking only cases without cancellation would not suffice; these fifty were included.

The remaining three pairs consist of two vertical level2 values:
|-248−544|=792=2³·3²·11,
|-248−(-4073)|=3825=3²·5²·17,
|544−(-4073)|=4617=3⁵·19.

The exact finite arithmetic algorithm is short: enumerate all121 rows; enumerate every unordered pair at the same prime; build the stated rational principal part and Hecke polynomial; enumerate the bounded integers r; evaluate Hilbert symbols by the standard explicit odd-prime and2-adic formulas; multiply the local ideal counts; add the zero-index conductor term; compare dictionaries with trial-certified integer factorization. The full executable script and every pair record are part of the frozen packet. AnnexC contains the pairwise factorizations and cancellation data. This proves both finite difference statements without extrapolating beyond their domain.


## 6. The complete level17 twist classification

Write
F(t)=t^4+2t³−39t²−176t−212,
C_D: D y²=F(t),
and let d be the squarefree integer in the squareclass of the fundamental discriminant D. The curve is always understood as its smooth projective model. Its quartic discriminant is−2^8·17^4, so it is nonsingular.

### 6.1 An explicit elliptic model and the twist trace condition

Set A=t²+t−20. The identity
F=A²−68(2t+9)
leads to the birational map
X=2y+2t²+2t−23,
Y=(X−17)(2t+1)−136
from C_1 to
E: Y²=X³+30X²+289X.
Its inverse away from X=17 is
t=(Y+136)/(2(X−17))−1/2,
y=(X−2t²−2t+23)/2.
Substitution reduces the cubic equation to0 modulo y²−F(t); this polynomial identity is independently retained in the final controls.

The two points at infinity map to O and T=(17,136). Doubling gives2T=(0,0), so T has order4. The involution(t,y)↦(t,−y) acts on E byP↦T−P: it interchanges O andT and acts by−1 on the invariant differential. Equivalently this identity can be checked in the rational addition law.

The integral minimal model is
E0: v²+uv+v=u³−u²−u−14,
with X=4u−11, Y=8v+4u+4.
It has c4=33, c6=12015, discriminant−17^4, and conductor17.

Let K=Q(√d), with nontrivial automorphismσ. A rational point on C_D gives, after y↦√D y, a pointP∈E(K) satisfying
P+σP=T.
Conversely such a point gives a rational point on C_D by descent through the birational map, including the projective exceptional points. Thus C_D(Q) is nonempty exactly when T is in the image of the trace map E(K)→E(Q).

The anti-invariant subgroup corresponds to the quadratic twist
E_d: v²=u³+30d u²+289d²u
by
(u,v)↦(u/d, v√d/d²).
This explicit relation will be used to exclude the five rank1 cases.

### 6.2 The untwisted rational points

For completeness the rank-zero result for E is proved by elementary2-isogeny descent, independently of numerical L-values.

The2-isogenous curve is
E': y²=x³−60x²−256x=x(x−64)(x+4).
For a curve y²=x³+ax²+bx with rational2-torsion(0,0), the x-squareclass map sends O to1 and(0,0) to b. Its image is supported on the prime divisors of b. The two isogeny images satisfy
|α(E(Q))|·|α(E'(Q))|=2^{r+2}.
This follows from the two isogenies whose composite is[2] and the associated kernel/cokernel exact sequences.

On E the quadratic factor x²+30x+289=(x+15)²+64 is positive, so every nonzero real x-coordinate is positive. Thus α(E(Q))⊂{1,17}; T realizes17, so the image has size2.

On E' the possible classes are±1,±2. The classes1 and−1 occur. If2 occurred, coprime integersu,v would satisfy
w²=2u^4−60u²v²−128v^4.
For odd u the right side is2 modulo4, impossible. Hence u=2r and v is odd. Then w=4s and
s²=2r^4−15r²v²−8v^4.
For odd r this is3 modulo8. For r=2a it is12 modulo16 if a is odd and8 modulo16 if a is even. Each possibility is impossible for a square. Thus2 does not occur, and−2 is excluded because the image is a group containing−1. The image on E' has size2. Hence r=0.

Good reduction counts are #E(F3)=4 and #E(F5)=8. The torsion order therefore divides4. Since T has order4,
E(Q)={O,T,2T,−T}.
The corresponding points on C_1 are the two points at infinity and
(t,y)=(-9/2,17/4), (-9/2,−17/4).
This proves the exact untwisted four-point assertion.

### 6.3 A torsion trace cannot equalT

This fact proves infinitude of every soluble nontrivial twist and excludes every rank0 ELS twist.

The nonrational2-torsion of E has x-coordinates−15±8i, so it is defined over Q(i). If K≠Q(i), its2-torsion is only{O,2T}. The halves of2T have x=±17. The points with x=17 are±T; those with x=−17 have y=±34i. Thus E(K)[4]=<T> unless K=Q(i).

For K=Q(i), a point with x=−15+8i cannot be doubled from a K-point: the difference of this root from its conjugate is16i, and16i is not a square in Q(i). Indeed (a+bi)²=i with a,b rational forces a²=b² and2ab=1, whence a²=1/2, impossible in Q. The standard halving criterion for a split cubic therefore excludes halves of either nonrational2-torsion point. Consequently E(Q(i))[4] is Z/4×Z/2, generated byT and a nonrational2-torsion pointS.

There is no8-torsion over any quadratic field. A half of a point with x=17 or−17 would have x-coordinate satisfying respectively
(x²−289)²−68x(x²+30x+289)=0,
(x²−289)²+68x(x²+30x+289)=0.
The first reduces modulo3 to Φ5(x); the second reduces to Φ10(x). Both are irreducible over F3 because the order of3 modulo5 is4. Therefore both rational quartics are irreducible over Q and have no root in a quadratic field. This excludes every possible half of an order4 point, including those over Q(i).

The trace of the2-primary torsion consequently lies in{O,2T}. In Q(i), σS is the other nonrational2-torsion point and S+σS=2T; onT the trace is2T. In every other quadratic field the conclusion is immediate from<T>. Odd-order torsion has odd-order trace. Hence no torsion point has traceT.

If C_D(Q) is nonempty, its corresponding P∈E(K) is therefore nontorsion. Since E(Q) has rank0, the twist E_d has positive rank. Translating one rational point of the genus1 torsor by this positive-rank Jacobian group gives infinitely many rational points on C_D. In particular the122 explicit point certificates prove the claimed infinitude, without an unperformed rank computation for those122 twists.

### 6.4 Local solubility for everyD

There are exactly1218 nontrivial fundamental discriminants with0<|D|≤2000. The independent enumeration uses:
D squarefree and D≡1 mod4; or
D=4d with d squarefree and d≡2 or3 mod4;
exclude D=1.
This includes both signs.

At the real place every C_D is soluble. For D>0 there are real points at infinity; for D<0 use t=0, since F(0)=−212.

At an odd primeq∤34d the smooth reduction has genus1. The Hasse bound q+1−2√q>0 gives a residue-field point, which lifts by smoothness.

At an odd primeq|d, q≠17, solubility is equivalent to F having a root moduloq. If t is q-integral, the equation forces F(t)≡0 modq. If t is nonintegral, v_q(F(t))=4v_q(t) is even whereas v_q(d)=1, impossible. Conversely a root is simple because q does not divide the quartic discriminant, and Hensel lifting gives an exact branch point over Q_q. Thus the finite-field root test is both necessary and sufficient.

The remaining places2 and17 are completely classified by squareclass. The result is:

|Place|Allowed squareclasses of d|
|---|---|
|2|v2(d) even with arbitrary odd unit1,3,5,7 mod8; or v2(d) odd with unit3 or7 mod8|
|17|the unit part d/17^{v17(d)} is a square modulo17, with either valuation parity|

These are exact finite p-adic disk certificates. The algorithm covers P1(Q_p) by t∈Z_p and s=1/t∈pZ_p, using F(t) and the reciprocal polynomial s^4F(1/s). For a disk a+p^kZ_p, polynomial integrality gives F(t)≡F(a) modp^k. For odd p, if k>v_p(F(a)), valuation parity and unit squareclass are constant on the disk. For p=2, the sufficient stability threshold is k≥v_2(F(a))+3. A stable incompatible disk is rejected; a stable compatible disk is a witness; an unresolved disk is split into its p children. An exact polynomial root gives a witness immediately. The retained finite trees terminate and cover every disk, including the reciprocal chart. Hence an obstruction certificate is exhaustive, not a bounded search for a point.

As simple checks on the2-adic positive classes, t=3,0,2,4,1,9 respectively realizes the classes1,3,5,7,6,14. At17, the square unit class is represented at infinity, and t=12 realizes the odd valuation square-unit class.

For each of the1218D, the algorithm applies the2-adic test, the17-adic test, and the root tests at the remaining primes dividing d. Exactly1039 have a local obstruction and179 are everywhere locally soluble. All122 supplied rational points lie in the latter set. Exact substitution verifies the ordinate as well as the supplied abscissa; the complete rational (t,y) certificates are in AnnexD.

Subtracting those122 leaves exactly57 ELS cases. The full list is
−1636,−1412,−1411,−1124,−1003,−731,−323,−136,−68,
53,149,152,172,188,236,268,281,332,376,509,536,593,604,613,716,733,764,797,817,892,893,901,956,977,1016,1084,1121,1228,1237,1292,1324,1381,1432,1436,1453,1528,1577,1597,1709,1733,1753,1777,1784,1852,1868,1912,1957.

### 6.5 Rigorous analytic ranks and finiteSha

The following computation proves nonvanishing with explicit intervals; a numerical rank guess is not used.

Let a_n be the exact Fourier coefficients of E0. They are retained through n=120000. They can be regenerated by point counts at good primes, a17=1, the good-prime recurrence a_{ℓ^{k+1}}=a_ℓa_{ℓ^k}−ℓa_{ℓ^{k−1}}, and multiplicativity. For a fundamental twistD the coefficients are a_n χ_D(n). Its conductor is
N_D=17D² if17∤D, and N_D=D² if17|D.
This follows from good reduction away from17 and the standard quadratic-twist conductor exponents: at a newly ramified good prime the conductor contribution is that of χ_D squared; at17 a ramified twist of multiplicative reduction has exponent2.

The functional-equation sign is
w_D=(D/−17) if17∤D,
w_D=−sign(D) if17|D.
The first formula is the coprime primitive quadratic twist formula. For the second, the ramified local factor at17 is χ_17(−1)=1, and multiplying the ramified good-prime factors χ_q(−1), together with the real factor−1, gives−sign(D). The final exact control checks these formulas against all57 signs used in the interval computation.

For w_D=+1 and λ=2π/√N_D, splitting the Mellin integral at the functional-equation center gives
L(E_D,1)=2 sum_{n≥1} a_n χ_D(n)e^{−λn}/n.
For w_D=−1, differentiating the same split integral, using L(E_D,1)=0, gives
L'(E_D,1)=2 sum_{n≥1} a_n χ_D(n)E1(λn)/n,
where E1(x)=integral_x^∞ e^{−t}dt/t. The derivative formula follows also by integration by parts from the logarithmic Mellin kernel.

The bound |a_n|≤d(n)√n≤2n gives the explicit tails
4e^{−λ(M+1)}/(1−e^{−λ})
for L(1), and the same expression divided by λ(M+1) for L'(1).
The latter uses E1(x)≤e^{−x}/x.

Every finite-sum calculation uses outward rational fixed-point intervals at scale10^40. π uses an alternating Machin enclosure, √N_D an integer-square-root enclosure, and e^{−λ} the40th/41st alternating Taylor bounds; λ<1 in all cases. Successive powers are multiplied with outward rounding. The truncation is M=ceil(80/λ_lower) for L and ceil(40/λ_lower) for L'.

For E1, use the positive Stieltjes continued fraction
e^xE1(x)=1/(x+1/(1+1/(x+2/(1+2/(x+3/(1+...)))))).
Even and odd convergents bound the integral from opposite sides. This follows from the positive Stieltjes representation integral_0^∞ e^{−t}/(x+t)dt and the continuant determinant identity; all denominators are positive. Each convergent is evaluated by exact outward rational operations. The total allowed width from these convergents is at most10^{-4}; the stored actual intervals are substantially narrower. DLMF8.19.17 was consulted for the precise continued-fraction convention.

All57 final intervals have strictly positive lower endpoint. Fifty-two have w=+1 and nonzero L(1), hence analytic rank0. The remaining five are
D=−1636,−1412,−1124,901,1292,
with analytic rank1. Their certified derivative intervals are contained respectively in
(10.7319293500,10.7319320102),
(20.0756355900,20.0756382677),
(5.72787651362,5.72787918964),
(3.38003647105,3.38004106897),
(14.6593720794,14.6593743158).
The full rational endpoints for all57 appear in AnnexE.

Apply the imported Gross–Zagier–Kolyvagin consequence to each twist. Its hypotheses hold because these are elliptic curves overQ and their analytic ranks have just been proved to be0 or1. Therefore all57 algebraic ranks equal those ranks, and all57 Tate–Shafarevich groups are finite. No BSD or GRH assumption is made.

For the52 rank0 twists, E(K) has rank0 because E(Q) and E_D(Q) both have rank0. Every K-point is torsion, and §6.3 excludes traceT. Thus those52 curves have no rational point.

### 6.6 Exact exclusion of the five rank1 cases

For the five remaining cases the squarefree d are−409,−353,−281,901,323. Points G on E_d are:

|d|x(G)|y(G)|
|---|---|---|
|−409|26176/9|6691240/27|
|−353|29482913/5776|88769582465/438976|
|−281|42993|8054022|
|901|202725|97416120|
|323|581667054241/81812025|763153433540220086/739989766125|

Every point is verified by exact substitution. Only its class modulo2E_d(Q) is needed; no unverified full Mordell–Weil generator or saturation claim is required.

The rational2-torsion is exactly{O,U}, U=(0,0). There is no rational point of order4 for these d: a half ofU would have x=±17d and would require √d or√(−d) rational. Thus U is nonzero modulo2E_d(Q).

For the first four rows x(G) is not a rational square; its squareclass is respectively409,353,17·281,17·53. The x-descent homomorphism sends2E_d(Q) andU to the trivial class. Hence G is independent ofU modulo2. For d=323, both G andG+U are proved not divisible by2 by the following finite-field test. Their target x-coordinates are
581667054241/81812025 and29534141025/6964321.
The corresponding duplication quartics reduce modulo41 to monic polynomials with coefficients
[1,9,26,40,40] and[1,16,1,21,40].
Neither has a root in F41; the41 nonzero values are retained. The denominators are prime to41, so a rational root would be41-integral and reduce to a root, a contradiction.

Since E_d has rank1 and one rational2-torsion generator, its quotient by2 has four elements. Therefore
E_d(Q)/2E_d(Q)={O,U,G,G+U}
in all five cases.

Embed G into E(K), call its imageQ, and put B=Q+T. Exact addition gives x(B)=a+b√d:

|d|a|b|
|---|---|---|
|−409|−452863/47089|−32640/47089|
|−353|−1689988207/114254721|−50956480/114254721|
|−281|137/25|−24/25|
|901|9571/338|−255/338|
|323|101007094095573620153/52500624264241609|−5619965647361115960/52500624264241609|

A half ofB would have x-coordinate satisfying
f_B(x)=(x²−289)²−4x(B)x(x²+30x+289)=0.
The following reductions at split primes are irreducible:

|d|q|√d modq|coefficients of f_B modq|
|---|---|---|---|
|−409|19|3|[1,9,15,17,16]|
|−353|59|1|[1,45,5,25,36]|
|−281|3|1|[1,1,1,1,1]|
|901|3|1|[1,1,1,1,1]|
|323|7|1|[1,2,0,4,4]|

The denominators are units at the indicated prime. A monic polynomial reducible overK would remain reducible over the corresponding local field and then modulo its residue field, since its factors can be taken integral and monic. Irreducibility is certified explicitly by gcd(f,x^{q²}−x)=1 and x^{q^4}≡x modf. Frobenius remainders are retained, so this is a finite exact certificate. Thus B cannot be halved in E(K). The conjugate quartic has the same irreducibility conclusion and excludes a half ofQ−T.

Suppose now that P+σP=T. Then R=2P−T is anti-invariant, hence comes from E_d(Q). Subtracting twice an anti-invariant point allows R to be represented by one of O,U,G,G+U. After the corresponding translation ofP, its double would be one of
T, −T, Q+T, Q−T.
The first two would give quadratic8-torsion, excluded in §6.3. The last two are excluded by the irreducible halving quartics. This contradiction proves C_D(Q)=∅ for all five rank1 cases.

### 6.7 Sha classes and the final counts

The map C_D→P1 given by t is defined overQ and has degree2. Its fiber is a rational divisor of degree2, so the period of the genus1 torsor divides2. Each of the57 curves is everywhere locally soluble and has no rational point. Its class is therefore a nonzero element of Sha(E_D/Q)[2]. Finiteness of the full Sha group for each was proved in §6.5.

Combining the disjoint exhaustive classes gives
1218=122+1039+57:
122 curves with infinitely many rational points,
1039 curves with a specified local obstruction,
57 everywhere locally soluble curves without rational points,
of which52 have rank0 Jacobian and5 have rank1 Jacobian.

Restricting the57 list to |D|≤500 gives exactly
−323,−136,−68,53,149,152,172,188,236,268,281,332,376.
This proves the stated thirteen-case subrange as well as the full range.



## 7. Bibliography and the scope of source dependence

The sources below are imported only in the scopes stated in §1. The full exposure inventory includes unsuccessful requests and incidental search results as well as used sources. Raw external passages are not reproduced. An early inventory-format error temporarily retained search snippets; the final inventory records that error and their removal while retaining all source identities and exposure scopes.

- Deligne, P. (1974). La conjecture de Weil: I. *Publications Mathématiques de l’IHÉS,43*,273–307. https://www.numdam.org/article/PMIHES_1974__43__273_0.pdf . Theorem8.2,p302.
- Galbraith, S. D. (1996). *Equations for modular curves* [DPhil thesis,University of Oxford]. https://www.math.auckland.ac.nz/~sgal018/thesis.pdf . Chapter8,pp79–82 consulted after the independent CM enumeration.
- González Rovira, J. (1991). Equations of hyperelliptic modular curves. *Annales de l’Institut Fourier,41*(4),779–795. https://www.numdam.org/article/AIF_1991__41_4_779_0.pdf . Eta constructions and published equation tables were an exposure; the actual equations were independently reconstructed.
- Jetchev, D., Lauter, K., & Stein, W. (2009). Explicit Heegner points: Kolyvagin’s conjecture and non-trivial elements in the Shafarevich–Tate group. *Journal of Number Theory,129*(2),284–302. https://wstein.org/papers/kolyconj/paper/jetchev-lauter-stein-kolyconj.pdf . Final author version,Theorem1.1,p1. Earlier arXivv1 separately logged.
- Kim, C. H. (2006). Traces of singular values and Borcherds products. *Bulletin of the London Mathematical Society,38*(5),730–740. https://arxiv.org/pdf/math/0305183 . Version2,14May2003; §3,Eq.(15),PDFpp10–11; p2 exceptional conversion in Remark3.2.
- Kudla, S. S., & Yang, T. (2010). Eisenstein series for SL(2). *Science China Mathematics,53*(9),2275–2316. https://people.math.wisc.edu/~tonghaiyang/EisensteinFinal2010.pdf . Published final,§7,Theorem7.2,pp2304–2305.
- National Institute of Standards and Technology. (2026,accessed December7). *Digital Library of Mathematical Functions*,§8.19,Eq.8.19.17. https://dlmf.nist.gov/8.19 . Continued-fraction convention only.
- Ogg, A. P. (1974). Hyperelliptic modular curves. *Bulletin de la Société Mathématique de France,102*,449–462. https://www.numdam.org/article/BSMF_1974__102__449_0.pdf . Theorem2,p451.
- PARI Group. (2026,accessed December7). *PARI/GP documentation*: elliptic curves and modular forms. https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html ; https://pari.math.u-bordeaux.fr/dochtml/html-stable/Modular_forms.html . Runtime used:2.19.1; exact algorithms and API conventions only.
- SageMath Developers. (2026,accessed December7). *Complex multiplication*,Sage10.10 reference manual. https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/cm.html . Order class-number formula convention and Cox citation; Sage was not executed.
- Schofer, J. (2009). Borcherds forms and generalizations of singular moduli. *Journal für die reine und angewandte Mathematik,629*,1–36. https://arxiv.org/pdf/math/0603714 . Version1,30March2006,Corollary3.5(i),PDFp27; divisor convention at pp1–2.
- Watkins, M. (2004). Class numbers of imaginary quadratic fields. *Mathematics of Computation,73*(246),907–938. https://magma.maths.usyd.edu.au/~watkins/papers/smallcn.pdf . Final class-number table and completeness paragraph,author preprint displaypp22–23.
- Ye, D. (2019). Gross–Zagier type CM value formulas on X0*(p). *Journal of Number Theory,196*,14–34. https://arxiv.org/pdf/1707.09712 . Version2,1September2017 was read. Its local and lattice calculations were checked, but its printed global product normalization is not used as a theorem input.

## 8. Certificate organization and actual execution scope

The manifest hashes the exact inputs, outputs, and independent scripts. No manuscript file is a dependency. The scripts use the statement-only table as a finite list to be tested; the separate classification script generates its candidate order/isogeny list independently and selects values from intervals before comparison.

The central commands already executed were the seven Python scripts reproduced in AnnexH, with PARI exact input generation for cuspform bases, T2 characteristic polynomials,120000 elliptic coefficients, and27 Hilbert class polynomials. The exploratory GP rank and point-search outputs are retained as provenance but not substituted for the proofs above. The later portable rerun is a distinct gate and was pending when this mathematical packet was frozen.

Every prime factor in the121 exact F(t) substitutions is at most163 and has additionally been certified by trial division; every prime in the505 difference factorizations is at most563. The final finite-field halving checks contain polynomial remainders rather than only a Boolean answer.

The principal exact-input generation can be reproduced with PARI commands:

~~~text
M=mfinit([p,2],1); B=mfbasis(M);
[p,vector(#B,i,mfcoefs(B[i],1500)),Vec(charpoly(mfheckemat(M,2)))]
ellan(ellinit([1,-1,1,-1,-14]),120000)
[D,Vec(polclass(-D))]
~~~

The prime lists and discriminant lists are explicit in the certificate files. All arithmetic output was actually produced before this freeze. Optional symmetry and level2 resultant controls are labelled controls and do not replace the universal proof.


## Annex A. All fifteen exact cover identities

The variable x in these computer expressions is the normalized t. Each displayed identity is P(x)^2−4b=R(x)^2F(x).


### Level 2

g=0, k=24, a=1, b=4096; discriminant(F)=65536.

~~~text
P = x - 24
R = 1
F = x**2 - 48*x - 15808
~~~


### Level 3

g=0, k=12, a=1, b=729; discriminant(F)=11664.

~~~text
P = x - 12
R = 1
F = x**2 - 24*x - 2772
~~~


### Level 5

g=0, k=6, a=1, b=125; discriminant(F)=2000.

~~~text
P = x - 6
R = 1
F = x**2 - 12*x - 464
~~~


### Level 7

g=0, k=4, a=1, b=49; discriminant(F)=784.

~~~text
P = x - 4
R = 1
F = x**2 - 8*x - 180
~~~


### Level 11

g=1, k=12, a=5, b=1771561; discriminant(F)=-41229056.

~~~text
P = x**5 - 12*x**4 - 31*x**3 + 498*x**2 + 220*x - 2638
R = x**3 - 14*x**2 + 43*x + 10
F = x**4 + 4*x**3 - 88*x**2 - 668*x - 1272
~~~


### Level 13

g=0, k=2, a=1, b=13; discriminant(F)=208.

~~~text
P = x - 2
R = 1
F = x**2 - 4*x - 48
~~~


### Level 17

g=1, k=6, a=4, b=4913; discriminant(F)=-21381376.

~~~text
P = x**4 - 6*x**3 - 19*x**2 + 80*x + 78
R = x**2 - 7*x + 8
F = x**4 + 2*x**3 - 39*x**2 - 176*x - 212
~~~


### Level 19

g=1, k=4, a=3, b=361; discriminant(F)=-1755904.

~~~text
P = x**3 - 4*x**2 - 16*x + 26
R = x - 4
F = x**4 - 32*x**2 - 76*x - 48
~~~


### Level 23

g=2, k=12, a=11, b=148035889; discriminant(F)=606355001344.

~~~text
P = x**11 - 12*x**10 + 10*x**9 + 315*x**8 - 642*x**7 - 3259*x**6 + 6170*x**5 + 17689*x**4 - 19283*x**3 - 46169*x**2 + 17712*x + 22734
R = x**8 - 14*x**7 + 49*x**6 + 112*x**5 - 875*x**4 + 652*x**3 + 2937*x**2 - 4246*x + 656
F = x**6 + 4*x**5 - 18*x**4 - 142*x**3 - 351*x**2 - 394*x - 175
~~~


### Level 29

g=2, k=6, a=7, b=24389; discriminant(F)=84013666304.

~~~text
P = x**7 - 6*x**6 - 12*x**5 + 90*x**4 + 56*x**3 - 352*x**2 - 195*x + 284
R = x**4 - 7*x**3 + 4*x**2 + 47*x - 65
F = x**6 + 2*x**5 - 17*x**4 - 66*x**3 - 83*x**2 - 32*x - 4
~~~


### Level 31

g=2, k=4, a=5, b=961; discriminant(F)=3782742016.

~~~text
P = x**5 - 4*x**4 - 13*x**3 + 41*x**2 + 40*x - 46
R = x**2 - 6*x + 8
F = x**6 + 4*x**5 - 14*x**4 - 94*x**3 - 159*x**2 - 98*x - 27
~~~


### Level 41

g=3, k=6, a=10, b=68921; discriminant(F)=-311302831538176.

~~~text
P = x**10 - 6*x**9 - 11*x**8 + 98*x**7 + 44*x**6 - 570*x**5 - 199*x**4 + 1386*x**3 + 645*x**2 - 1180*x - 230
R = x**6 - 8*x**5 + 11*x**4 + 49*x**3 - 120*x**2 - 11*x + 118
F = x**8 + 4*x**7 - 8*x**6 - 66*x**5 - 120*x**4 - 56*x**3 + 53*x**2 + 36*x - 16
~~~


### Level 47

g=4, k=12, a=23, b=10779215329; discriminant(F)=24967943722642702336.

~~~text
P = x**23 - 12*x**22 + 31*x**21 + 130*x**20 - 544*x**19 - 879*x**18 + 3719*x**17 + 7578*x**16 - 15115*x**15 - 50966*x**14 + 22657*x**13 + 204979*x**12 + 129052*x**11 - 443140*x**10 - 761999*x**9 + 213901*x**8 + 1517298*x**7 + 1078165*x**6 - 1011364*x**5 - 1855612*x**4 - 393080*x**3 + 738208*x**2 + 532896*x - 75150
R = x**18 - 14*x**17 + 60*x**16 + 10*x**15 - 660*x**14 + 812*x**13 + 3029*x**12 - 3810*x**11 - 12672*x**10 + 7410*x**9 + 46883*x**8 - 7384*x**7 - 98987*x**6 - 26266*x**5 + 117510*x**4 + 100506*x**3 - 104692*x**2 - 69400*x + 44408
F = x**10 + 4*x**9 + 2*x**8 - 32*x**7 - 135*x**6 - 294*x**5 - 424*x**4 - 410*x**3 - 268*x**2 - 100*x - 19
~~~


### Level 59

g=5, k=12, a=29, b=42180533641; discriminant(F)=-145340952056670741069824.

~~~text
P = x**29 - 12*x**28 + 25*x**27 + 219*x**26 - 902*x**25 - 1491*x**24 + 10286*x**23 + 4926*x**22 - 64468*x**21 - 17026*x**20 + 259740*x**19 + 127794*x**18 - 693595*x**17 - 690648*x**16 + 1040778*x**15 + 1998201*x**14 + 8874*x**13 - 2758844*x**12 - 2958676*x**11 + 279526*x**10 + 3798693*x**9 + 3699930*x**8 + 263196*x**7 - 2470135*x**6 - 2483076*x**5 - 1488676*x**4 + 293552*x**3 + 856144*x**2 + 478080*x + 107642
R = x**23 - 14*x**22 + 55*x**21 + 91*x**20 - 1090*x**19 + 1133*x**18 + 7501*x**17 - 15092*x**16 - 26793*x**15 + 71885*x**14 + 70182*x**13 - 187863*x**12 - 189318*x**11 + 309826*x**10 + 415365*x**9 - 265326*x**8 - 539244*x**7 - 123109*x**6 + 373100*x**5 + 412960*x**4 + 9694*x**3 - 276796*x**2 - 169528*x + 119520
F = x**12 + 4*x**11 - 28*x**9 - 84*x**8 - 152*x**7 - 202*x**6 - 212*x**5 - 176*x**4 - 120*x**3 - 68*x**2 - 24*x - 11
~~~


### Level 71

g=6, k=12, a=35, b=128100283921; discriminant(F)=873822787006396720696262656.

~~~text
P = x**35 - 12*x**34 + 19*x**33 + 285*x**32 - 948*x**31 - 3292*x**30 + 14663*x**29 + 27064*x**28 - 135251*x**27 - 193906*x**26 + 863448*x**25 + 1259355*x**24 - 3964924*x**23 - 6893884*x**22 + 12783751*x**21 + 29485004*x**20 - 25699321*x**19 - 93666201*x**18 + 15022494*x**17 + 211236054*x**16 + 83227456*x**15 - 315081430*x**14 - 293417191*x**13 + 258788727*x**12 + 473520676*x**11 - 14034336*x**10 - 415606965*x**9 - 191889975*x**8 + 171939350*x**7 + 176038125*x**6 - 4917780*x**5 - 63177500*x**4 - 17181400*x**3 + 8447200*x**2 + 3794400*x - 341278
R = x**28 - 14*x**27 + 50*x**26 + 156*x**25 - 1275*x**24 + 156*x**23 + 13196*x**22 - 12386*x**21 - 86828*x**20 + 103090*x**19 + 430540*x**18 - 472676*x**17 - 1702264*x**16 + 1347738*x**15 + 5303425*x**14 - 2099272*x**13 - 12492584*x**12 - 20226*x**11 + 20920977*x**10 + 7741540*x**9 - 22495435*x**8 - 16761214*x**7 + 12264007*x**6 + 16555498*x**5 + 17530*x**4 - 7037390*x**3 - 2615620*x**2 + 655000*x + 189720
F = x**14 + 4*x**13 - 2*x**12 - 38*x**11 - 77*x**10 - 26*x**9 + 111*x**8 + 148*x**7 + x**6 - 122*x**5 - 70*x**4 + 30*x**3 + 40*x**2 + 4*x - 11
~~~


## Annex B. All121 CM values and rigorous intervals

In the squareclass column,0 means a branch point. The order discriminants are negative; they are displayed by their absolute values.

| p | t | absolute order discriminants | squareclass | type | evaluation form |
| --- | --- | --- | --- | --- | --- |
| 2 | -248 | 3,12 | 1 | vertical | [1, 1, 1] |
| 2 | -104 | 4 | 0 | horizontal | [2, 2, 1] |
| 2 | 544 | 4,16 | 1 | vertical | [1, 0, 1] |
| 2 | -23 | 7 | -7 | horizontal | [2, 1, 1] |
| 2 | -4073 | 7,28 | 1 | vertical | [1, 1, 2] |
| 2 | 152 | 8 | 0 | horizontal | [2, 0, 1] |
| 2 | -1128 | 20 | 5 | horizontal | [2, 2, 3] |
| 2 | 2200 | 24 | 2 | horizontal | [2, 0, 3] |
| 2 | -12392 | 36 | 3 | horizontal | [2, 2, 5] |
| 2 | 20632 | 40 | 5 | horizontal | [2, 0, 5] |
| 2 | -83048 | 52 | 13 | horizontal | [2, 2, 7] |
| 2 | 614552 | 72 | 6 | horizontal | [2, 0, 9] |
| 2 | 2508952 | 88 | 2 | horizontal | [2, 0, 11] |
| 2 | -6635624 | 100 | 5 | horizontal | [2, 2, 13] |
| 2 | -199148648 | 148 | 37 | horizontal | [2, 2, 19] |
| 2 | 24591257752 | 232 | 29 | horizontal | [2, 0, 29] |
| 3 | -42 | 3 | 0 | horizontal | [3, 3, 1] |
| 3 | -234 | 3,27 | 1 | vertical | [1, 1, 1] |
| 3 | -34 | 8 | -2 | horizontal | [3, 2, 1] |
| 3 | 22 | 11 | -11 | horizontal | [3, 1, 1] |
| 3 | 66 | 12 | 0 | horizontal | [3, 0, 1] |
| 3 | -69 | 15 | 5 | horizontal | [3, 3, 2] |
| 3 | 174 | 24 | 2 | horizontal | [3, 0, 2] |
| 3 | 1416 | 48 | 3 | horizontal | [3, 0, 4] |
| 3 | -1770 | 51 | 17 | horizontal | [3, 3, 5] |
| 3 | 3333 | 60 | 5 | horizontal | [3, 0, 5] |
| 3 | -8682 | 75 | 5 | horizontal | [3, 3, 7] |
| 3 | -110634 | 123 | 41 | horizontal | [3, 3, 11] |
| 3 | -326634 | 147 | 21 | horizontal | [3, 3, 13] |
| 3 | -27000042 | 267 | 89 | horizontal | [3, 3, 23] |
| 5 | -16 | 4 | -1 | horizontal | [5, 4, 1] |
| 5 | -12 | 11 | -11 | horizontal | [5, 3, 1] |
| 5 | 2 | 16 | -1 | horizontal | [5, 2, 1] |
| 5 | 20 | 19 | -19 | horizontal | [5, 1, 1] |
| 5 | -19 | 15 | 5 | horizontal | [5, 5, 2] |
| 5 | -44 | 35 | 5 | horizontal | [5, 5, 3] |
| 5 | 56 | 40 | 5 | horizontal | [5, 0, 2] |
| 5 | 131 | 60 | 5 | horizontal | [5, 0, 3] |
| 5 | -844 | 115 | 5 | horizontal | [5, 5, 7] |
| 5 | -15244 | 235 | 5 | horizontal | [5, 5, 13] |
| 7 | -9 | 3 | -3 | horizontal | [7, 5, 1] |
| 7 | -10 | 7 | 0 | horizontal | [7, 7, 2] |
| 7 | -7 | 12 | -3 | horizontal | [7, 4, 1] |
| 7 | -1 | 19 | -19 | horizontal | [7, 3, 1] |
| 7 | 15 | 27 | -3 | horizontal | [7, 1, 1] |
| 7 | 18 | 28 | 0 | horizontal | [7, 0, 1] |
| 7 | -17 | 35 | 5 | horizontal | [7, 7, 3] |
| 7 | -73 | 91 | 13 | horizontal | [7, 7, 5] |
| 7 | 116 | 112 | 7 | horizontal | [7, 0, 4] |
| 7 | -10657 | 427 | 61 | horizontal | [7, 7, 17] |
| 11 | -5 | 7 | -7 | horizontal | [11, 9, 2] |
| 11 | -4 | 8 | -2 | horizontal | [11, 6, 1] |
| 11 | -6 | 11 | 0 | horizontal | [11, 11, 3] |
| 11 | -2 | 19 | -19 | horizontal | [11, 5, 1] |
| 11 | 1 | 28 | -7 | horizontal | [11, 4, 1] |
| 11 | 10 | 43 | -43 | horizontal | [11, 1, 1] |
| 11 | 16 | 88 | 2 | horizontal | [11, 0, 2] |
| 11 | -18 | 99 | 33 | horizontal | [11, 11, 5] |
| 11 | -50 | 187 | 17 | horizontal | [11, 11, 7] |
| 13 | -3 | 3 | -3 | horizontal | [13, 7, 1] |
| 13 | -4 | 4 | -1 | horizontal | [13, 10, 2] |
| 13 | -5 | 12 | -3 | horizontal | [13, 12, 3] |
| 13 | -2 | 16 | -1 | horizontal | [13, 6, 1] |
| 13 | 0 | 27 | -3 | horizontal | [13, 5, 1] |
| 13 | 5 | 43 | -43 | horizontal | [13, 3, 1] |
| 13 | -11 | 91 | 13 | horizontal | [13, 13, 5] |
| 13 | -128 | 403 | 13 | horizontal | [13, 13, 11] |
| 17 | -2 | 4 | -1 | horizontal | [17, 8, 1] |
| 17 | -3 | 8 | -2 | horizontal | [17, 14, 3] |
| 17 | -4 | 16 | -1 | horizontal | [17, 16, 4] |
| 17 | -1 | 19 | -19 | horizontal | [17, 7, 1] |
| 17 | 2 | 43 | -43 | horizontal | [17, 5, 1] |
| 17 | 7 | 67 | -67 | horizontal | [17, 1, 1] |
| 17 | -5 | 51 | 17 | horizontal | [17, 17, 5] |
| 17 | -13 | 187 | 17 | horizontal | [17, 17, 7] |
| 19 | -3 | 3 | -3 | horizontal | [19, 15, 3] |
| 19 | -2 | 8 | -2 | horizontal | [19, 12, 2] |
| 19 | -1 | 12 | -3 | horizontal | [19, 8, 1] |
| 19 | -4 | 19 | 0 | horizontal | [19, 19, 5] |
| 19 | 0 | 27 | -3 | horizontal | [19, 7, 1] |
| 19 | 5 | 67 | -67 | horizontal | [19, 3, 1] |
| 23 | -2 | 7 | -7 | horizontal | [23, 19, 4] |
| 23 | -1 | 11 | -11 | horizontal | [23, 9, 1] |
| 23 | -3 | 19 | -19 | horizontal | [23, 21, 5] |
| 23 | 0 | 28 | -7 | horizontal | [23, 8, 1] |
| 23 | 1 | 43 | -43 | horizontal | [23, 7, 1] |
| 23 | 3 | 67 | -67 | horizontal | [23, 5, 1] |
| 23 | -5 | 115 | 5 | horizontal | [23, 23, 7] |
| 29 | -2 | 4 | -1 | horizontal | [29, 24, 5] |
| 29 | -1 | 7 | -7 | horizontal | [29, 15, 2] |
| 29 | 0 | 16 | -1 | horizontal | [29, 10, 1] |
| 29 | -3 | 28 | -7 | horizontal | [29, 28, 7] |
| 29 | 2 | 67 | -67 | horizontal | [29, 7, 1] |
| 29 | 6 | 232 | 29 | horizontal | [29, 0, 2] |
| 31 | 0 | 3 | -3 | horizontal | [31, 11, 1] |
| 31 | -1 | 11 | -11 | horizontal | [31, 19, 3] |
| 31 | -2 | 12 | -3 | horizontal | [31, 22, 4] |
| 31 | -3 | 27 | -3 | horizontal | [31, 29, 7] |
| 31 | 1 | 43 | -43 | horizontal | [31, 9, 1] |
| 31 | -8 | 403 | 13 | horizontal | [31, 31, 11] |
| 41 | 0 | 4 | -1 | horizontal | [41, 18, 2] |
| 41 | -1 | 8 | -2 | horizontal | [41, 22, 3] |
| 41 | -2 | 16 | -1 | horizontal | [41, 36, 8] |
| 41 | 1 | 43 | -43 | horizontal | [41, 11, 1] |
| 41 | 4 | 163 | -163 | horizontal | [41, 1, 1] |
| 41 | -3 | 123 | 41 | horizontal | [41, 41, 11] |
| 47 | -1 | 11 | -11 | horizontal | [47, 41, 9] |
| 47 | 0 | 19 | -19 | horizontal | [47, 13, 1] |
| 47 | -2 | 43 | -43 | horizontal | [47, 45, 11] |
| 47 | 1 | 67 | -67 | horizontal | [47, 11, 1] |
| 47 | 3 | 163 | -163 | horizontal | [47, 5, 1] |
| 47 | -3 | 235 | 5 | horizontal | [47, 47, 13] |
| 59 | -1 | 8 | -2 | horizontal | [59, 46, 9] |
| 59 | 0 | 11 | -11 | horizontal | [59, 15, 1] |
| 59 | -2 | 43 | -43 | horizontal | [59, 55, 13] |
| 59 | 1 | 67 | -67 | horizontal | [59, 13, 1] |
| 71 | -1 | 7 | -7 | horizontal | [71, 63, 14] |
| 71 | 0 | 11 | -11 | horizontal | [71, 29, 3] |
| 71 | 1 | 28 | -7 | horizontal | [71, 16, 1] |
| 71 | -2 | 67 | -67 | horizontal | [71, 69, 17] |
| 71 | 2 | 163 | -163 | horizontal | [71, 11, 1] |


The following integer endpoints are divided by10^70. Each real interval contains only its displayed integer; each imaginary interval contains0.

| p | t | real lower | real upper | imaginary lower | imaginary upper |
| --- | --- | --- | --- | --- | --- |
| 2 | -104 | -1040000000000000000000000000000000000000000000000000000000000000016504319 | -1039999999999999999999999999999999999999999999999999999999999999983495681 | -9070391 | 9070391 |
| 2 | -23 | -230000000000000000000000000000000000000000000000000000000000000017235099 | -229999999999999999999999999999999999999999999999999999999999999982734635 | -24939144 | 26243284 |
| 2 | 152 | 1519999999999999999999999999999999999999999999999999999999999999980774243 | 1520000000000000000000000000000000000000000000000000000000000000019225757 | -9099667 | 9099667 |
| 2 | -1128 | -11280000000000000000000000000000000000000000000000000000000000001301222202 | -11279999999999999999999999999999999999999999999999999999999999998214398352 | -86262536 | 86262536 |
| 2 | 2200 | 21999999999999999999999999999999999999999999999999999999999999986136658052 | 22000000000000000000000000000000000000000000000000000000000000007498819345 | -159675362 | 159675362 |
| 2 | -12392 | -123920000000000000000000000000000000000000000000000000000000001129997398704 | -123919999999999999999999999999999999999999999999999999999999997314309990542 | -1229076926 | 1229076926 |
| 2 | 20632 | 206319999999999999999999999999999999999999999999999999999999987592190527467 | 206320000000000000000000000000000000000000000000000000000000005142507252017 | -2129404283 | 2129404283 |
| 2 | -83048 | -830480000000000000000000000000000000000000000000000000000000116299938310504 | -830479999999999999999999999999999999999999999999999999999998970361509112720 | -20695050569 | 20695050569 |
| 2 | 614552 | 6145519999999999999999999999999999999999999999999999999999676716645348586481 | 6145520000000000000000000000000000000000000000000000000000140901604035202532 | -755379038513 | 755379038513 |
| 2 | 2508952 | 25089519999999999999999999999999999999999999999999999999977925832375987670461 | 25089520000000000000000000000000000000000000000000000000009512471499539515433 | -12589805713713 | 12589805713713 |
| 2 | -6635624 | -66356240000000000000000000000000000000000000000000000000035373464527633722409 | -66356239999999999999999999999999999999999999999999999999451018052627034845606 | -132094849376585 | 132094849376585 |
| 2 | -199148648 | -1991486480000000000000000000000000000000000000000000004893459894276741586848657 | -1991486479999999999999999999999999999999999999999999989096913706473767973241087 | -118980561958103369 | 118980561958103369 |
| 2 | 24591257752 | 245912577519999999999999999999999999999999999999971877247325143880905106157564799 | 245912577520000000000000000000000000000000000000001619387826221310623967060987409 | -1209459916880163064113 | 1209459916880163064113 |
| 2 | -248 | -2480000000000000000000000000000000000000000000000000000000000000037185304 | -2479999999999999999999999999999999999999999999999999999999999999965760214 | -19647058 | 19647058 |
| 2 | 544 | 5439999999999999999999999999999999999999999999999999999999999999768538005 | 5440000000000000000000000000000000000000000000000000000000000000145933935 | -37303673 | 37303673 |
| 2 | -4073 | -40730000000000000000000000000000000000000000000000000000000000032971352345 | -40729999999999999999999999999999999999999999999999999999999999896412404150 | -331898432 | 331898432 |
| 3 | -42 | -420000000000000000000000000000000000000000000000000000000000000004549987 | -419999999999999999999999999999999999999999999999999999999999999995450013 | -2474165 | 2474165 |
| 3 | -34 | -340000000000000000000000000000000000000000000000000000000000000009612296 | -339999999999999999999999999999999999999999999999999999999999999990380597 | -7400566 | 7707443 |
| 3 | 22 | 219999999999999999999999999999999999999999999999999999999999999994903033 | 220000000000000000000000000000000000000000000000000000000000000005107894 | -8796976 | 9378761 |
| 3 | 66 | 659999999999999999999999999999999999999999999999999999999999999995043135 | 660000000000000000000000000000000000000000000000000000000000000004956865 | -2600161 | 2600161 |
| 3 | -69 | -690000000000000000000000000000000000000000000000000000000000000005049367 | -689999999999999999999999999999999999999999999999999999999999999995384134 | -3821116 | 3821116 |
| 3 | 174 | 1739999999999999999999999999999999999999999999999999999999999999987431464 | 1740000000000000000000000000000000000000000000000000000000000000011940481 | -7623848 | 7623848 |
| 3 | 1416 | 14159999999999999999999999999999999999999999999999999999999999996399111054 | 14160000000000000000000000000000000000000000000000000000000000002159481802 | -68179946 | 68179946 |
| 3 | -1770 | -17700000000000000000000000000000000000000000000000000000000000000730599710 | -17699999999999999999999999999999999999999999999999999999999999989392930773 | -94008216 | 94008216 |
| 3 | 3333 | 33329999999999999999999999999999999999999999999999999999999999937488378652 | 33330000000000000000000000000000000000000000000000000000000000011628613792 | -177815180 | 177815180 |
| 3 | -8682 | -86820000000000000000000000000000000000000000000000000000000000154061580861 | -86819999999999999999999999999999999999999999999999999999999998842124188609 | -603236341 | 603236341 |
| 3 | -110634 | -1106340000000000000000000000000000000000000000000000000000001181180291291710 | -1106339999999999999999999999999999999999999999999999999999998472518912370363 | -36722520154 | 36722520154 |
| 3 | -326634 | -3266340000000000000000000000000000000000000000000000000000013618362682054092 | -3266339999999999999999999999999999999999999999999999999999943918149402940726 | -320077800154 | 320077800154 |
| 3 | -27000042 | -270000420000000000000000000000000000000000000000000000015927577735633186486797 | -270000419999999999999999999999999999999999999999999999976561372157283806326125 | -2187007506004186 | 2187007506004186 |
| 3 | -234 | -2340000000000000000000000000000000000000000000000000000000000000024987797 | -2339999999999999999999999999999999999999999999999999999999999999976432264 | -11758720 | 11758720 |
| 5 | -16 | -160000000000000000000000000000000000000000000000000000000000000002325797 | -159999999999999999999999999999999999999999999999999999999999999997673893 | -1297055 | 1319719 |
| 5 | -12 | -120000000000000000000000000000000000000000000000000000000000000002140049 | -119999999999999999999999999999999999999999999999999999999999999997863842 | -1796119 | 1866067 |
| 5 | -19 | -190000000000000000000000000000000000000000000000000000000000000001029296 | -189999999999999999999999999999999999999999999999999999999999999999036386 | -675631 | 675631 |
| 5 | 2 | 19999999999999999999999999999999999999999999999999999999999999998792979 | 20000000000000000000000000000000000000000000000000000000000000001210884 | -2086884 | 2212070 |
| 5 | 20 | 199999999999999999999999999999999999999999999999999999999999999998051040 | 200000000000000000000000000000000000000000000000000000000000000001951967 | -2132981 | 2247232 |
| 5 | -44 | -440000000000000000000000000000000000000000000000000000000000000001672044 | -439999999999999999999999999999999999999999999999999999999999999998567608 | -1402134 | 1402134 |
| 5 | 56 | 559999999999999999999999999999999999999999999999999999999999999998452479 | 560000000000000000000000000000000000000000000000000000000000000001655991 | -1401432 | 1401432 |
| 5 | 131 | 1309999999999999999999999999999999999999999999999999999999999999994471439 | 1310000000000000000000000000000000000000000000000000000000000000005437501 | -3456197 | 3456197 |
| 5 | -844 | -8440000000000000000000000000000000000000000000000000000000000000289472292 | -8439999999999999999999999999999999999999999999999999999999999999029352616 | -26363042 | 26363042 |
| 5 | -15244 | -152440000000000000000000000000000000000000000000000000000000000997493685109 | -152439999999999999999999999999999999999999999999999999999999993907826545287 | -929731073 | 929731073 |
| 7 | -9 | -90000000000000000000000000000000000000000000000000000000000000001337489 | -89999999999999999999999999999999999999999999999999999999999999998662510 | -885838 | 904233 |
| 7 | -10 | -100000000000000000000000000000000000000000000000000000000000000000505785 | -99999999999999999999999999999999999999999999999999999999999999999494215 | -258193 | 258193 |
| 7 | -7 | -70000000000000000000000000000000000000000000000000000000000000000906207 | -69999999999999999999999999999999999999999999999999999999999999999092608 | -782664 | 817909 |
| 7 | -1 | -10000000000000000000000000000000000000000000000000000000000000000616345 | -9999999999999999999999999999999999999999999999999999999999999999379174 | -914118 | 949652 |
| 7 | 15 | 149999999999999999999999999999999999999999999999999999999999999999066372 | 150000000000000000000000000000000000000000000000000000000000000000925047 | -810035 | 844097 |
| 7 | 18 | 179999999999999999999999999999999999999999999999999999999999999999412061 | 180000000000000000000000000000000000000000000000000000000000000000587939 | -298245 | 298245 |
| 7 | -17 | -170000000000000000000000000000000000000000000000000000000000000000540903 | -169999999999999999999999999999999999999999999999999999999999999999517452 | -416764 | 416764 |
| 7 | -73 | -730000000000000000000000000000000000000000000000000000000000000001890722 | -729999999999999999999999999999999999999999999999999999999999999997753222 | -1504407 | 1504407 |
| 7 | 116 | 1159999999999999999999999999999999999999999999999999999999999999996077483 | 1160000000000000000000000000000000000000000000000000000000000000003375617 | -2239374 | 2239374 |
| 7 | -10657 | -106570000000000000000000000000000000000000000000000000000000000262649535266 | -106569999999999999999999999999999999999999999999999999999999997839938991167 | -454392995 | 454392995 |
| 11 | -5 | -50000000000000000000000000000000000000000000000000000000000004894630995 | -49999999999999999999999999999999999999999999999999999999999995105188538 | -4894743118 | 4894610628 |
| 11 | -4 | -40000000000000000000000000000000000000000000000000000000000004491681611 | -39999999999999999999999999999999999999999999999999999999999995508722192 | -4491876596 | 4491014811 |
| 11 | -6 | -60000000000000000000000000000000000000000000000000000000000003236371158 | -59999999999999999999999999999999999999999999999999999999999996767053740 | -3234414203 | 3234414203 |
| 11 | -2 | -20000000000000000000000000000000000000000000000000000000000005004583305 | -19999999999999999999999999999999999999999999999999999999999994995756941 | -5004245990 | 5003871812 |
| 11 | 1 | 9999999999999999999999999999999999999999999999999999999999993820283831 | 10000000000000000000000000000000000000000000000000000000000006176843228 | -6178135720 | 6176008727 |
| 11 | 10 | 99999999999999999999999999999999999999999999999999999999999992374633521 | 100000000000000000000000000000000000000000000000000000000000007623960236 | -7619908249 | 7619750198 |
| 11 | 16 | 159999999999999999999999999999999999999999999999999999999999990887019721 | 160000000000000000000000000000000000000000000000000000000000009249880072 | -9163502288 | 9163502288 |
| 11 | -18 | -180000000000000000000000000000000000000000000000000000000000008074751963 | -179999999999999999999999999999999999999999999999999999999999991956331874 | -8048386174 | 8048386174 |
| 11 | -50 | -500000000000000000000000000000000000000000000000000000000000022371851733 | -499999999999999999999999999999999999999999999999999999999999977723832732 | -22213282893 | 22213282893 |
| 13 | -3 | -30000000000000000000000000000000000000000000000000000000000000000328566 | -29999999999999999999999999999999999999999999999999999999999999999672707 | -331827 | 337758 |
| 13 | -4 | -40000000000000000000000000000000000000000000000000000000000000000682709 | -39999999999999999999999999999999999999999999999999999999999999999316852 | -558879 | 562768 |
| 13 | -5 | -50000000000000000000000000000000000000000000000000000000000000000202599 | -49999999999999999999999999999999999999999999999999999999999999999797377 | -114473 | 117188 |
| 13 | -2 | -20000000000000000000000000000000000000000000000000000000000000000196464 | -19999999999999999999999999999999999999999999999999999999999999999804173 | -235481 | 243108 |
| 13 | 0 | -156401 | 156370 | -258321 | 258215 |
| 13 | 5 | 49999999999999999999999999999999999999999999999999999999999999999798278 | 50000000000000000000000000000000000000000000000000000000000000000206298 | -287696 | 297975 |
| 13 | -11 | -110000000000000000000000000000000000000000000000000000000000000000173982 | -109999999999999999999999999999999999999999999999999999999999999999849160 | -135745 | 135745 |
| 13 | -128 | -1280000000000000000000000000000000000000000000000000000000000000001823251 | -1279999999999999999999999999999999999999999999999999999999999999994626142 | -1457981 | 1457981 |
| 17 | -2 | -20000000000000000000000000000000000000000000000000000000210285343298798 | -19999999999999999999999999999999999999999999999999999999789714662201049 | -210285006929185 | 210284998410485 |
| 17 | -3 | -30000000000000000000000000000000000000000000000000000000000019348769544 | -29999999999999999999999999999999999999999999999999999999999980651014968 | -19348907004 | 19348675590 |
| 17 | -4 | -40000000000000000000000000000000000000000000000000000000000005123874825 | -39999999999999999999999999999999999999999999999999999999999994876149335 | -5123756110 | 5123771974 |
| 17 | -1 | -10000000000000000000000000000000000000000000000000000000000008372181476 | -9999999999999999999999999999999999999999999999999999999999991627830637 | -8371978584 | 8371987910 |
| 17 | 2 | 19999999999999999999999999999999999999999999999999999999999993416825913 | 20000000000000000000000000000000000000000000000000000000000006583174462 | -6582444120 | 6582453551 |
| 17 | -5 | -50000000000000000000000000000000000000000000000000000000000003231374143 | -49999999999999999999999999999999999999999999999999999999999996772437074 | -3229085905 | 3229085905 |
| 17 | 7 | 69999999999999999999999999999999999999999999999999999999999994016601392 | 70000000000000000000000000000000000000000000000000000000000005983519323 | -5981657209 | 5981747969 |
| 17 | -13 | -130000000000000000000000000000000000000000000000000000000000006479893237 | -129999999999999999999999999999999999999999999999999999999999993535244932 | -6467088674 | 6467088674 |
| 19 | -3 | -30000000000000000000000000000000000000000000000000001813904679964176090 | -29999999999999999999999999999999999999999999999999998186095315695626506 | -1813899456485942606 | 1813899456683770145 |
| 19 | -2 | -20000000000000000000000000000000000000000000000000000000000020153089620 | -19999999999999999999999999999999999999999999999999999999999979846696582 | -20153131081 | 20153076486 |
| 19 | -1 | -10000000000000000000000000000000000000000000000000000000000012167855322 | -9999999999999999999999999999999999999999999999999999999999987832235348 | -12167865434 | 12167676034 |
| 19 | -4 | -40000000000000000000000000000000000000000000000000000000000007185121478 | -39999999999999999999999999999999999999999999999999999999999992817458043 | -7183334271 | 7183334271 |
| 19 | 0 | -5295256543 | 5295194772 | -5295153509 | 5295058605 |
| 19 | 5 | 49999999999999999999999999999999999999999999999999999999999994321871999 | 50000000000000000000000000000000000000000000000000000000000005677889689 | -5677065667 | 5676924930 |
| 23 | -2 | -20000000000000000000000000000000000000000000000000000000000000000929992 | -19999999999999999999999999999999999999999999999999999999999999999070936 | -929973 | 929014 |
| 23 | -1 | -10000000000000000000000000000000000000000000000000000000000000002295534 | -9999999999999999999999999999999999999999999999999999999999999997705023 | -1148126 | 1147306 |
| 23 | -3 | -30000000000000000000000000000000000000000000000000000000000000002744800 | -29999999999999999999999999999999999999999999999999999999999999997254720 | -1376266 | 1375152 |
| 23 | 0 | -3223852 | 3221258 | -1382857 | 1383400 |
| 23 | 1 | 9999999999999999999999999999999999999999999999999999999999999992934398 | 10000000000000000000000000000000000000000000000000000000000000007067147 | -2833086 | 2829038 |
| 23 | 3 | 29999999999999999999999999999999999999999999999999999999999999979466309 | 30000000000000000000000000000000000000000000000000000000000000020533232 | -7712474 | 7711785 |
| 23 | -5 | -50000000000000000000000000000000000000000000000000000000000000007744594 | -49999999999999999999999999999999999999999999999999999999999999992241713 | -3099445 | 3099445 |
| 29 | -2 | -20000000000000000000000000000000000000000000000000000000000039216479377 | -19999999999999999999999999999999999999999999999999999999999960783708896 | -19608245340 | 19608607368 |
| 29 | -1 | -10000000000000000000000000000000000000000000000000000000000000001361954 | -9999999999999999999999999999999999999999999999999999999999999998637779 | -1362960 | 1362011 |
| 29 | 0 | -2232514 | 2232469 | -1117050 | 1116148 |
| 29 | -3 | -30000000000000000000000000000000000000000000000000000000000000006438930 | -29999999999999999999999999999999999999999999999999999999999999993565141 | -2764275 | 2765374 |
| 29 | 2 | 19999999999999999999999999999999999999999999999999999999999999992635993 | 20000000000000000000000000000000000000000000000000000000000000007358773 | -2947515 | 2951794 |
| 29 | 6 | 59999999999999999999999999999999999999999999999999999999999999958061183 | 60000000000000000000000000000000000000000000000000000000000000041965855 | -15232782 | 15232782 |
| 31 | 0 | -380011208002743 | 380011363422588 | -162861984055763 | 162861981212323 |
| 31 | -1 | -10000000000000000000000000000000000000000000000000000000000000004961736 | -9999999999999999999999999999999999999999999999999999999999999995037135 | -2480849 | 2482283 |
| 31 | -2 | -20000000000000000000000000000000000000000000000000000000000000000757301 | -19999999999999999999999999999999999999999999999999999999999999999243059 | -757403 | 756858 |
| 31 | -3 | -30000000000000000000000000000000000000000000000000000000000000002048237 | -29999999999999999999999999999999999999999999999999999999999999997951512 | -1023881 | 1025017 |
| 31 | 1 | 9999999999999999999999999999999999999999999999999999999999999982993688 | 10000000000000000000000000000000000000000000000000000000000000016990766 | -6794851 | 6807053 |
| 31 | -8 | -80000000000000000000000000000000000000000000000000000000000000042720307 | -79999999999999999999999999999999999999999999999999999999999999957294357 | -15704332 | 15704332 |
| 41 | 0 | -10653679251121 | 10653679171888 | -4565862928719 | 4565862960848 |
| 41 | -1 | -10000000000000000000000000000000000000000000000000000000000000846259372 | -9999999999999999999999999999999999999999999999999999999999999153740467 | -423130655 | 423130458 |
| 41 | -2 | -20000000000000000000000000000000000000000000000000000000000000093854010 | -19999999999999999999999999999999999999999999999999999999999999906145979 | -93854057 | 93853751 |
| 41 | 1 | 9999999999999999999999999999999999999999999999999999999999998528469618 | 10000000000000000000000000000000000000000000000000000000000001471524247 | -588612804 | 588613015 |
| 41 | -3 | -30000000000000000000000000000000000000000000000000000000000000158617378 | -29999999999999999999999999999999999999999999999999999999999999841384589 | -79302956 | 79302956 |
| 41 | 4 | 39999999999999999999999999999999999999999999999999999999999994324379217 | 40000000000000000000000000000000000000000000000000000000000005675698871 | -2091007909 | 2091074283 |
| 47 | -1 | -10000000000000000000000000000000000000000000000000000000000094500873740 | -9999999999999999999999999999999999999999999999999999999999905499128070 | -47250443270 | 47250443324 |
| 47 | 0 | -98746434342 | 98746433549 | -42319909098 | 42319907756 |
| 47 | -2 | -20000000000000000000000000000000000000000000000000000000000014871747871 | -19999999999999999999999999999999999999999999999999999999999985128252476 | -14871748586 | 14871749955 |
| 47 | 1 | 9999999999999999999999999999999999999999999999999999999999722715875105 | 10000000000000000000000000000000000000000000000000000000000277284127704 | -110913697141 | 110913699500 |
| 47 | 3 | 29999999999999999999999999999999999999999999999999999999998780873076486 | 30000000000000000000000000000000000000000000000000000000001219127032504 | -457172935211 | 457172907963 |
| 47 | -3 | -30000000000000000000000000000000000000000000000000000000000065053983267 | -29999999999999999999999999999999999999999999999999999999999934945995657 | -32527096206 | 32527096206 |
| 59 | -1 | -10000000000000000000000000000000000000000000000000000000964260229294177 | -9999999999999999999999999999999999999999999999999999999035739770705586 | -482130114654871 | 482130114655235 |
| 59 | 0 | -1265979389651627 | 1265979389653108 | -542562595572968 | 542562595572547 |
| 59 | -2 | -20000000000000000000000000000000000000000000000000000000171644754012059 | -19999999999999999999999999999999999999999999999999999999828355245990138 | -171644754014451 | 171644754008805 |
| 59 | 1 | 9999999999999999999999999999999999999999999999999999998126081938564995 | 10000000000000000000000000000000000000000000000000000001873918061437332 | -749567224627876 | 749567224629040 |
| 71 | -1 | -10000000000000000000000000000000000000000000000000011814580354599910022 | -9999999999999999999999999999999999999999999999999988185419645400089583 | -5907290177299962796 | 5907290177299963276 |
| 71 | 0 | -13779391532882977912 | 13779391532882978370 | -5905453514092716419 | 5905453514092717243 |
| 71 | 1 | 9999999999999999999999999999999999999999999999999985292769723692477059 | 10000000000000000000000000000000000000000000000000014707230276307524238 | -5882892110523026898 | 5882892110523025472 |
| 71 | -2 | -20000000000000000000000000000000000000000000000000002266605070361900845 | -19999999999999999999999999999999999999999999999999997733394929638085843 | -2266605070361916537 | 2266605070361907836 |
| 71 | 2 | 19999999999999999999999999999999999999999999999999874905833449463520727 | 20000000000000000000000000000000000000000000000000125094166550536506329 | -48113140980976139898 | 48113140980976194009 |


## Annex C. All505 exact difference certificates

The principal part column gives d:c_d after conductor transfer. H is the transfer divisor. The factorization equals the valuation formula in every one of the502 transferred rows. The three direct rows are explicitly marked. Zero terms are d,c,z,f and their total weighted z-count is0.

| p | tA | tB | absolute difference | prime factorization | D | principal part | H | cancelled zero terms |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | -248 | -104 | 144 | 2^4 · 3^2 | 4 | 12:1/2 | 1 | none |
| 2 | -248 | 544 | 792 | 2^3 · 3^2 · 11 | direct | direct | — | none |
| 2 | -248 | -23 | 225 | 3^2 · 5^2 | 7 | 12:1/2 | 1 | none |
| 2 | -248 | -4073 | 3825 | 3^2 · 5^2 · 17 | direct | direct | — | none |
| 2 | -248 | 152 | 400 | 2^4 · 5^2 | 8 | 12:1/2 | 1 | none |
| 2 | -248 | -1128 | 880 | 2^4 · 5 · 11 | 20 | 12:1/2 | 1 | none |
| 2 | -248 | 2200 | 2448 | 2^4 · 3^2 · 17 | 24 | 12:1/2 | 1 | none |
| 2 | -248 | -12392 | 12144 | 2^4 · 3 · 11 · 23 | 4 | 108:1/2 | 4 | none |
| 2 | -248 | 20632 | 20880 | 2^4 · 3^2 · 5 · 29 | 40 | 12:1/2 | 1 | none |
| 2 | -248 | -83048 | 82800 | 2^4 · 3^2 · 5^2 · 23 | 52 | 12:1/2 | 1 | none |
| 2 | -248 | 614552 | 614800 | 2^4 · 5^2 · 29 · 53 | 8 | 12:-1, 108:1/2 | 2 | none |
| 2 | -248 | 2508952 | 2509200 | 2^4 · 3^2 · 5^2 · 17 · 41 | 88 | 12:1/2 | 1 | none |
| 2 | -248 | -6635624 | 6635376 | 2^4 · 3^2 · 11 · 59 · 71 | 4 | 12:-3/2, 300:1/2 | 4 | none |
| 2 | -248 | -199148648 | 199148400 | 2^4 · 3^2 · 5^2 · 11 · 47 · 107 | 148 | 12:1/2 | 1 | none |
| 2 | -248 | 24591257752 | 24591258000 | 2^4 · 3^2 · 5^3 · 53 · 149 · 173 | 232 | 12:1/2 | 1 | none |
| 2 | -104 | 544 | 648 | 2^3 · 3^4 | 4 | 4:-1/2, 16:1/2 | 1 | (16,1/2,2,2); (4,-1/2,2,1) |
| 2 | -104 | -23 | 81 | 3^4 | 4 | 7:1 | 1 | none |
| 2 | -104 | -4073 | 3969 | 3^4 · 7^2 | 4 | 7:-1, 28:1/2 | 1 | none |
| 2 | -104 | 152 | 256 | 2^8 | 4 | 8:1 | 1 | none |
| 2 | -104 | -1128 | 1024 | 2^10 | 4 | 20:1/2 | 1 | none |
| 2 | -104 | 2200 | 2304 | 2^8 · 3^2 | 4 | 24:1/2 | 1 | none |
| 2 | -104 | -12392 | 12288 | 2^12 · 3 | 4 | 4:-1/2, 36:1/2 | 1 | (36,1/2,2,3); (4,-1/2,2,1) |
| 2 | -104 | 20632 | 20736 | 2^8 · 3^4 | 4 | 40:1/2 | 1 | none |
| 2 | -104 | -83048 | 82944 | 2^10 · 3^4 | 4 | 52:1/2 | 1 | none |
| 2 | -104 | 614552 | 614656 | 2^8 · 7^4 | 4 | 8:-1/2, 72:1/2 | 1 | none |
| 2 | -104 | 2508952 | 2509056 | 2^8 · 3^4 · 11^2 | 4 | 88:1/2 | 1 | none |
| 2 | -104 | -6635624 | 6635520 | 2^14 · 3^4 · 5 | 4 | 4:-1/2, 100:1/2 | 1 | (100,1/2,2,5); (4,-1/2,2,1) |
| 2 | -104 | -199148648 | 199148544 | 2^10 · 3^4 · 7^4 | 4 | 148:1/2 | 1 | none |
| 2 | -104 | 24591257752 | 24591257856 | 2^8 · 3^8 · 11^4 | 4 | 232:1/2 | 1 | none |
| 2 | 544 | -23 | 567 | 3^4 · 7 | 7 | 4:-1/2, 16:1/2 | 1 | none |
| 2 | 544 | -4073 | 4617 | 3^5 · 19 | direct | direct | — | none |
| 2 | 544 | 152 | 392 | 2^3 · 7^2 | 8 | 4:-1/2, 16:1/2 | 1 | none |
| 2 | 544 | -1128 | 1672 | 2^3 · 11 · 19 | 20 | 4:-1/2, 16:1/2 | 1 | none |
| 2 | 544 | 2200 | 1656 | 2^3 · 3^2 · 23 | 24 | 4:-1/2, 16:1/2 | 1 | none |
| 2 | 544 | -12392 | 12936 | 2^3 · 3 · 7^2 · 11 | 4 | 4:1/2, 16:-1/2, 36:-1/2, 144:1/2 | 4 | (144,1/2,2,6); (16,-1/2,2,2); (36,-1/2,2,3); (4,1/2,2,1) |
| 2 | 544 | 20632 | 20088 | 2^3 · 3^4 · 31 | 40 | 4:-1/2, 16:1/2 | 1 | none |
| 2 | 544 | -83048 | 83592 | 2^3 · 3^5 · 43 | 52 | 4:-1/2, 16:1/2 | 1 | none |
| 2 | 544 | 614552 | 614008 | 2^3 · 23 · 47 · 71 | 8 | 4:3/2, 16:-3/2, 36:-1/2, 144:1/2 | 2 | none |
| 2 | 544 | 2508952 | 2508408 | 2^3 · 3^4 · 7^2 · 79 | 88 | 4:-1/2, 16:1/2 | 1 | none |
| 2 | 544 | -6635624 | 6636168 | 2^3 · 3^4 · 7^2 · 11 · 19 | 4 | 4:1/2, 16:-1/2, 100:-1/2, 400:1/2 | 4 | (400,1/2,2,10); (16,-1/2,2,2); (100,-1/2,2,5); (4,1/2,2,1) |
| 2 | 544 | -199148648 | 199149192 | 2^3 · 3^5 · 11 · 67 · 139 | 148 | 4:-1/2, 16:1/2 | 1 | none |
| 2 | 544 | 24591257752 | 24591257208 | 2^3 · 3^4 · 7^2 · 23 · 151 · 223 | 232 | 4:-1/2, 16:1/2 | 1 | none |
| 2 | -23 | -4073 | 4050 | 2 · 3^4 · 5^2 | 7 | 7:-1, 28:1/2 | 1 | (28,1/2,2,2); (7,-1,1,1) |
| 2 | -23 | 152 | 175 | 5^2 · 7 | 7 | 8:1 | 1 | none |
| 2 | -23 | -1128 | 1105 | 5 · 13 · 17 | 7 | 20:1/2 | 1 | none |
| 2 | -23 | 2200 | 2223 | 3^2 · 13 · 19 | 7 | 24:1/2 | 1 | none |
| 2 | -23 | -12392 | 12369 | 3 · 7 · 19 · 31 | 7 | 4:-1/2, 36:1/2 | 1 | none |
| 2 | -23 | 20632 | 20655 | 3^5 · 5 · 17 | 7 | 40:1/2 | 1 | none |
| 2 | -23 | -83048 | 83025 | 3^4 · 5^2 · 41 | 7 | 52:1/2 | 1 | none |
| 2 | -23 | 614552 | 614575 | 5^2 · 13 · 31 · 61 | 7 | 8:-1/2, 72:1/2 | 1 | none |
| 2 | -23 | 2508952 | 2508975 | 3^5 · 5^2 · 7 · 59 | 7 | 88:1/2 | 1 | none |
| 2 | -23 | -6635624 | 6635601 | 3^5 · 7 · 47 · 83 | 7 | 4:-1/2, 100:1/2 | 1 | none |
| 2 | -23 | -199148648 | 199148625 | 3^4 · 5^3 · 13 · 17 · 89 | 7 | 148:1/2 | 1 | none |
| 2 | -23 | 24591257752 | 24591257775 | 3^4 · 5^2 · 7 · 17 · 19 · 41 · 131 | 7 | 232:1/2 | 1 | none |
| 2 | -4073 | 152 | 4225 | 5^2 · 13^2 | 8 | 7:-1, 28:1/2 | 1 | none |
| 2 | -4073 | -1128 | 2945 | 5 · 19 · 31 | 20 | 7:-1, 28:1/2 | 1 | none |
| 2 | -4073 | 2200 | 6273 | 3^2 · 17 · 41 | 24 | 7:-1, 28:1/2 | 1 | none |
| 2 | -4073 | -12392 | 8319 | 3 · 47 · 59 | 4 | 7:1, 28:-1/2, 63:-1, 252:1/2 | 4 | none |
| 2 | -4073 | 20632 | 24705 | 3^4 · 5 · 61 | 40 | 7:-1, 28:1/2 | 1 | none |
| 2 | -4073 | -83048 | 78975 | 3^5 · 5^2 · 13 | 52 | 7:-1, 28:1/2 | 1 | none |
| 2 | -4073 | 614552 | 618625 | 5^3 · 7^2 · 101 | 8 | 7:3, 28:-3/2, 63:-1, 252:1/2 | 2 | none |
| 2 | -4073 | 2508952 | 2513025 | 3^4 · 5^2 · 17 · 73 | 88 | 7:-1, 28:1/2 | 1 | none |
| 2 | -4073 | -6635624 | 6631551 | 3^4 · 19 · 31 · 139 | 4 | 7:3, 28:-3/2, 175:-1, 700:1/2 | 4 | none |
| 2 | -4073 | -199148648 | 199144575 | 3^6 · 5^2 · 7^2 · 223 | 148 | 7:-1, 28:1/2 | 1 | none |
| 2 | -4073 | 24591257752 | 24591261825 | 3^4 · 5^2 · 13^2 · 181 · 397 | 232 | 7:-1, 28:1/2 | 1 | none |
| 2 | 152 | -1128 | 1280 | 2^8 · 5 | 8 | 20:1/2 | 1 | none |
| 2 | 152 | 2200 | 2048 | 2^11 | 8 | 24:1/2 | 1 | none |
| 2 | 152 | -12392 | 12544 | 2^8 · 7^2 | 8 | 4:-1/2, 36:1/2 | 1 | none |
| 2 | 152 | 20632 | 20480 | 2^12 · 5 | 8 | 40:1/2 | 1 | none |
| 2 | 152 | -83048 | 83200 | 2^8 · 5^2 · 13 | 8 | 52:1/2 | 1 | none |
| 2 | 152 | 614552 | 614400 | 2^13 · 3 · 5^2 | 8 | 8:-1/2, 72:1/2 | 1 | (72,1/2,2,3); (8,-1/2,2,1) |
| 2 | 152 | 2508952 | 2508800 | 2^11 · 5^2 · 7^2 | 8 | 88:1/2 | 1 | none |
| 2 | 152 | -6635624 | 6635776 | 2^8 · 7^2 · 23^2 | 8 | 4:-1/2, 100:1/2 | 1 | none |
| 2 | 152 | -199148648 | 199148800 | 2^8 · 5^2 · 29^2 · 37 | 8 | 148:1/2 | 1 | none |
| 2 | 152 | 24591257752 | 24591257600 | 2^12 · 5^2 · 7^2 · 13^2 · 29 | 8 | 232:1/2 | 1 | none |
| 2 | -1128 | 2200 | 3328 | 2^8 · 13 | 20 | 24:1/2 | 1 | none |
| 2 | -1128 | -12392 | 11264 | 2^10 · 11 | 20 | 4:-1/2, 36:1/2 | 1 | none |
| 2 | -1128 | 20632 | 21760 | 2^8 · 5 · 17 | 20 | 40:1/2 | 1 | none |
| 2 | -1128 | -83048 | 81920 | 2^14 · 5 | 20 | 52:1/2 | 1 | none |
| 2 | -1128 | 614552 | 615680 | 2^8 · 5 · 13 · 37 | 20 | 8:-1/2, 72:1/2 | 1 | none |
| 2 | -1128 | 2508952 | 2510080 | 2^8 · 5 · 37 · 53 | 20 | 88:1/2 | 1 | none |
| 2 | -1128 | -6635624 | 6634496 | 2^10 · 11 · 19 · 31 | 20 | 4:-1/2, 100:1/2 | 1 | none |
| 2 | -1128 | -199148648 | 199147520 | 2^14 · 5 · 11 · 13 · 17 | 20 | 148:1/2 | 1 | none |
| 2 | -1128 | 24591257752 | 24591258880 | 2^8 · 5 · 17 · 73 · 113 · 137 | 20 | 232:1/2 | 1 | none |
| 2 | 2200 | -12392 | 14592 | 2^8 · 3 · 19 | 24 | 4:-1/2, 36:1/2 | 1 | none |
| 2 | 2200 | 20632 | 18432 | 2^11 · 3^2 | 24 | 40:1/2 | 1 | none |
| 2 | 2200 | -83048 | 85248 | 2^8 · 3^2 · 37 | 24 | 52:1/2 | 1 | none |
| 2 | 2200 | 614552 | 612352 | 2^11 · 13 · 23 | 24 | 8:-1/2, 72:1/2 | 1 | none |
| 2 | 2200 | 2508952 | 2506752 | 2^14 · 3^2 · 17 | 24 | 88:1/2 | 1 | none |
| 2 | 2200 | -6635624 | 6637824 | 2^8 · 3^2 · 43 · 67 | 24 | 4:-1/2, 100:1/2 | 1 | none |
| 2 | 2200 | -199148648 | 199150848 | 2^8 · 3^2 · 13 · 61 · 109 | 24 | 148:1/2 | 1 | none |
| 2 | 2200 | 24591257752 | 24591255552 | 2^11 · 3^2 · 19 · 23 · 43 · 71 | 24 | 232:1/2 | 1 | none |
| 2 | -12392 | 20632 | 33024 | 2^8 · 3 · 43 | 4 | 40:-1/2, 360:1/2 | 4 | none |
| 2 | -12392 | -83048 | 70656 | 2^10 · 3 · 23 | 4 | 52:-1/2, 468:1/2 | 4 | none |
| 2 | -12392 | 614552 | 626944 | 2^8 · 31 · 79 | 4 | 8:1, 72:-1/2, 648:1/2 | 4 | none |
| 2 | -12392 | 2508952 | 2521344 | 2^8 · 3 · 7^2 · 67 | 4 | 88:-1/2, 792:1/2 | 4 | none |
| 2 | -12392 | -6635624 | 6623232 | 2^12 · 3 · 7^2 · 11 | 4 | 4:1/2, 36:-1/2, 100:-1/2, 900:1/2 | 4 | (900,1/2,2,15); (100,-1/2,2,5); (36,-1/2,2,3); (4,1/2,2,1) |
| 2 | -12392 | -199148648 | 199136256 | 2^10 · 3 · 11 · 71 · 83 | 4 | 148:-1/2, 1332:1/2 | 4 | none |
| 2 | -12392 | 24591257752 | 24591270144 | 2^8 · 3 · 7^2 · 19 · 163 · 211 | 4 | 232:-1/2, 2088:1/2 | 4 | none |
| 2 | 20632 | -83048 | 103680 | 2^8 · 3^4 · 5 | 40 | 52:1/2 | 1 | none |
| 2 | 20632 | 614552 | 593920 | 2^12 · 5 · 29 | 40 | 8:-1/2, 72:1/2 | 1 | none |
| 2 | 20632 | 2508952 | 2488320 | 2^11 · 3^5 · 5 | 40 | 88:1/2 | 1 | none |
| 2 | 20632 | -6635624 | 6656256 | 2^8 · 3^5 · 107 | 40 | 4:-1/2, 100:1/2 | 1 | none |
| 2 | 20632 | -199148648 | 199169280 | 2^8 · 3^4 · 5 · 17 · 113 | 40 | 148:1/2 | 1 | none |
| 2 | 20632 | 24591257752 | 24591237120 | 2^15 · 3^4 · 5 · 17 · 109 | 40 | 232:1/2 | 1 | none |
| 2 | -83048 | 614552 | 697600 | 2^8 · 5^2 · 109 | 52 | 8:-1/2, 72:1/2 | 1 | none |
| 2 | -83048 | 2508952 | 2592000 | 2^8 · 3^4 · 5^3 | 52 | 88:1/2 | 1 | none |
| 2 | -83048 | -6635624 | 6552576 | 2^10 · 3^4 · 79 | 52 | 4:-1/2, 100:1/2 | 1 | none |
| 2 | -83048 | -199148648 | 199065600 | 2^15 · 3^5 · 5^2 | 52 | 148:1/2 | 1 | none |
| 2 | -83048 | 24591257752 | 24591340800 | 2^8 · 3^4 · 5^2 · 13 · 41 · 89 | 52 | 232:1/2 | 1 | none |
| 2 | 614552 | 2508952 | 1894400 | 2^11 · 5^2 · 37 | 8 | 88:-3/2, 792:1/2 | 2 | none |
| 2 | 614552 | -6635624 | 7250176 | 2^8 · 127 · 223 | 8 | 4:3/2, 36:-1/2, 100:-3/2, 900:1/2 | 2 | none |
| 2 | 614552 | -199148648 | 199763200 | 2^8 · 5^2 · 7^4 · 13 | 8 | 148:-3/2, 1332:1/2 | 2 | none |
| 2 | 614552 | 24591257752 | 24590643200 | 2^12 · 5^2 · 23 · 53 · 197 | 8 | 232:-3/2, 2088:1/2 | 2 | none |
| 2 | 2508952 | -6635624 | 9144576 | 2^8 · 3^6 · 7^2 | 88 | 4:-1/2, 100:1/2 | 1 | none |
| 2 | 2508952 | -199148648 | 201657600 | 2^8 · 3^4 · 5^2 · 389 | 88 | 148:1/2 | 1 | none |
| 2 | 2508952 | 24591257752 | 24588748800 | 2^11 · 3^4 · 5^2 · 7^2 · 11^2 | 88 | 232:1/2 | 1 | none |
| 2 | -6635624 | -199148648 | 192513024 | 2^10 · 3^4 · 11 · 211 | 4 | 148:-3/2, 3700:1/2 | 4 | none |
| 2 | -6635624 | 24591257752 | 24597893376 | 2^8 · 3^4 · 7^2 · 43 · 563 | 4 | 232:-3/2, 5800:1/2 | 4 | none |
| 2 | -199148648 | 24591257752 | 24790406400 | 2^8 · 3^4 · 5^2 · 17 · 29 · 97 | 148 | 232:1/2 | 1 | none |
| 3 | -42 | -234 | 192 | 2^6 · 3 | 3 | 3:-1/2, 27:1/2 | 1 | (27,1/2,2,3); (3,-1/2,2,1) |
| 3 | -42 | -34 | 8 | 2^3 | 3 | 8:1 | 1 | none |
| 3 | -42 | 22 | 64 | 2^6 | 3 | 11:1 | 1 | none |
| 3 | -42 | 66 | 108 | 2^2 · 3^3 | 3 | 3:-1, 12:1 | 1 | (12,1,2,2); (3,-1,2,1) |
| 3 | -42 | -69 | 27 | 3^3 | 3 | 15:1/2 | 1 | none |
| 3 | -42 | 174 | 216 | 2^3 · 3^3 | 3 | 24:1/2 | 1 | none |
| 3 | -42 | 1416 | 1458 | 2 · 3^6 | 3 | 12:-1/2, 48:1/2 | 1 | (48,1/2,2,4); (12,-1/2,2,2) |
| 3 | -42 | -1770 | 1728 | 2^6 · 3^3 | 3 | 51:1/2 | 1 | none |
| 3 | -42 | 3333 | 3375 | 3^3 · 5^3 | 3 | 15:-1/2, 60:1/2 | 1 | none |
| 3 | -42 | -8682 | 8640 | 2^6 · 3^3 · 5 | 3 | 3:-1/2, 75:1/2 | 1 | (75,1/2,2,5); (3,-1/2,2,1) |
| 3 | -42 | -110634 | 110592 | 2^12 · 3^3 | 3 | 123:1/2 | 1 | none |
| 3 | -42 | -326634 | 326592 | 2^6 · 3^6 · 7 | 3 | 3:-1/2, 147:1/2 | 1 | (147,1/2,2,7); (3,-1/2,2,1) |
| 3 | -42 | -27000042 | 27000000 | 2^6 · 3^3 · 5^6 | 3 | 267:1/2 | 1 | none |
| 3 | -234 | -34 | 200 | 2^3 · 5^2 | 8 | 3:-1/2, 27:1/2 | 1 | none |
| 3 | -234 | 22 | 256 | 2^8 | 11 | 3:-1/2, 27:1/2 | 1 | none |
| 3 | -234 | 66 | 300 | 2^2 · 3 · 5^2 | 3 | 3:1/2, 12:-1/2, 27:-1/2, 108:1/2 | 3 | (108,1/2,2,6); (27,-1/2,2,3); (12,-1/2,2,2); (3,1/2,2,1) |
| 3 | -234 | -69 | 165 | 3 · 5 · 11 | 15 | 3:-1/2, 27:1/2 | 1 | none |
| 3 | -234 | 174 | 408 | 2^3 · 3 · 17 | 24 | 3:-1/2, 27:1/2 | 1 | none |
| 3 | -234 | 1416 | 1650 | 2 · 3 · 5^2 · 11 | 3 | 12:1/2, 48:-1/2, 108:-1/2, 432:1/2 | 6 | (432,1/2,2,12); (108,-1/2,2,6); (48,-1/2,2,4); (12,1/2,2,2) |
| 3 | -234 | -1770 | 1536 | 2^9 · 3 | 51 | 3:-1/2, 27:1/2 | 1 | none |
| 3 | -234 | 3333 | 3567 | 3 · 29 · 41 | 15 | 3:3/2, 12:-1/2, 27:-3/2, 108:1/2 | 1 | none |
| 3 | -234 | -8682 | 8448 | 2^8 · 3 · 11 | 3 | 3:1/2, 27:-1/2, 75:-1/2, 675:1/2 | 6 | (675,1/2,2,15); (27,-1/2,2,3); (75,-1/2,2,5); (3,1/2,2,1) |
| 3 | -234 | -110634 | 110400 | 2^6 · 3 · 5^2 · 23 | 123 | 3:-1/2, 27:1/2 | 1 | none |
| 3 | -234 | -326634 | 326400 | 2^8 · 3 · 5^2 · 17 | 3 | 3:1/2, 27:-1/2, 147:-1/2, 1323:1/2 | 6 | (1323,1/2,2,21); (27,-1/2,2,3); (147,-1/2,2,7); (3,1/2,2,1) |
| 3 | -234 | -27000042 | 26999808 | 2^10 · 3 · 11 · 17 · 47 | 267 | 3:-1/2, 27:1/2 | 1 | none |
| 3 | -34 | 22 | 56 | 2^3 · 7 | 8 | 11:1 | 1 | none |
| 3 | -34 | 66 | 100 | 2^2 · 5^2 | 8 | 3:-1, 12:1 | 1 | none |
| 3 | -34 | -69 | 35 | 5 · 7 | 8 | 15:1/2 | 1 | none |
| 3 | -34 | 174 | 208 | 2^4 · 13 | 8 | 24:1/2 | 1 | none |
| 3 | -34 | 1416 | 1450 | 2 · 5^2 · 29 | 8 | 12:-1/2, 48:1/2 | 1 | none |
| 3 | -34 | -1770 | 1736 | 2^3 · 7 · 31 | 8 | 51:1/2 | 1 | none |
| 3 | -34 | 3333 | 3367 | 7 · 13 · 37 | 8 | 15:-1/2, 60:1/2 | 1 | none |
| 3 | -34 | -8682 | 8648 | 2^3 · 23 · 47 | 8 | 3:-1/2, 75:1/2 | 1 | none |
| 3 | -34 | -110634 | 110600 | 2^3 · 5^2 · 7 · 79 | 8 | 123:1/2 | 1 | none |
| 3 | -34 | -326634 | 326600 | 2^3 · 5^2 · 23 · 71 | 8 | 3:-1/2, 147:1/2 | 1 | none |
| 3 | -34 | -27000042 | 27000008 | 2^3 · 7 · 31 · 103 · 151 | 8 | 267:1/2 | 1 | none |
| 3 | 22 | 66 | 44 | 2^2 · 11 | 11 | 3:-1, 12:1 | 1 | none |
| 3 | 22 | -69 | 91 | 7 · 13 | 11 | 15:1/2 | 1 | none |
| 3 | 22 | 174 | 152 | 2^3 · 19 | 11 | 24:1/2 | 1 | none |
| 3 | 22 | 1416 | 1394 | 2 · 17 · 41 | 11 | 12:-1/2, 48:1/2 | 1 | none |
| 3 | 22 | -1770 | 1792 | 2^8 · 7 | 11 | 51:1/2 | 1 | none |
| 3 | 22 | 3333 | 3311 | 7 · 11 · 43 | 11 | 15:-1/2, 60:1/2 | 1 | none |
| 3 | 22 | -8682 | 8704 | 2^9 · 17 | 11 | 3:-1/2, 75:1/2 | 1 | none |
| 3 | 22 | -110634 | 110656 | 2^6 · 7 · 13 · 19 | 11 | 123:1/2 | 1 | none |
| 3 | 22 | -326634 | 326656 | 2^10 · 11 · 29 | 11 | 3:-1/2, 147:1/2 | 1 | none |
| 3 | 22 | -27000042 | 27000064 | 2^8 · 7 · 13 · 19 · 61 | 11 | 267:1/2 | 1 | none |
| 3 | 66 | -69 | 135 | 3^3 · 5 | 3 | 15:1/2, 60:1/2 | 3 | none |
| 3 | 66 | 174 | 108 | 2^2 · 3^3 | 3 | 96:1/2 | 3 | none |
| 3 | 66 | 1416 | 1350 | 2 · 3^3 · 5^2 | 3 | 3:-1, 12:1, 48:-1/2, 192:1/2 | 3 | (192,1/2,2,8); (12,1,2,2); (48,-1/2,2,4); (3,-1,2,1) |
| 3 | 66 | -1770 | 1836 | 2^2 · 3^3 · 17 | 3 | 51:-1/2, 204:1/2 | 3 | none |
| 3 | 66 | 3333 | 3267 | 3^3 · 11^2 | 3 | 15:1/2, 60:-1/2, 240:1/2 | 3 | none |
| 3 | 66 | -8682 | 8748 | 2^2 · 3^7 | 3 | 3:1/2, 12:-1/2, 75:-1/2, 300:1/2 | 3 | (300,1/2,2,10); (75,-1/2,2,5); (12,-1/2,2,2); (3,1/2,2,1) |
| 3 | 66 | -110634 | 110700 | 2^2 · 3^3 · 5^2 · 41 | 3 | 123:-1/2, 492:1/2 | 3 | none |
| 3 | 66 | -326634 | 326700 | 2^2 · 3^3 · 5^2 · 11^2 | 3 | 3:1/2, 12:-1/2, 147:-1/2, 588:1/2 | 3 | (588,1/2,2,14); (147,-1/2,2,7); (12,-1/2,2,2); (3,1/2,2,1) |
| 3 | 66 | -27000042 | 27000108 | 2^2 · 3^3 · 53^2 · 89 | 3 | 267:-1/2, 1068:1/2 | 3 | none |
| 3 | -69 | 174 | 243 | 3^5 | 15 | 24:1/2 | 1 | none |
| 3 | -69 | 1416 | 1485 | 3^3 · 5 · 11 | 15 | 12:-1/2, 48:1/2 | 1 | none |
| 3 | -69 | -1770 | 1701 | 3^5 · 7 | 15 | 51:1/2 | 1 | none |
| 3 | -69 | 3333 | 3402 | 2 · 3^5 · 7 | 15 | 15:-1/2, 60:1/2 | 1 | (60,1/2,2,2); (15,-1/2,2,1) |
| 3 | -69 | -8682 | 8613 | 3^3 · 11 · 29 | 15 | 3:-1/2, 75:1/2 | 1 | none |
| 3 | -69 | -110634 | 110565 | 3^5 · 5 · 7 · 13 | 15 | 123:1/2 | 1 | none |
| 3 | -69 | -326634 | 326565 | 3^3 · 5 · 41 · 59 | 15 | 3:-1/2, 147:1/2 | 1 | none |
| 3 | -69 | -27000042 | 26999973 | 3^6 · 7 · 11 · 13 · 37 | 15 | 267:1/2 | 1 | none |
| 3 | 174 | 1416 | 1242 | 2 · 3^3 · 23 | 24 | 12:-1/2, 48:1/2 | 1 | none |
| 3 | 174 | -1770 | 1944 | 2^3 · 3^5 | 24 | 51:1/2 | 1 | none |
| 3 | 174 | 3333 | 3159 | 3^5 · 13 | 24 | 15:-1/2, 60:1/2 | 1 | none |
| 3 | 174 | -8682 | 8856 | 2^3 · 3^3 · 41 | 24 | 3:-1/2, 75:1/2 | 1 | none |
| 3 | 174 | -110634 | 110808 | 2^3 · 3^6 · 19 | 24 | 123:1/2 | 1 | none |
| 3 | 174 | -326634 | 326808 | 2^3 · 3^3 · 17 · 89 | 24 | 3:-1/2, 147:1/2 | 1 | none |
| 3 | 174 | -27000042 | 27000216 | 2^3 · 3^5 · 17 · 19 · 43 | 24 | 267:1/2 | 1 | none |
| 3 | 1416 | -1770 | 3186 | 2 · 3^3 · 59 | 3 | 204:-1/2, 816:1/2 | 6 | none |
| 3 | 1416 | 3333 | 1917 | 3^3 · 71 | 3 | 15:1, 240:-1/2, 960:1/2 | 6 | none |
| 3 | 1416 | -8682 | 10098 | 2 · 3^3 · 11 · 17 | 3 | 12:1/2, 48:-1/2, 300:-1/2, 1200:1/2 | 6 | (1200,1/2,2,20); (300,-1/2,2,10); (48,-1/2,2,4); (12,1/2,2,2) |
| 3 | 1416 | -110634 | 112050 | 2 · 3^3 · 5^2 · 83 | 3 | 492:-1/2, 1968:1/2 | 6 | none |
| 3 | 1416 | -326634 | 328050 | 2 · 3^8 · 5^2 | 3 | 12:1/2, 48:-1/2, 588:-1/2, 2352:1/2 | 6 | (2352,1/2,2,28); (588,-1/2,2,14); (48,-1/2,2,4); (12,1/2,2,2) |
| 3 | 1416 | -27000042 | 27001458 | 2 · 3^3 · 11 · 131 · 347 | 3 | 1068:-1/2, 4272:1/2 | 6 | none |
| 3 | -1770 | 3333 | 5103 | 3^6 · 7 | 51 | 15:-1/2, 60:1/2 | 1 | none |
| 3 | -1770 | -8682 | 6912 | 2^8 · 3^3 | 51 | 3:-1/2, 75:1/2 | 1 | none |
| 3 | -1770 | -110634 | 108864 | 2^6 · 3^5 · 7 | 51 | 123:1/2 | 1 | none |
| 3 | -1770 | -326634 | 324864 | 2^8 · 3^3 · 47 | 51 | 3:-1/2, 147:1/2 | 1 | none |
| 3 | -1770 | -27000042 | 26998272 | 2^9 · 3^5 · 7 · 31 | 51 | 267:1/2 | 1 | none |
| 3 | 3333 | -8682 | 12015 | 3^3 · 5 · 89 | 15 | 3:3/2, 12:-1/2, 75:-3/2, 300:1/2 | 1 | none |
| 3 | 3333 | -110634 | 113967 | 3^5 · 7 · 67 | 15 | 123:-3/2, 492:1/2 | 1 | none |
| 3 | 3333 | -326634 | 329967 | 3^3 · 11^2 · 101 | 15 | 3:3/2, 12:-1/2, 147:-3/2, 588:1/2 | 1 | none |
| 3 | 3333 | -27000042 | 27003375 | 3^5 · 5^3 · 7 · 127 | 15 | 267:-3/2, 1068:1/2 | 1 | none |
| 3 | -8682 | -110634 | 101952 | 2^6 · 3^3 · 59 | 3 | 123:-1/2, 3075:1/2 | 6 | none |
| 3 | -8682 | -326634 | 317952 | 2^9 · 3^3 · 23 | 3 | 3:1/2, 75:-1/2, 147:-1/2, 3675:1/2 | 6 | (3675,1/2,2,35); (147,-1/2,2,7); (75,-1/2,2,5); (3,1/2,2,1) |
| 3 | -8682 | -27000042 | 26991360 | 2^8 · 3^3 · 5 · 11 · 71 | 3 | 267:-1/2, 6675:1/2 | 6 | none |
| 3 | -110634 | -326634 | 216000 | 2^6 · 3^3 · 5^3 | 123 | 3:-1/2, 147:1/2 | 1 | none |
| 3 | -110634 | -27000042 | 26889408 | 2^6 · 3^5 · 7 · 13 · 19 | 123 | 267:1/2 | 1 | none |
| 3 | -326634 | -27000042 | 26673408 | 2^8 · 3^3 · 17 · 227 | 3 | 267:-3/2, 13083:1/2 | 6 | none |
| 5 | -16 | -12 | 4 | 2^2 | 4 | 11:1 | 1 | none |
| 5 | -16 | 2 | 18 | 2 · 3^2 | 4 | 4:-1, 16:1 | 1 | (16,1,1,2); (4,-1,1,1) |
| 5 | -16 | 20 | 36 | 2^2 · 3^2 | 4 | 19:1 | 1 | none |
| 5 | -16 | -19 | 3 | 3 | 4 | 15:1/2 | 1 | none |
| 5 | -16 | -44 | 28 | 2^2 · 7 | 4 | 35:1/2 | 1 | none |
| 5 | -16 | 56 | 72 | 2^3 · 3^2 | 4 | 40:1/2 | 1 | none |
| 5 | -16 | 131 | 147 | 3 · 7^2 | 4 | 15:-1/2, 60:1/2 | 1 | none |
| 5 | -16 | -844 | 828 | 2^2 · 3^2 · 23 | 4 | 115:1/2 | 1 | none |
| 5 | -16 | -15244 | 15228 | 2^2 · 3^4 · 47 | 4 | 235:1/2 | 1 | none |
| 5 | -12 | 2 | 14 | 2 · 7 | 11 | 4:-1, 16:1 | 1 | none |
| 5 | -12 | 20 | 32 | 2^5 | 11 | 19:1 | 1 | none |
| 5 | -12 | -19 | 7 | 7 | 11 | 15:1/2 | 1 | none |
| 5 | -12 | -44 | 32 | 2^5 | 11 | 35:1/2 | 1 | none |
| 5 | -12 | 56 | 68 | 2^2 · 17 | 11 | 40:1/2 | 1 | none |
| 5 | -12 | 131 | 143 | 11 · 13 | 11 | 15:-1/2, 60:1/2 | 1 | none |
| 5 | -12 | -844 | 832 | 2^6 · 13 | 11 | 115:1/2 | 1 | none |
| 5 | -12 | -15244 | 15232 | 2^7 · 7 · 17 | 11 | 235:1/2 | 1 | none |
| 5 | 2 | 20 | 18 | 2 · 3^2 | 4 | 19:-2, 76:1 | 2 | none |
| 5 | 2 | -19 | 21 | 3 · 7 | 4 | 60:1/2 | 2 | none |
| 5 | 2 | -44 | 46 | 2 · 23 | 4 | 35:-1, 140:1/2 | 2 | none |
| 5 | 2 | 56 | 54 | 2 · 3^3 | 4 | 40:-1/2, 160:1/2 | 2 | none |
| 5 | 2 | 131 | 129 | 3 · 43 | 4 | 15:1, 60:-1, 240:1/2 | 2 | none |
| 5 | 2 | -844 | 846 | 2 · 3^2 · 47 | 4 | 115:-1, 460:1/2 | 2 | none |
| 5 | 2 | -15244 | 15246 | 2 · 3^2 · 7 · 11^2 | 4 | 235:-1, 940:1/2 | 2 | none |
| 5 | 20 | -19 | 39 | 3 · 13 | 19 | 15:1/2 | 1 | none |
| 5 | 20 | -44 | 64 | 2^6 | 19 | 35:1/2 | 1 | none |
| 5 | 20 | 56 | 36 | 2^2 · 3^2 | 19 | 40:1/2 | 1 | none |
| 5 | 20 | 131 | 111 | 3 · 37 | 19 | 15:-1/2, 60:1/2 | 1 | none |
| 5 | 20 | -844 | 864 | 2^5 · 3^3 | 19 | 115:1/2 | 1 | none |
| 5 | 20 | -15244 | 15264 | 2^5 · 3^2 · 53 | 19 | 235:1/2 | 1 | none |
| 5 | -19 | -44 | 25 | 5^2 | 15 | 35:1/2 | 1 | none |
| 5 | -19 | 56 | 75 | 3 · 5^2 | 15 | 40:1/2 | 1 | none |
| 5 | -19 | 131 | 150 | 2 · 3 · 5^2 | 15 | 15:-1/2, 60:1/2 | 1 | (60,1/2,2,2); (15,-1/2,2,1) |
| 5 | -19 | -844 | 825 | 3 · 5^2 · 11 | 15 | 115:1/2 | 1 | none |
| 5 | -19 | -15244 | 15225 | 3 · 5^2 · 7 · 29 | 15 | 235:1/2 | 1 | none |
| 5 | -44 | 56 | 100 | 2^2 · 5^2 | 35 | 40:1/2 | 1 | none |
| 5 | -44 | 131 | 175 | 5^2 · 7 | 35 | 15:-1/2, 60:1/2 | 1 | none |
| 5 | -44 | -844 | 800 | 2^5 · 5^2 | 35 | 115:1/2 | 1 | none |
| 5 | -44 | -15244 | 15200 | 2^5 · 5^2 · 19 | 35 | 235:1/2 | 1 | none |
| 5 | 56 | 131 | 75 | 3 · 5^2 | 40 | 15:-1/2, 60:1/2 | 1 | none |
| 5 | 56 | -844 | 900 | 2^2 · 3^2 · 5^2 | 40 | 115:1/2 | 1 | none |
| 5 | 56 | -15244 | 15300 | 2^2 · 3^2 · 5^2 · 17 | 40 | 235:1/2 | 1 | none |
| 5 | 131 | -844 | 975 | 3 · 5^2 · 13 | 15 | 115:-3/2, 460:1/2 | 1 | none |
| 5 | 131 | -15244 | 15375 | 3 · 5^3 · 41 | 15 | 235:-3/2, 940:1/2 | 1 | none |
| 5 | -844 | -15244 | 14400 | 2^6 · 3^2 · 5^2 | 115 | 235:1/2 | 1 | none |
| 7 | -9 | -10 | 1 | 1 | 3 | 7:1 | 1 | none |
| 7 | -9 | -7 | 2 | 2 | 3 | 3:-1, 12:1 | 1 | (12,1,1,2); (3,-1,1,1) |
| 7 | -9 | -1 | 8 | 2^3 | 3 | 19:1 | 1 | none |
| 7 | -9 | 15 | 24 | 2^3 · 3 | 3 | 3:-1, 27:1 | 1 | (27,1,1,3); (3,-1,1,1) |
| 7 | -9 | 18 | 27 | 3^3 | 3 | 7:-1, 28:1 | 1 | none |
| 7 | -9 | -17 | 8 | 2^3 | 3 | 35:1/2 | 1 | none |
| 7 | -9 | -73 | 64 | 2^6 | 3 | 91:1/2 | 1 | none |
| 7 | -9 | 116 | 125 | 5^3 | 3 | 28:-1/2, 112:1/2 | 1 | none |
| 7 | -9 | -10657 | 10648 | 2^3 · 11^3 | 3 | 427:1/2 | 1 | none |
| 7 | -10 | -7 | 3 | 3 | 7 | 3:-1, 12:1 | 1 | none |
| 7 | -10 | -1 | 9 | 3^2 | 7 | 19:1 | 1 | none |
| 7 | -10 | 15 | 25 | 5^2 | 7 | 3:-1, 27:1 | 1 | none |
| 7 | -10 | 18 | 28 | 2^2 · 7 | 7 | 7:-1, 28:1 | 1 | (28,1,2,2); (7,-1,2,1) |
| 7 | -10 | -17 | 7 | 7 | 7 | 35:1/2 | 1 | none |
| 7 | -10 | -73 | 63 | 3^2 · 7 | 7 | 91:1/2 | 1 | none |
| 7 | -10 | 116 | 126 | 2 · 3^2 · 7 | 7 | 28:-1/2, 112:1/2 | 1 | (112,1/2,2,4); (28,-1/2,2,2) |
| 7 | -10 | -10657 | 10647 | 3^2 · 7 · 13^2 | 7 | 427:1/2 | 1 | none |
| 7 | -7 | -1 | 6 | 2 · 3 | 3 | 19:-1, 76:1 | 3 | none |
| 7 | -7 | 15 | 22 | 2 · 11 | 3 | 3:1, 12:-1, 27:-1, 108:1 | 3 | (108,1,1,6); (27,-1,1,3); (12,-1,1,2); (3,1,1,1) |
| 7 | -7 | 18 | 25 | 5^2 | 3 | 7:1, 28:-1, 112:1 | 3 | none |
| 7 | -7 | -17 | 10 | 2 · 5 | 3 | 35:-1/2, 140:1/2 | 3 | none |
| 7 | -7 | -73 | 66 | 2 · 3 · 11 | 3 | 91:-1/2, 364:1/2 | 3 | none |
| 7 | -7 | 116 | 123 | 3 · 41 | 3 | 7:-1, 28:1, 112:-1/2, 448:1/2 | 3 | none |
| 7 | -7 | -10657 | 10650 | 2 · 3 · 5^2 · 71 | 3 | 427:-1/2, 1708:1/2 | 3 | none |
| 7 | -1 | 15 | 16 | 2^4 | 19 | 3:-1, 27:1 | 1 | none |
| 7 | -1 | 18 | 19 | 19 | 19 | 7:-1, 28:1 | 1 | none |
| 7 | -1 | -17 | 16 | 2^4 | 19 | 35:1/2 | 1 | none |
| 7 | -1 | -73 | 72 | 2^3 · 3^2 | 19 | 91:1/2 | 1 | none |
| 7 | -1 | 116 | 117 | 3^2 · 13 | 19 | 28:-1/2, 112:1/2 | 1 | none |
| 7 | -1 | -10657 | 10656 | 2^5 · 3^2 · 37 | 19 | 427:1/2 | 1 | none |
| 7 | 15 | 18 | 3 | 3 | 3 | 7:2, 28:-2, 63:-1, 252:1 | 3 | none |
| 7 | 15 | -17 | 32 | 2^5 | 3 | 315:1/2 | 3 | none |
| 7 | 15 | -73 | 88 | 2^3 · 11 | 3 | 91:-1, 819:1/2 | 3 | none |
| 7 | 15 | 116 | 101 | 101 | 3 | 28:1, 112:-1, 252:-1/2, 1008:1/2 | 3 | none |
| 7 | 15 | -10657 | 10672 | 2^4 · 23 · 29 | 3 | 427:-1, 3843:1/2 | 3 | none |
| 7 | 18 | -17 | 35 | 5 · 7 | 7 | 35:-3/2, 140:1/2 | 1 | none |
| 7 | 18 | -73 | 91 | 7 · 13 | 7 | 91:-3/2, 364:1/2 | 1 | none |
| 7 | 18 | 116 | 98 | 2 · 7^2 | 7 | 7:-1, 28:2, 112:-3/2, 448:1/2 | 1 | (448,1/2,2,8); (28,2,2,2); (112,-3/2,2,4); (7,-1,2,1) |
| 7 | 18 | -10657 | 10675 | 5^2 · 7 · 61 | 7 | 427:-3/2, 1708:1/2 | 1 | none |
| 7 | -17 | -73 | 56 | 2^3 · 7 | 35 | 91:1/2 | 1 | none |
| 7 | -17 | 116 | 133 | 7 · 19 | 35 | 28:-1/2, 112:1/2 | 1 | none |
| 7 | -17 | -10657 | 10640 | 2^4 · 5 · 7 · 19 | 35 | 427:1/2 | 1 | none |
| 7 | -73 | 116 | 189 | 3^3 · 7 | 91 | 28:-1/2, 112:1/2 | 1 | none |
| 7 | -73 | -10657 | 10584 | 2^3 · 3^3 · 7^2 | 91 | 427:1/2 | 1 | none |
| 7 | 116 | -10657 | 10773 | 3^4 · 7 · 19 | 7 | 427:2, 1708:-3/2, 6832:1/2 | 2 | none |
| 11 | -5 | -4 | 1 | 1 | 7 | 8:1 | 1 | none |
| 11 | -5 | -6 | 1 | 1 | 7 | 11:1 | 1 | none |
| 11 | -5 | -2 | 3 | 3 | 7 | 19:1 | 1 | none |
| 11 | -5 | 1 | 6 | 2 · 3 | 7 | 7:-1, 28:1 | 1 | (28,1,1,2); (7,-1,1,1) |
| 11 | -5 | 10 | 15 | 3 · 5 | 7 | 43:1 | 1 | none |
| 11 | -5 | 16 | 21 | 3 · 7 | 7 | 88:1/2 | 1 | none |
| 11 | -5 | -18 | 13 | 13 | 7 | 11:-1/2, 99:1/2 | 1 | none |
| 11 | -5 | -50 | 45 | 3^2 · 5 | 7 | 187:1/2 | 1 | none |
| 11 | -4 | -6 | 2 | 2 | 8 | 11:1 | 1 | none |
| 11 | -4 | -2 | 2 | 2 | 8 | 19:1 | 1 | none |
| 11 | -4 | 1 | 5 | 5 | 8 | 7:-1, 28:1 | 1 | none |
| 11 | -4 | 10 | 14 | 2 · 7 | 8 | 43:1 | 1 | none |
| 11 | -4 | 16 | 20 | 2^2 · 5 | 8 | 88:1/2 | 1 | none |
| 11 | -4 | -18 | 14 | 2 · 7 | 8 | 11:-1/2, 99:1/2 | 1 | none |
| 11 | -4 | -50 | 46 | 2 · 23 | 8 | 187:1/2 | 1 | none |
| 11 | -6 | -2 | 4 | 2^2 | 11 | 19:1 | 1 | none |
| 11 | -6 | 1 | 7 | 7 | 11 | 7:-1, 28:1 | 1 | none |
| 11 | -6 | 10 | 16 | 2^4 | 11 | 43:1 | 1 | none |
| 11 | -6 | 16 | 22 | 2 · 11 | 11 | 88:1/2 | 1 | none |
| 11 | -6 | -18 | 12 | 2^2 · 3 | 11 | 11:-1/2, 99:1/2 | 1 | (99,1/2,2,3); (11,-1/2,2,1) |
| 11 | -6 | -50 | 44 | 2^2 · 11 | 11 | 187:1/2 | 1 | none |
| 11 | -2 | 1 | 3 | 3 | 19 | 7:-1, 28:1 | 1 | none |
| 11 | -2 | 10 | 12 | 2^2 · 3 | 19 | 43:1 | 1 | none |
| 11 | -2 | 16 | 18 | 2 · 3^2 | 19 | 88:1/2 | 1 | none |
| 11 | -2 | -18 | 16 | 2^4 | 19 | 11:-1/2, 99:1/2 | 1 | none |
| 11 | -2 | -50 | 48 | 2^4 · 3 | 19 | 187:1/2 | 1 | none |
| 11 | 1 | 10 | 9 | 3^2 | 7 | 43:-3, 172:1 | 1 | none |
| 11 | 1 | 16 | 15 | 3 · 5 | 7 | 88:-1, 352:1/2 | 1 | none |
| 11 | 1 | -18 | 19 | 19 | 7 | 11:3/2, 44:-1/2, 99:-3/2, 396:1/2 | 1 | none |
| 11 | 1 | -50 | 51 | 3 · 17 | 7 | 187:-3/2, 748:1/2 | 1 | none |
| 11 | 10 | 16 | 6 | 2 · 3 | 43 | 88:1/2 | 1 | none |
| 11 | 10 | -18 | 28 | 2^2 · 7 | 43 | 11:-1/2, 99:1/2 | 1 | none |
| 11 | 10 | -50 | 60 | 2^2 · 3 · 5 | 43 | 187:1/2 | 1 | none |
| 11 | 16 | -18 | 34 | 2 · 17 | 88 | 11:-1/2, 99:1/2 | 1 | none |
| 11 | 16 | -50 | 66 | 2 · 3 · 11 | 88 | 187:1/2 | 1 | none |
| 11 | -18 | -50 | 32 | 2^5 | 11 | 187:-3/2, 1683:1/2 | 2 | none |
| 13 | -3 | -4 | 1 | 1 | 3 | 4:2 | 1 | none |
| 13 | -3 | -5 | 2 | 2 | 3 | 3:-1, 12:1 | 1 | (12,1,1,2); (3,-1,1,1) |
| 13 | -3 | -2 | 1 | 1 | 3 | 4:-1, 16:1 | 1 | none |
| 13 | -3 | 0 | 3 | 3 | 3 | 3:-1, 27:1 | 1 | (27,1,1,3); (3,-1,1,1) |
| 13 | -3 | 5 | 8 | 2^3 | 3 | 43:1 | 1 | none |
| 13 | -3 | -11 | 8 | 2^3 | 3 | 91:1/2 | 1 | none |
| 13 | -3 | -128 | 125 | 5^3 | 3 | 403:1/2 | 1 | none |
| 13 | -4 | -5 | 1 | 1 | 4 | 3:-1, 12:1 | 1 | none |
| 13 | -4 | -2 | 2 | 2 | 4 | 4:-1, 16:1 | 1 | (16,1,1,2); (4,-1,1,1) |
| 13 | -4 | 0 | 4 | 2^2 | 4 | 3:-1, 27:1 | 1 | none |
| 13 | -4 | 5 | 9 | 3^2 | 4 | 43:1 | 1 | none |
| 13 | -4 | -11 | 7 | 7 | 4 | 91:1/2 | 1 | none |
| 13 | -4 | -128 | 124 | 2^2 · 31 | 4 | 403:1/2 | 1 | none |
| 13 | -5 | -2 | 3 | 3 | 3 | 4:2, 16:-1, 64:1 | 3 | none |
| 13 | -5 | 0 | 5 | 5 | 3 | 3:1, 12:-1, 27:-1, 108:1 | 3 | (108,1,1,6); (27,-1,1,3); (12,-1,1,2); (3,1,1,1) |
| 13 | -5 | 5 | 10 | 2 · 5 | 3 | 43:-1, 172:1 | 3 | none |
| 13 | -5 | -11 | 6 | 2 · 3 | 3 | 91:-1/2, 364:1/2 | 3 | none |
| 13 | -5 | -128 | 123 | 3 · 41 | 3 | 403:-1/2, 1612:1/2 | 3 | none |
| 13 | -2 | 0 | 2 | 2 | 4 | 3:2, 12:-1, 27:-2, 108:1 | 2 | none |
| 13 | -2 | 5 | 7 | 7 | 4 | 43:-2, 172:1 | 2 | none |
| 13 | -2 | -11 | 9 | 3^2 | 4 | 91:-1, 364:1/2 | 2 | none |
| 13 | -2 | -128 | 126 | 2 · 3^2 · 7 | 4 | 403:-1, 1612:1/2 | 2 | none |
| 13 | 0 | 5 | 5 | 5 | 3 | 43:-2, 387:1 | 3 | none |
| 13 | 0 | -11 | 11 | 11 | 3 | 91:-1, 819:1/2 | 3 | none |
| 13 | 0 | -128 | 128 | 2^7 | 3 | 403:-1, 3627:1/2 | 3 | none |
| 13 | 5 | -11 | 16 | 2^4 | 43 | 91:1/2 | 1 | none |
| 13 | 5 | -128 | 133 | 7 · 19 | 43 | 403:1/2 | 1 | none |
| 13 | -11 | -128 | 117 | 3^2 · 13 | 91 | 403:1/2 | 1 | none |
| 17 | -2 | -3 | 1 | 1 | 4 | 8:1 | 1 | none |
| 17 | -2 | -4 | 2 | 2 | 4 | 4:-1, 16:1 | 1 | (16,1,1,2); (4,-1,1,1) |
| 17 | -2 | -1 | 1 | 1 | 4 | 19:1 | 1 | none |
| 17 | -2 | 2 | 4 | 2^2 | 4 | 43:1 | 1 | none |
| 17 | -2 | 7 | 9 | 3^2 | 4 | 67:1 | 1 | none |
| 17 | -2 | -5 | 3 | 3 | 4 | 51:1/2 | 1 | none |
| 17 | -2 | -13 | 11 | 11 | 4 | 187:1/2 | 1 | none |
| 17 | -3 | -4 | 1 | 1 | 8 | 4:-1, 16:1 | 1 | none |
| 17 | -3 | -1 | 2 | 2 | 8 | 19:1 | 1 | none |
| 17 | -3 | 2 | 5 | 5 | 8 | 43:1 | 1 | none |
| 17 | -3 | 7 | 10 | 2 · 5 | 8 | 67:1 | 1 | none |
| 17 | -3 | -5 | 2 | 2 | 8 | 51:1/2 | 1 | none |
| 17 | -3 | -13 | 10 | 2 · 5 | 8 | 187:1/2 | 1 | none |
| 17 | -4 | -1 | 3 | 3 | 4 | 19:-2, 76:1 | 2 | none |
| 17 | -4 | 2 | 6 | 2 · 3 | 4 | 43:-2, 172:1 | 2 | none |
| 17 | -4 | 7 | 11 | 11 | 4 | 67:-2, 268:1 | 2 | none |
| 17 | -4 | -5 | 1 | 1 | 4 | 51:-1, 204:1/2 | 2 | none |
| 17 | -4 | -13 | 9 | 3^2 | 4 | 187:-1, 748:1/2 | 2 | none |
| 17 | -1 | 2 | 3 | 3 | 19 | 43:1 | 1 | none |
| 17 | -1 | 7 | 8 | 2^3 | 19 | 67:1 | 1 | none |
| 17 | -1 | -5 | 4 | 2^2 | 19 | 51:1/2 | 1 | none |
| 17 | -1 | -13 | 12 | 2^2 · 3 | 19 | 187:1/2 | 1 | none |
| 17 | 2 | 7 | 5 | 5 | 43 | 67:1 | 1 | none |
| 17 | 2 | -5 | 7 | 7 | 43 | 51:1/2 | 1 | none |
| 17 | 2 | -13 | 15 | 3 · 5 | 43 | 187:1/2 | 1 | none |
| 17 | 7 | -5 | 12 | 2^2 · 3 | 67 | 51:1/2 | 1 | none |
| 17 | 7 | -13 | 20 | 2^2 · 5 | 67 | 187:1/2 | 1 | none |
| 17 | -5 | -13 | 8 | 2^3 | 51 | 187:1/2 | 1 | none |
| 19 | -3 | -2 | 1 | 1 | 3 | 8:1 | 1 | none |
| 19 | -3 | -1 | 2 | 2 | 3 | 3:-1, 12:1 | 1 | (12,1,1,2); (3,-1,1,1) |
| 19 | -3 | -4 | 1 | 1 | 3 | 19:1 | 1 | none |
| 19 | -3 | 0 | 3 | 3 | 3 | 3:-1, 27:1 | 1 | (27,1,1,3); (3,-1,1,1) |
| 19 | -3 | 5 | 8 | 2^3 | 3 | 67:1 | 1 | none |
| 19 | -2 | -1 | 1 | 1 | 8 | 3:-1, 12:1 | 1 | none |
| 19 | -2 | -4 | 2 | 2 | 8 | 19:1 | 1 | none |
| 19 | -2 | 0 | 2 | 2 | 8 | 3:-1, 27:1 | 1 | none |
| 19 | -2 | 5 | 7 | 7 | 8 | 67:1 | 1 | none |
| 19 | -1 | -4 | 3 | 3 | 3 | 19:-1, 76:1 | 3 | none |
| 19 | -1 | 0 | 1 | 1 | 3 | 3:1, 12:-1, 27:-1, 108:1 | 3 | (108,1,1,6); (27,-1,1,3); (12,-1,1,2); (3,1,1,1) |
| 19 | -1 | 5 | 6 | 2 · 3 | 3 | 67:-1, 268:1 | 3 | none |
| 19 | -4 | 0 | 4 | 2^2 | 19 | 3:-1, 27:1 | 1 | none |
| 19 | -4 | 5 | 9 | 3^2 | 19 | 67:1 | 1 | none |
| 19 | 0 | 5 | 5 | 5 | 3 | 67:-2, 603:1 | 3 | none |
| 23 | -2 | -1 | 1 | 1 | 7 | 11:1 | 1 | none |
| 23 | -2 | -3 | 1 | 1 | 7 | 19:1 | 1 | none |
| 23 | -2 | 0 | 2 | 2 | 7 | 7:-1, 28:1 | 1 | (28,1,1,2); (7,-1,1,1) |
| 23 | -2 | 1 | 3 | 3 | 7 | 43:1 | 1 | none |
| 23 | -2 | 3 | 5 | 5 | 7 | 67:1 | 1 | none |
| 23 | -2 | -5 | 3 | 3 | 7 | 115:1/2 | 1 | none |
| 23 | -1 | -3 | 2 | 2 | 11 | 19:1 | 1 | none |
| 23 | -1 | 0 | 1 | 1 | 11 | 7:-1, 28:1 | 1 | none |
| 23 | -1 | 1 | 2 | 2 | 11 | 43:1 | 1 | none |
| 23 | -1 | 3 | 4 | 2^2 | 11 | 67:1 | 1 | none |
| 23 | -1 | -5 | 4 | 2^2 | 11 | 115:1/2 | 1 | none |
| 23 | -3 | 0 | 3 | 3 | 19 | 7:-1, 28:1 | 1 | none |
| 23 | -3 | 1 | 4 | 2^2 | 19 | 43:1 | 1 | none |
| 23 | -3 | 3 | 6 | 2 · 3 | 19 | 67:1 | 1 | none |
| 23 | -3 | -5 | 2 | 2 | 19 | 115:1/2 | 1 | none |
| 23 | 0 | 1 | 1 | 1 | 7 | 43:-3, 172:1 | 1 | none |
| 23 | 0 | 3 | 3 | 3 | 7 | 67:-3, 268:1 | 1 | none |
| 23 | 0 | -5 | 5 | 5 | 7 | 115:-3/2, 460:1/2 | 1 | none |
| 23 | 1 | 3 | 2 | 2 | 43 | 67:1 | 1 | none |
| 23 | 1 | -5 | 6 | 2 · 3 | 43 | 115:1/2 | 1 | none |
| 23 | 3 | -5 | 8 | 2^3 | 67 | 115:1/2 | 1 | none |
| 29 | -2 | -1 | 1 | 1 | 4 | 7:1 | 1 | none |
| 29 | -2 | 0 | 2 | 2 | 4 | 4:-1, 16:1 | 1 | (16,1,1,2); (4,-1,1,1) |
| 29 | -2 | -3 | 1 | 1 | 4 | 7:-1, 28:1 | 1 | none |
| 29 | -2 | 2 | 4 | 2^2 | 4 | 67:1 | 1 | none |
| 29 | -2 | 6 | 8 | 2^3 | 4 | 232:1/2 | 1 | none |
| 29 | -1 | 0 | 1 | 1 | 7 | 4:-1, 16:1 | 1 | none |
| 29 | -1 | -3 | 2 | 2 | 7 | 7:-1, 28:1 | 1 | (28,1,1,2); (7,-1,1,1) |
| 29 | -1 | 2 | 3 | 3 | 7 | 67:1 | 1 | none |
| 29 | -1 | 6 | 7 | 7 | 7 | 232:1/2 | 1 | none |
| 29 | 0 | -3 | 3 | 3 | 4 | 7:2, 28:-2, 112:1 | 2 | none |
| 29 | 0 | 2 | 2 | 2 | 4 | 67:-2, 268:1 | 2 | none |
| 29 | 0 | 6 | 6 | 2 · 3 | 4 | 232:-1/2, 928:1/2 | 2 | none |
| 29 | -3 | 2 | 5 | 5 | 7 | 67:-3, 268:1 | 1 | none |
| 29 | -3 | 6 | 9 | 3^2 | 7 | 232:-1, 928:1/2 | 1 | none |
| 29 | 2 | 6 | 4 | 2^2 | 67 | 232:1/2 | 1 | none |
| 31 | 0 | -1 | 1 | 1 | 3 | 11:1 | 1 | none |
| 31 | 0 | -2 | 2 | 2 | 3 | 3:-1, 12:1 | 1 | (12,1,1,2); (3,-1,1,1) |
| 31 | 0 | -3 | 3 | 3 | 3 | 3:-1, 27:1 | 1 | (27,1,1,3); (3,-1,1,1) |
| 31 | 0 | 1 | 1 | 1 | 3 | 43:1 | 1 | none |
| 31 | 0 | -8 | 8 | 2^3 | 3 | 403:1/2 | 1 | none |
| 31 | -1 | -2 | 1 | 1 | 11 | 3:-1, 12:1 | 1 | none |
| 31 | -1 | -3 | 2 | 2 | 11 | 3:-1, 27:1 | 1 | none |
| 31 | -1 | 1 | 2 | 2 | 11 | 43:1 | 1 | none |
| 31 | -1 | -8 | 7 | 7 | 11 | 403:1/2 | 1 | none |
| 31 | -2 | -3 | 1 | 1 | 3 | 3:1, 12:-1, 27:-1, 108:1 | 3 | (108,1,1,6); (27,-1,1,3); (12,-1,1,2); (3,1,1,1) |
| 31 | -2 | 1 | 3 | 3 | 3 | 43:-1, 172:1 | 3 | none |
| 31 | -2 | -8 | 6 | 2 · 3 | 3 | 403:-1/2, 1612:1/2 | 3 | none |
| 31 | -3 | 1 | 4 | 2^2 | 3 | 43:-2, 387:1 | 3 | none |
| 31 | -3 | -8 | 5 | 5 | 3 | 403:-1, 3627:1/2 | 3 | none |
| 31 | 1 | -8 | 9 | 3^2 | 43 | 403:1/2 | 1 | none |
| 41 | 0 | -1 | 1 | 1 | 4 | 8:1 | 1 | none |
| 41 | 0 | -2 | 2 | 2 | 4 | 4:-1, 16:1 | 1 | (16,1,1,2); (4,-1,1,1) |
| 41 | 0 | 1 | 1 | 1 | 4 | 43:1 | 1 | none |
| 41 | 0 | 4 | 4 | 2^2 | 4 | 163:1 | 1 | none |
| 41 | 0 | -3 | 3 | 3 | 4 | 123:1/2 | 1 | none |
| 41 | -1 | -2 | 1 | 1 | 8 | 4:-1, 16:1 | 1 | none |
| 41 | -1 | 1 | 2 | 2 | 8 | 43:1 | 1 | none |
| 41 | -1 | 4 | 5 | 5 | 8 | 163:1 | 1 | none |
| 41 | -1 | -3 | 2 | 2 | 8 | 123:1/2 | 1 | none |
| 41 | -2 | 1 | 3 | 3 | 4 | 43:-2, 172:1 | 2 | none |
| 41 | -2 | 4 | 6 | 2 · 3 | 4 | 163:-2, 652:1 | 2 | none |
| 41 | -2 | -3 | 1 | 1 | 4 | 123:-1, 492:1/2 | 2 | none |
| 41 | 1 | 4 | 3 | 3 | 43 | 163:1 | 1 | none |
| 41 | 1 | -3 | 4 | 2^2 | 43 | 123:1/2 | 1 | none |
| 41 | 4 | -3 | 7 | 7 | 163 | 123:1/2 | 1 | none |
| 47 | -1 | 0 | 1 | 1 | 11 | 19:1 | 1 | none |
| 47 | -1 | -2 | 1 | 1 | 11 | 43:1 | 1 | none |
| 47 | -1 | 1 | 2 | 2 | 11 | 67:1 | 1 | none |
| 47 | -1 | 3 | 4 | 2^2 | 11 | 163:1 | 1 | none |
| 47 | -1 | -3 | 2 | 2 | 11 | 235:1/2 | 1 | none |
| 47 | 0 | -2 | 2 | 2 | 19 | 43:1 | 1 | none |
| 47 | 0 | 1 | 1 | 1 | 19 | 67:1 | 1 | none |
| 47 | 0 | 3 | 3 | 3 | 19 | 163:1 | 1 | none |
| 47 | 0 | -3 | 3 | 3 | 19 | 235:1/2 | 1 | none |
| 47 | -2 | 1 | 3 | 3 | 43 | 67:1 | 1 | none |
| 47 | -2 | 3 | 5 | 5 | 43 | 163:1 | 1 | none |
| 47 | -2 | -3 | 1 | 1 | 43 | 235:1/2 | 1 | none |
| 47 | 1 | 3 | 2 | 2 | 67 | 163:1 | 1 | none |
| 47 | 1 | -3 | 4 | 2^2 | 67 | 235:1/2 | 1 | none |
| 47 | 3 | -3 | 6 | 2 · 3 | 163 | 235:1/2 | 1 | none |
| 59 | -1 | 0 | 1 | 1 | 8 | 11:1 | 1 | none |
| 59 | -1 | -2 | 1 | 1 | 8 | 43:1 | 1 | none |
| 59 | -1 | 1 | 2 | 2 | 8 | 67:1 | 1 | none |
| 59 | 0 | -2 | 2 | 2 | 11 | 43:1 | 1 | none |
| 59 | 0 | 1 | 1 | 1 | 11 | 67:1 | 1 | none |
| 59 | -2 | 1 | 3 | 3 | 43 | 67:1 | 1 | none |
| 71 | -1 | 0 | 1 | 1 | 7 | 11:1 | 1 | none |
| 71 | -1 | 1 | 2 | 2 | 7 | 7:-1, 28:1 | 1 | (28,1,1,2); (7,-1,1,1) |
| 71 | -1 | -2 | 1 | 1 | 7 | 67:1 | 1 | none |
| 71 | -1 | 2 | 3 | 3 | 7 | 163:1 | 1 | none |
| 71 | 0 | 1 | 1 | 1 | 11 | 7:-1, 28:1 | 1 | none |
| 71 | 0 | -2 | 2 | 2 | 11 | 67:1 | 1 | none |
| 71 | 0 | 2 | 2 | 2 | 11 | 163:1 | 1 | none |
| 71 | 1 | -2 | 3 | 3 | 7 | 67:-3, 268:1 | 1 | none |
| 71 | 1 | 2 | 1 | 1 | 7 | 163:-3, 652:1 | 1 | none |
| 71 | -2 | 2 | 4 | 2^2 | 67 | 163:1 | 1 | none |


## Annex D. All122 exact rational points

Each row satisfies D y²=F17(t) exactly. Either sign of the displayed nonnegative ordinate may be taken.

| D | t | y |
| --- | --- | --- |
| -1987 | 1717852447444787359610/269559850332604934879 | 44656329546204521652849539708680402807276/72662512911336372821112059005863830744641 |
| -587 | -88489177085/22146376749 | 41008868938102315034/490462003108647809001 |
| -1951 | -1643/728 | 38849/529984 |
| -563 | -514390/252933 | 10472626012/63975102489 |
| -1879 | -11/4 | 1/16 |
| -523 | 109023965/85666363 | 7120862953196662/7338725749647769 |
| -1871 | 41/6 | 17/36 |
| -491 | 27/5 | 38/25 |
| -1844 | -842/231 | 3722/53361 |
| -467 | -5548621/3210837 | 2419658723582/10309474240569 |
| -1823 | -4858698/3249281 | 1518575693084/10557827016961 |
| -463 | 5/122 | 10243/14884 |
| -1811 | 3496458395245658/3236339663767263 | 5184825036875362317040354022372/10473894419273200927293430511169 |
| -443 | -91/27 | 106/729 |
| -1787 | 10671914/5994117 | 21293291829868/35929438609689 |
| -424 | 1 | 1 |
| -1783 | -2355910/828167 | 44447345428/685860579889 |
| -383 | -12275/4326 | 2613817/18714276 |
| -1759 | -5119/2195 | 353086/4818025 |
| -359 | -18/5 | 4/25 |
| -1751 | 2/3 | 4/9 |
| -331 | -266/89 | 1228/7921 |
| -1747 | -2038201426/1273036637 | 218729976094913588/1620622279144269769 |
| -307 | -90722/30319 | 148104212/919241761 |
| -1699 | -1024967/275071 | 5313644002/75664055041 |
| -271 | -106/35 | 212/1225 |
| -1667 | -19530/9323 | 7845764/86918329 |
| -263 | -45/16 | 43/256 |
| -1619 | -142401/81625 | 828079886/6662640625 |
| -251 | 2461/339 | 11254/114921 |
| -1607 | -89637/31664 | 68297083/1002608896 |
| -239 | 3 | 2 |
| -1583 | -150/61 | 268/3721 |
| -223 | -425/133 | 3518/17689 |
| -1579 | 109898/15205 | 35503396/231192025 |
| -212 | 0 | 1 |
| -1543 | -49978630075/14049214879 | 15351114406402713098/197380438716314984641 |
| -191 | -7/3 | 2/9 |
| -1531 | -13708424023114/5336513912779 | 2006502624442854108602956/28478380741283832419502841 |
| -179 | -11/3 | 2/9 |
| -1511 | -3102/1673 | 327412/2798929 |
| -151 | -7/2 | 1/4 |
| -1487 | 45/7 | 34/49 |
| -127 | -5/2 | 1/4 |
| -1483 | -175837141686047893/69213378361317941 | 345657577309340797559429611889786/4790491744186954587780050488479481 |
| -103 | -29/8 | 19/64 |
| -1471 | -17/5 | 2/25 |
| -83 | -306/77 | 1396/5929 |
| -1447 | 706645/615986 | 214047978439/379438752196 |
| -67 | 7 | 2 |
| -1427 | -341714707185/109345552321 | 924273998419330324034/11956449812384548487041 |
| -59 | 6 | 4 |
| -1396 | -482/251 | 7234/63001 |
| -47 | -10/3 | 4/9 |
| -1327 | -12355/16124 | 71580589/259983376 |
| -43 | 2 | 4 |
| -1307 | -318979326771535/81171181534023 | 428527253521658581654370486/6588760711629316467506564529 |
| -19 | -1 | 2 |
| -1291 | -22/7 | 4/49 |
| -8 | -3 | 1 |
| -1283 | -4018199/1385943 | 148202456686/1920837999249 |
| -4 | -2 | 2 |
| -1279 | -40531/14840 | 16672511/220225600 |
| 17 | -5 | 2 |
| -1259 | 240267554/126803691 | 11633133523915628/16079176051223481 |
| 76 | -6 | 2 |
| -1256 | -529/147 | 1849/21609 |
| 157 | -30 | 68 |
| -1223 | -6860585/2810472 | 652659608773/7898752862784 |
| 293 | -1226/107 | 69868/11449 |
| -1192 | 5 | 1 |
| 344 | 37/5 | 17/25 |
| -1172 | 1030/357 | 113354/127449 |
| 349 | 29/3 | 34/9 |
| -1171 | -13/5 | 2/25 |
| 353 | -10 | 4 |
| -1139 | -18/7 | 4/49 |
| 409 | 22/3 | 4/9 |
| -1123 | -270559283210/84530446153 | 634007730896886746068/7145396326825232499409 |
| 412 | -124/3 | 731/9 |
| -1103 | 8715/1214 | 420053/1473796 |
| 461 | 38 | 68 |
| -1087 | -995/766 | 126751/586756 |
| 472 | 131/3 | 799/9 |
| -1063 | 35894/6337 | 40239916/40157569 |
| 508 | -3126/347 | 308398/120409 |
| -1039 | -1963/892 | 83411/795664 |
| 569 | -71/8 | 149/64 |
| -1019 | -17682/4637 | 1834948/21501769 |
| 661 | -1714/327 | 42788/106929 |
| -1007 | -61/42 | 353/1764 |
| 664 | 21 | 17 |
| -971 | -4853278/2415969 | 743497118956/5836906208961 |
| 824 | -7 | 1 |
| -967 | -175/59 | 314/3481 |
| 829 | -9 | 2 |
| -919 | -2/13 | 76/169 |
| 937 | 70/9 | 68/81 |
| -883 | -40213723/14308411 | 18762964491794/204730625344921 |
| 1004 | 8 | 1 |
| -863 | -145/48 | 223/2304 |
| 1052 | 508/59 | 4981/3481 |
| -859 | 5015158/694651 | 111626500988/482540011801 |
| 1097 | 25/2 | 17/4 |
| -799 | -137/58 | 359/3364 |
| 1208 | -247/49 | 593/2401 |
| -739 | -119/31 | 94/961 |
| 1273 | 33/4 | 17/16 |
| -727 | 115414/59297 | 3383553988/3516134209 |
| 1361 | -49/4 | 53/16 |
| -659 | 6/17 | 188/289 |
| 1409 | 62/7 | 68/49 |
| -647 | 898945/140259 | 20869539014/19672587081 |
| 1532 | 10 | 2 |
| -631 | -274/79 | 764/6241 |
| 1721 | -14 | 4 |
| -628 | -230/91 | 922/8281 |
| 1772 | -8 | 1 |
| -599 | -3/2 | 1/4 |
| 1861 | -108014/579 | 268847588/335241 |
| -596 | -8/3 | 1/9 |
| 1964 | 352/47 | 817/2209 |


## Annex E. All57 certified analytic intervals

Order0 means L(1); order1 means L′(1). Endpoints are rational decimal numbers with outward rounding. Every lower endpoint is positive.

| D | conductor | order | M | lower endpoint | upper endpoint | tail bound |
| --- | --- | --- | --- | --- | --- | --- |
| -1636 | 45500432 | 1 | 42943 | 10.7319293500055198017256927083339351394083 | 10.7319320101812497640962734003865804383939 | 0.0000000000000004556714304271004455503525 |
| -1412 | 33893648 | 1 | 37063 | 20.0756355900435470783598283126613688738401 | 20.0756382676776474140410093276855528272896 | 0.0000000000000003933698406481389525431327 |
| -1411 | 1990921 | 0 | 17966 | 0.5847708980324132661240361473959601962337 | 0.5847708980324132661240361473959924903801 | 0.0000000000000000000000000000000161440374 |
| -1124 | 21477392 | 1 | 29504 | 5.7278765136217595219746802259757454055806 | 5.7278791896383258973892224271160478800080 | 0.0000000000000003128328004233133799028855 |
| -1003 | 1006009 | 0 | 12771 | 0.6935835616736165915942405485953540352801 | 0.6935835616736165915942405485953769679712 | 0.0000000000000000000000000000000114644930 |
| -731 | 534361 | 0 | 9308 | 0.8124386383184501567917660084535788173734 | 0.8124386383184501567917660084535954630081 | 0.0000000000000000000000000000000083216038 |
| -323 | 104329 | 0 | 4113 | 1.2222160904729294894425598336224484223527 | 1.2222160904729294894425598336224557126038 | 0.0000000000000000000000000000000036447360 |
| -136 | 18496 | 0 | 1732 | 1.8835614956913309888658885513031275584533 | 1.8835614956913309888658885513031305573164 | 0.0000000000000000000000000000000014993580 |
| -68 | 4624 | 0 | 866 | 2.6637582127704323184409495293595171773826 | 2.6637582127704323184409495293595186421435 | 0.0000000000000000000000000000000007323502 |
| 53 | 47753 | 0 | 2783 | 3.4001239587420911630871698231981352991865 | 3.4001239587420911630871698231981401572121 | 0.0000000000000000000000000000000024287617 |
| 149 | 377417 | 0 | 7823 | 2.0278673883164927916062306002167893888632 | 2.0278673883164927916062306002168033053248 | 0.0000000000000000000000000000000069572319 |
| 152 | 392768 | 0 | 7980 | 2.0077558097895406876563581022275812555517 | 2.0077558097895406876563581022275955253892 | 0.0000000000000000000000000000000071343677 |
| 172 | 502928 | 0 | 9030 | 1.8874196048565135482714138253038052127499 | 1.8874196048565135482714138253038213702312 | 0.0000000000000000000000000000000080780624 |
| 188 | 600848 | 0 | 9870 | 1.8053182007863915909082484628758151990273 | 1.8053182007863915909082484628758328665353 | 0.0000000000000000000000000000000088329745 |
| 236 | 946832 | 0 | 12390 | 1.6113010265224136932931412317908149604290 | 1.6113010265224136932931412317908371590606 | 0.0000000000000000000000000000000110982800 |
| 268 | 1221008 | 0 | 14070 | 6.0481879637193591806264767190699969005696 | 6.0481879637193591806264767190700221218000 | 0.0000000000000000000000000000000126093546 |
| 281 | 1342337 | 0 | 14752 | 1.4766566491879124344885729327483428090065 | 1.4766566491879124344885729327483693308323 | 0.0000000000000000000000000000000132585371 |
| 332 | 1873808 | 0 | 17430 | 1.3585125143485697925581673435800166535143 | 1.3585125143485697925581673435800479182913 | 0.0000000000000000000000000000000156306841 |
| 376 | 2403392 | 0 | 19739 | 1.2765527419755546675650882637011537313555 | 1.2765527419755546675650882637011892945542 | 0.0000000000000000000000000000000177795529 |
| 509 | 4404377 | 0 | 26721 | 1.0971696714308738727996127441760521530705 | 1.0971696714308738727996127441761003599699 | 0.0000000000000000000000000000000240980118 |
| 536 | 4884032 | 0 | 28139 | 1.0691786807592038373346039621031961872080 | 1.0691786807592038373346039621032468710945 | 0.0000000000000000000000000000000253385962 |
| 593 | 5978033 | 0 | 31131 | 1.0164952149412083890430419600977534029272 | 1.0164952149412083890430419600978095520991 | 0.0000000000000000000000000000000280678531 |
| 604 | 6201872 | 0 | 31709 | 4.0287860743629800678763538258375128112038 | 4.0287860743629800678763538258375699214542 | 0.0000000000000000000000000000000285511668 |
| 613 | 6388073 | 0 | 32181 | 0.9997754034446173512420625036455838244693 | 0.9997754034446173512420625036456418657873 | 0.0000000000000000000000000000000290135987 |
| 716 | 8715152 | 0 | 37588 | 3.7002934370883954841639806967127309984626 | 3.7002934370883954841639806967127988414897 | 0.0000000000000000000000000000000339164489 |
| 733 | 9133913 | 0 | 38481 | 0.9142831121714752114441389513687545293268 | 0.9142831121714752114441389513688239195242 | 0.0000000000000000000000000000000346860102 |
| 764 | 9922832 | 0 | 40108 | 0.8955420976253189796513125784819706341619 | 0.8955420976253189796513125784820430191683 | 0.0000000000000000000000000000000361869557 |
| 797 | 10798553 | 0 | 41841 | 0.8768060232687991672693995308060948547095 | 0.8768060232687991672693995308061703025310 | 0.0000000000000000000000000000000377136860 |
| 817 | 11347313 | 0 | 42891 | 0.8660075075396855194257828708469966614902 | 0.8660075075396855194257828708470740013835 | 0.0000000000000000000000000000000386600312 |
| 892 | 13526288 | 0 | 46828 | 0.8288009840961996477468079434159501794577 | 0.8288009840961996477468079434160346787234 | 0.0000000000000000000000000000000422427102 |
| 893 | 13556633 | 0 | 46880 | 0.8283367998065844083085587429736764785444 | 0.8283367998065844083085587429737611542319 | 0.0000000000000000000000000000000423263899 |
| 901 | 811801 | 1 | 5736 | 3.3800364710473477982560236180306331799762 | 3.3800410689672315271742287678069458145101 | 0.0000000000000000606738271674100288174975 |
| 956 | 15536912 | 0 | 50188 | 0.8005781615991876349018169844442871177939 | 0.8005781615991876349018169844443776791105 | 0.0000000000000000000000000000000452729982 |
| 977 | 16226993 | 0 | 51290 | 3.1677098477205127453369058386569046997292 | 3.1677098477205127453369058386569973282660 | 0.0000000000000000000000000000000463005739 |
| 1016 | 17548352 | 0 | 53337 | 3.1063173516075584780623194509296797998305 | 3.1063173516075584780623194509297761854326 | 0.0000000000000000000000000000000481844615 |
| 1084 | 19975952 | 0 | 56907 | 0.7518272179377064315494060848161851487652 | 0.7518272179377064315494060848162879714189 | 0.0000000000000000000000000000000514021474 |
| 1121 | 21362897 | 0 | 58850 | 0.7393156149720580908670703618346108418655 | 0.7393156149720580908670703618347171057560 | 0.0000000000000000000000000000000531165490 |
| 1228 | 25635728 | 0 | 64467 | 0.7063720423192188521587464930752273606742 | 0.7063720423192188521587464930753438294824 | 0.0000000000000000000000000000000582234209 |
| 1237 | 26012873 | 0 | 64939 | 0.7037976873772081584442309264768509972414 | 0.7037976873772081584442309264769684028527 | 0.0000000000000000000000000000000586836640 |
| 1292 | 1669264 | 1 | 8226 | 14.6593720793793990605763620974178348795061 | 14.6593743157846162206094354693988679086121 | 0.0000000000000000867571390739583988927588 |
| 1324 | 29800592 | 0 | 69507 | 0.6802815502215086840325470272566641064894 | 0.6802815502215086840325470272567896755415 | 0.0000000000000000000000000000000627722653 |
| 1381 | 32421737 | 0 | 72499 | 0.6660944974009338294341692462616616539292 | 0.6660944974009338294341692462617927074242 | 0.0000000000000000000000000000000655043333 |
| 1432 | 34860608 | 0 | 75176 | 5.8871308089268843278922362953085734688544 | 5.8871308089268843278922362953087094200696 | 0.0000000000000000000000000000000679619226 |
| 1436 | 35055632 | 0 | 75386 | 0.6532139716198544532696447703204319904224 | 0.6532139716198544532696447703205683221205 | 0.0000000000000000000000000000000681520365 |
| 1453 | 35890553 | 0 | 76279 | 0.6493814493197372765826017432887778491199 | 0.6493814493197372765826017432889157401662 | 0.0000000000000000000000000000000689214080 |
| 1528 | 39691328 | 0 | 80216 | 5.6991950106199938819736800841802864606893 | 5.6991950106199938819736800841804315178658 | 0.0000000000000000000000000000000725135989 |
| 1577 | 42277793 | 0 | 82788 | 2.4933131636129536796777937206562984592222 | 2.4933131636129536796777937206564482565997 | 0.0000000000000000000000000000000748730120 |
| 1597 | 43356953 | 0 | 83838 | 2.4776514937908715639051604608733034210214 | 2.4776514937908715639051604608734551205403 | 0.0000000000000000000000000000000758221159 |
| 1709 | 49651577 | 0 | 89718 | 0.5987722349260489449221465739744557360892 | 0.5987722349260489449221465739746180703236 | 0.0000000000000000000000000000000811366490 |
| 1733 | 51055913 | 0 | 90978 | 0.5946116362857086159523464865835552910516 | 0.5946116362857086159523464865837198970725 | 0.0000000000000000000000000000000822719267 |
| 1753 | 52241153 | 0 | 92028 | 0.5912099399733038698542381172131504841599 | 0.5912099399733038698542381172133169938091 | 0.0000000000000000000000000000000832232850 |
| 1777 | 53681393 | 0 | 93288 | 0.5872039540957670414366364830490837327547 | 0.5872039540957670414366364830492525225424 | 0.0000000000000000000000000000000843626511 |
| 1784 | 54105152 | 0 | 93655 | 0.5860507961085066990557088917727792898884 | 0.5860507961085066990557088917729487788758 | 0.0000000000000000000000000000000847257512 |
| 1852 | 58308368 | 0 | 97225 | 2.3007645936279276265821724178194976344282 | 2.3007645936279276265821724178196735866709 | 0.0000000000000000000000000000000879562606 |
| 1868 | 59320208 | 0 | 98065 | 2.2908900219047684392025913921524445087690 | 2.2908900219047684392025913921526219846186 | 0.0000000000000000000000000000000887177914 |
| 1912 | 62147648 | 0 | 100375 | 5.0948482224298072937952117161267812964936 | 5.0948482224298072937952117161269629513472 | 0.0000000000000000000000000000000908066516 |
| 1957 | 65107433 | 0 | 102737 | 5.0359311263382279671281217239206069884971 | 5.0359311263382279671281217239207930254621 | 0.0000000000000000000000000000000929835827 |


## Annex F. The complete1218-twist partition and local certificates

R means a certified rational point, S means one of the57 nonzero Sha[2] torsors, and L followed by primes gives certified local obstructions.

| D | squarefree d | classification |
| --- | --- | --- |
| -1999 | -1999 | L: 17,1999 |
| -1995 | -1995 | L: 3,5,7,17 |
| -1992 | -498 | L: 3,17 |
| -1991 | -1991 | L: 11,181 |
| -1988 | -497 | L: 7,71 |
| -1987 | -1987 | R |
| -1983 | -1983 | L: 3,17 |
| -1979 | -1979 | L: 17,1979 |
| -1976 | -494 | L: 2,13 |
| -1972 | -493 | L: 17,29 |
| -1967 | -1967 | L: 7,17 |
| -1963 | -1963 | L: 13 |
| -1959 | -1959 | L: 3,653 |
| -1956 | -489 | L: 3,163 |
| -1955 | -1955 | L: 5,23 |
| -1951 | -1951 | R |
| -1947 | -1947 | L: 3,11 |
| -1943 | -1943 | L: 17,29 |
| -1940 | -485 | L: 5,97 |
| -1939 | -1939 | L: 7,277 |
| -1931 | -1931 | L: 17,1931 |
| -1928 | -482 | L: 17,241 |
| -1927 | -1927 | L: 17,41 |
| -1924 | -481 | L: 13,17,37 |
| -1923 | -1923 | L: 3,641 |
| -1919 | -1919 | L: 101 |
| -1915 | -1915 | L: 5,17 |
| -1912 | -478 | L: 2 |
| -1907 | -1907 | L: 17,1907 |
| -1903 | -1903 | L: 11,173 |
| -1896 | -474 | L: 3,79 |
| -1895 | -1895 | L: 5,379 |
| -1892 | -473 | L: 11,17 |
| -1891 | -1891 | L: 31,61 |
| -1887 | -1887 | L: 3,37 |
| -1883 | -1883 | L: 7,269 |
| -1880 | -470 | L: 2,5,17 |
| -1879 | -1879 | R |
| -1876 | -469 | L: 7,17 |
| -1871 | -1871 | R |
| -1867 | -1867 | L: 17,1867 |
| -1864 | -466 | L: 17,233 |
| -1860 | -465 | L: 3,5,17,31 |
| -1855 | -1855 | L: 5,7 |
| -1851 | -1851 | L: 3,617 |
| -1848 | -462 | L: 2,3,7,11,17 |
| -1847 | -1847 | L: 17,1847 |
| -1844 | -461 | R |
| -1843 | -1843 | L: 17,97 |
| -1839 | -1839 | L: 3,17 |
| -1835 | -1835 | L: 5,367 |
| -1832 | -458 | L: 229 |
| -1831 | -1831 | L: 17,1831 |
| -1828 | -457 | L: 457 |
| -1823 | -1823 | R |
| -1819 | -1819 | L: 17,107 |
| -1816 | -454 | L: 2,17,227 |
| -1812 | -453 | L: 3,17 |
| -1811 | -1811 | R |
| -1807 | -1807 | L: 13,17,139 |
| -1803 | -1803 | L: 3,601 |
| -1799 | -1799 | L: 7,17,257 |
| -1796 | -449 | L: 17,449 |
| -1795 | -1795 | L: 5,17 |
| -1787 | -1787 | R |
| -1784 | -446 | L: 2 |
| -1783 | -1783 | R |
| -1780 | -445 | L: 5,17,89 |
| -1779 | -1779 | L: 3,17 |
| -1771 | -1771 | L: 7,11,17,23 |
| -1768 | -442 | L: 13 |
| -1767 | -1767 | L: 3,31 |
| -1763 | -1763 | L: 17,41 |
| -1759 | -1759 | R |
| -1752 | -438 | L: 2,3,73 |
| -1751 | -1751 | R |
| -1748 | -437 | L: 17,23 |
| -1747 | -1747 | R |
| -1743 | -1743 | L: 3,7 |
| -1739 | -1739 | L: 17,37 |
| -1736 | -434 | L: 7,31 |
| -1735 | -1735 | L: 5,347 |
| -1732 | -433 | L: 433 |
| -1731 | -1731 | L: 3,17,577 |
| -1727 | -1727 | L: 11,17 |
| -1723 | -1723 | L: 17,1723 |
| -1720 | -430 | L: 2,5,17 |
| -1716 | -429 | L: 3,11,13 |
| -1711 | -1711 | L: 17,29 |
| -1707 | -1707 | L: 3,17 |
| -1704 | -426 | L: 3,71 |
| -1703 | -1703 | L: 13,17,131 |
| -1699 | -1699 | R |
| -1695 | -1695 | L: 3,5,17,113 |
| -1691 | -1691 | L: 89 |
| -1688 | -422 | L: 2,17,211 |
| -1687 | -1687 | L: 7,241 |
| -1684 | -421 | L: 421 |
| -1679 | -1679 | L: 23,73 |
| -1672 | -418 | L: 11,17 |
| -1671 | -1671 | L: 3,17,557 |
| -1668 | -417 | L: 3,139 |
| -1667 | -1667 | R |
| -1663 | -1663 | L: 17,1663 |
| -1659 | -1659 | L: 3,7,17,79 |
| -1655 | -1655 | L: 5,17 |
| -1652 | -413 | L: 7,17 |
| -1651 | -1651 | L: 13 |
| -1643 | -1643 | L: 17,31 |
| -1640 | -410 | L: 5,41 |
| -1639 | -1639 | L: 11,17 |
| -1636 | -409 | S |
| -1635 | -1635 | L: 3,5,17,109 |
| -1631 | -1631 | L: 7,233 |
| -1627 | -1627 | L: 17,1627 |
| -1624 | -406 | L: 2,7,29 |
| -1623 | -1623 | L: 3,541 |
| -1619 | -1619 | R |
| -1615 | -1615 | L: 5,17 |
| -1608 | -402 | L: 3,17 |
| -1607 | -1607 | R |
| -1604 | -401 | L: 17,401 |
| -1603 | -1603 | L: 7,17,229 |
| -1599 | -1599 | L: 3,13,41 |
| -1595 | -1595 | L: 5,11,17,29 |
| -1592 | -398 | L: 2,17,199 |
| -1591 | -1591 | L: 17,37 |
| -1588 | -397 | L: 17,397 |
| -1583 | -1583 | R |
| -1579 | -1579 | R |
| -1576 | -394 | L: 17,197 |
| -1572 | -393 | L: 3,131 |
| -1571 | -1571 | L: 17,1571 |
| -1567 | -1567 | L: 17,1567 |
| -1563 | -1563 | L: 3,521 |
| -1560 | -390 | L: 2,3,5,13 |
| -1559 | -1559 | L: 17,1559 |
| -1556 | -389 | L: 389 |
| -1555 | -1555 | L: 5,311 |
| -1551 | -1551 | L: 3,11 |
| -1547 | -1547 | L: 7,13,17 |
| -1544 | -386 | L: 17,193 |
| -1543 | -1543 | R |
| -1540 | -385 | L: 5,7,11,17 |
| -1535 | -1535 | L: 5,17 |
| -1531 | -1531 | R |
| -1528 | -382 | L: 2 |
| -1527 | -1527 | L: 3,17 |
| -1524 | -381 | L: 3,17 |
| -1523 | -1523 | L: 17,1523 |
| -1515 | -1515 | L: 3,5,101 |
| -1511 | -1511 | R |
| -1508 | -377 | L: 13,17,29 |
| -1507 | -1507 | L: 11,17,137 |
| -1499 | -1499 | L: 17,1499 |
| -1496 | -374 | L: 2,11,17 |
| -1495 | -1495 | L: 5,13,23 |
| -1492 | -373 | L: 373 |
| -1491 | -1491 | L: 3,7,17,71 |
| -1487 | -1487 | R |
| -1483 | -1483 | R |
| -1480 | -370 | L: 5,37 |
| -1479 | -1479 | L: 3,29 |
| -1471 | -1471 | R |
| -1464 | -366 | L: 2,3,61 |
| -1463 | -1463 | L: 7,11 |
| -1460 | -365 | L: 5,73 |
| -1459 | -1459 | L: 17,1459 |
| -1455 | -1455 | L: 3,5,17,97 |
| -1451 | -1451 | L: 17,1451 |
| -1448 | -362 | L: 17,181 |
| -1447 | -1447 | R |
| -1443 | -1443 | L: 3,13,37 |
| -1439 | -1439 | L: 17,1439 |
| -1435 | -1435 | L: 5,7,17,41 |
| -1432 | -358 | L: 2 |
| -1428 | -357 | L: 3,7 |
| -1427 | -1427 | R |
| -1423 | -1423 | L: 17,1423 |
| -1419 | -1419 | L: 3,11 |
| -1416 | -354 | L: 3,17 |
| -1415 | -1415 | L: 5,283 |
| -1412 | -353 | S |
| -1411 | -1411 | S |
| -1407 | -1407 | L: 3,7 |
| -1403 | -1403 | L: 23,61 |
| -1399 | -1399 | L: 17,1399 |
| -1396 | -349 | R |
| -1391 | -1391 | L: 13,17,107 |
| -1387 | -1387 | L: 17,73 |
| -1384 | -346 | L: 17,173 |
| -1383 | -1383 | L: 3,17 |
| -1380 | -345 | L: 3,5,17,23 |
| -1379 | -1379 | L: 7,197 |
| -1371 | -1371 | L: 3,17,457 |
| -1367 | -1367 | L: 17,1367 |
| -1364 | -341 | L: 11,31 |
| -1363 | -1363 | L: 17,29 |
| -1355 | -1355 | L: 5,17 |
| -1351 | -1351 | L: 7,193 |
| -1348 | -337 | L: 17,337 |
| -1347 | -1347 | L: 3,449 |
| -1343 | -1343 | L: 17,79 |
| -1339 | -1339 | L: 13 |
| -1336 | -334 | L: 2,17,167 |
| -1335 | -1335 | L: 3,5,89 |
| -1327 | -1327 | R |
| -1320 | -330 | L: 3,5,11,17 |
| -1319 | -1319 | L: 17,1319 |
| -1316 | -329 | L: 7,17 |
| -1315 | -1315 | L: 5,17 |
| -1311 | -1311 | L: 3,23 |
| -1307 | -1307 | R |
| -1304 | -326 | L: 2,17,163 |
| -1303 | -1303 | L: 17,1303 |
| -1299 | -1299 | L: 3,17,433 |
| -1295 | -1295 | L: 5,7,17,37 |
| -1291 | -1291 | R |
| -1288 | -322 | L: 7,23 |
| -1284 | -321 | L: 3,107 |
| -1283 | -1283 | R |
| -1279 | -1279 | R |
| -1272 | -318 | L: 2,3,17 |
| -1271 | -1271 | L: 31,41 |
| -1268 | -317 | L: 17,317 |
| -1267 | -1267 | L: 7,181 |
| -1263 | -1263 | L: 3,17,421 |
| -1259 | -1259 | R |
| -1256 | -314 | R |
| -1255 | -1255 | L: 5,17 |
| -1252 | -313 | L: 17,313 |
| -1247 | -1247 | L: 17,29 |
| -1243 | -1243 | L: 11,113 |
| -1240 | -310 | L: 2,5,31 |
| -1239 | -1239 | L: 3,7 |
| -1236 | -309 | L: 3,17 |
| -1235 | -1235 | L: 5,13,17 |
| -1231 | -1231 | L: 17,1231 |
| -1227 | -1227 | L: 3,17 |
| -1223 | -1223 | R |
| -1220 | -305 | L: 5,61 |
| -1219 | -1219 | L: 17,23 |
| -1211 | -1211 | L: 7,173 |
| -1208 | -302 | L: 2 |
| -1207 | -1207 | L: 17,71 |
| -1204 | -301 | L: 7,17 |
| -1203 | -1203 | L: 3,401 |
| -1199 | -1199 | L: 11,109 |
| -1195 | -1195 | L: 5,17 |
| -1192 | -298 | R |
| -1191 | -1191 | L: 3,397 |
| -1187 | -1187 | L: 17,1187 |
| -1172 | -293 | R |
| -1171 | -1171 | R |
| -1167 | -1167 | L: 3,17,389 |
| -1163 | -1163 | L: 17,1163 |
| -1160 | -290 | L: 5,29 |
| -1159 | -1159 | L: 17,61 |
| -1155 | -1155 | L: 3,5,7,11 |
| -1151 | -1151 | L: 17,1151 |
| -1147 | -1147 | L: 31,37 |
| -1144 | -286 | L: 2,11,13,17 |
| -1140 | -285 | L: 3,5 |
| -1139 | -1139 | R |
| -1135 | -1135 | L: 5,227 |
| -1131 | -1131 | L: 3,13,29 |
| -1128 | -282 | L: 3,17 |
| -1124 | -281 | S |
| -1123 | -1123 | R |
| -1119 | -1119 | L: 3,17,373 |
| -1115 | -1115 | L: 5,17 |
| -1112 | -278 | L: 2,17,139 |
| -1111 | -1111 | L: 11,17,101 |
| -1108 | -277 | L: 17,277 |
| -1103 | -1103 | R |
| -1099 | -1099 | L: 7,17 |
| -1096 | -274 | L: 137 |
| -1095 | -1095 | L: 3,5,17,73 |
| -1092 | -273 | L: 3,7,13 |
| -1091 | -1091 | L: 17,1091 |
| -1087 | -1087 | R |
| -1079 | -1079 | L: 13 |
| -1076 | -269 | L: 17,269 |
| -1067 | -1067 | L: 11,97 |
| -1064 | -266 | L: 7,17 |
| -1063 | -1063 | R |
| -1060 | -265 | L: 5,17 |
| -1059 | -1059 | L: 3,17 |
| -1055 | -1055 | L: 5,211 |
| -1051 | -1051 | L: 17,1051 |
| -1048 | -262 | L: 2,17,131 |
| -1047 | -1047 | L: 3,17 |
| -1043 | -1043 | L: 7,17 |
| -1039 | -1039 | R |
| -1032 | -258 | L: 3,17 |
| -1031 | -1031 | L: 17,1031 |
| -1028 | -257 | L: 257 |
| -1027 | -1027 | L: 13,17,79 |
| -1023 | -1023 | L: 3,11,17,31 |
| -1019 | -1019 | R |
| -1016 | -254 | L: 2 |
| -1015 | -1015 | L: 5,7,17,29 |
| -1012 | -253 | L: 11,23 |
| -1011 | -1011 | L: 3,337 |
| -1007 | -1007 | R |
| -1003 | -1003 | S |
| -996 | -249 | L: 3,17 |
| -995 | -995 | L: 5,199 |
| -991 | -991 | L: 17,991 |
| -987 | -987 | L: 3,7 |
| -984 | -246 | L: 2,3,41 |
| -983 | -983 | L: 17,983 |
| -979 | -979 | L: 11,17,89 |
| -971 | -971 | R |
| -967 | -967 | R |
| -964 | -241 | L: 17,241 |
| -959 | -959 | L: 7,17,137 |
| -955 | -955 | L: 5,17 |
| -952 | -238 | L: 2,7,17 |
| -951 | -951 | L: 3,317 |
| -948 | -237 | L: 3,79 |
| -947 | -947 | L: 17,947 |
| -943 | -943 | L: 23,41 |
| -939 | -939 | L: 3,313 |
| -935 | -935 | L: 5,11 |
| -932 | -233 | L: 17,233 |
| -923 | -923 | L: 13,17,71 |
| -920 | -230 | L: 2,5,23 |
| -919 | -919 | R |
| -916 | -229 | L: 229 |
| -915 | -915 | L: 3,5,17,61 |
| -911 | -911 | L: 17,911 |
| -907 | -907 | L: 17,907 |
| -904 | -226 | L: 17,113 |
| -903 | -903 | L: 3,7 |
| -899 | -899 | L: 29,31 |
| -895 | -895 | L: 5,17 |
| -888 | -222 | L: 2,3,37 |
| -887 | -887 | L: 17,887 |
| -884 | -221 | L: 13 |
| -883 | -883 | R |
| -879 | -879 | L: 3,17 |
| -872 | -218 | L: 17,109 |
| -871 | -871 | L: 13 |
| -868 | -217 | L: 7,31 |
| -863 | -863 | R |
| -859 | -859 | R |
| -856 | -214 | L: 2,17,107 |
| -852 | -213 | L: 3,71 |
| -851 | -851 | L: 23,37 |
| -843 | -843 | L: 3,17 |
| -840 | -210 | L: 3,5,7,17 |
| -839 | -839 | L: 17,839 |
| -836 | -209 | L: 11,17 |
| -835 | -835 | L: 5,167 |
| -831 | -831 | L: 3,277 |
| -827 | -827 | L: 17,827 |
| -824 | -206 | L: 2 |
| -823 | -823 | L: 17,823 |
| -820 | -205 | L: 5,41 |
| -815 | -815 | L: 5,163 |
| -811 | -811 | L: 17,811 |
| -808 | -202 | L: 101 |
| -807 | -807 | L: 3,269 |
| -804 | -201 | L: 3,17 |
| -803 | -803 | L: 11,73 |
| -799 | -799 | R |
| -795 | -795 | L: 3,5 |
| -791 | -791 | L: 7,113 |
| -788 | -197 | L: 17,197 |
| -787 | -787 | L: 17,787 |
| -779 | -779 | L: 17,41 |
| -776 | -194 | L: 17,97 |
| -772 | -193 | L: 17,193 |
| -771 | -771 | L: 3,17,257 |
| -767 | -767 | L: 13 |
| -763 | -763 | L: 7,109 |
| -760 | -190 | L: 2,5,17 |
| -759 | -759 | L: 3,11,17,23 |
| -755 | -755 | L: 5,17 |
| -751 | -751 | L: 17,751 |
| -744 | -186 | L: 3,31 |
| -743 | -743 | L: 17,743 |
| -740 | -185 | L: 5,37 |
| -739 | -739 | R |
| -731 | -731 | S |
| -728 | -182 | L: 2,7,13,17 |
| -727 | -727 | R |
| -724 | -181 | L: 17,181 |
| -723 | -723 | L: 3,241 |
| -719 | -719 | L: 17,719 |
| -715 | -715 | L: 5,11,13 |
| -712 | -178 | L: 89 |
| -708 | -177 | L: 3,17 |
| -707 | -707 | L: 7,17,101 |
| -703 | -703 | L: 17,37 |
| -699 | -699 | L: 3,233 |
| -696 | -174 | L: 2,3,29 |
| -695 | -695 | L: 5,139 |
| -692 | -173 | L: 17,173 |
| -691 | -691 | L: 17,691 |
| -687 | -687 | L: 3,17,229 |
| -683 | -683 | L: 17,683 |
| -680 | -170 | L: 5,17 |
| -679 | -679 | L: 7,97 |
| -671 | -671 | L: 11,61 |
| -667 | -667 | L: 23,29 |
| -664 | -166 | L: 2 |
| -663 | -663 | L: 3,13,17 |
| -660 | -165 | L: 3,5,11,17 |
| -659 | -659 | R |
| -655 | -655 | L: 5,131 |
| -651 | -651 | L: 3,7,17,31 |
| -647 | -647 | R |
| -644 | -161 | L: 7,23 |
| -643 | -643 | L: 17,643 |
| -635 | -635 | L: 5,17 |
| -632 | -158 | L: 2,17,79 |
| -631 | -631 | R |
| -628 | -157 | R |
| -627 | -627 | L: 3,11 |
| -623 | -623 | L: 7,17,89 |
| -619 | -619 | L: 17,619 |
| -616 | -154 | L: 7,11 |
| -615 | -615 | L: 3,5,17,41 |
| -611 | -611 | L: 13 |
| -607 | -607 | L: 17,607 |
| -599 | -599 | R |
| -596 | -149 | R |
| -595 | -595 | L: 5,7 |
| -591 | -591 | L: 3,197 |
| -587 | -587 | R |
| -584 | -146 | L: 17,73 |
| -583 | -583 | L: 11,17 |
| -580 | -145 | L: 5,29 |
| -579 | -579 | L: 3,193 |
| -571 | -571 | L: 17,571 |
| -568 | -142 | L: 2,17,71 |
| -564 | -141 | L: 3,17 |
| -563 | -563 | R |
| -559 | -559 | L: 13 |
| -555 | -555 | L: 3,5,17,37 |
| -552 | -138 | L: 3,23 |
| -551 | -551 | L: 17,29 |
| -548 | -137 | L: 137 |
| -547 | -547 | L: 17,547 |
| -543 | -543 | L: 3,181 |
| -536 | -134 | L: 2 |
| -535 | -535 | L: 5,107 |
| -532 | -133 | L: 7,17 |
| -527 | -527 | L: 17,31 |
| -523 | -523 | R |
| -520 | -130 | L: 5,13,17 |
| -519 | -519 | L: 3,173 |
| -516 | -129 | L: 3,17 |
| -515 | -515 | L: 5,17 |
| -511 | -511 | L: 7,73 |
| -503 | -503 | L: 17,503 |
| -499 | -499 | L: 17,499 |
| -491 | -491 | R |
| -488 | -122 | L: 17,61 |
| -487 | -487 | L: 17,487 |
| -483 | -483 | L: 3,7,17,23 |
| -479 | -479 | L: 17,479 |
| -472 | -118 | L: 2 |
| -471 | -471 | L: 3,17 |
| -467 | -467 | R |
| -463 | -463 | R |
| -456 | -114 | L: 3,17 |
| -455 | -455 | L: 5,7,13 |
| -452 | -113 | L: 17,113 |
| -451 | -451 | L: 11,41 |
| -447 | -447 | L: 3,17 |
| -443 | -443 | R |
| -440 | -110 | L: 2,5,11 |
| -439 | -439 | L: 17,439 |
| -436 | -109 | L: 17,109 |
| -435 | -435 | L: 3,5,17,29 |
| -431 | -431 | L: 17,431 |
| -427 | -427 | L: 7,61 |
| -424 | -106 | R |
| -420 | -105 | L: 3,5,7,17 |
| -419 | -419 | L: 17,419 |
| -415 | -415 | L: 5,17 |
| -411 | -411 | L: 3,17,137 |
| -408 | -102 | L: 2,3,17 |
| -407 | -407 | L: 11,37 |
| -404 | -101 | L: 101 |
| -403 | -403 | L: 13,17,31 |
| -399 | -399 | L: 3,7 |
| -395 | -395 | L: 5,79 |
| -391 | -391 | L: 17,23 |
| -388 | -97 | L: 17,97 |
| -383 | -383 | R |
| -379 | -379 | L: 17,379 |
| -376 | -94 | L: 2 |
| -372 | -93 | L: 3,31 |
| -371 | -371 | L: 7,17 |
| -367 | -367 | L: 17,367 |
| -359 | -359 | R |
| -356 | -89 | L: 89 |
| -355 | -355 | L: 5,71 |
| -347 | -347 | L: 17,347 |
| -344 | -86 | L: 2 |
| -340 | -85 | L: 5,17 |
| -339 | -339 | L: 3,113 |
| -335 | -335 | L: 5,17 |
| -331 | -331 | R |
| -328 | -82 | L: 17,41 |
| -327 | -327 | L: 3,109 |
| -323 | -323 | S |
| -319 | -319 | L: 11,29 |
| -312 | -78 | L: 2,3,13,17 |
| -311 | -311 | L: 17,311 |
| -308 | -77 | L: 7,11 |
| -307 | -307 | R |
| -303 | -303 | L: 3,17,101 |
| -299 | -299 | L: 13,17,23 |
| -296 | -74 | L: 17,37 |
| -295 | -295 | L: 5,17 |
| -292 | -73 | L: 17,73 |
| -291 | -291 | L: 3,97 |
| -287 | -287 | L: 7,41 |
| -283 | -283 | L: 17,283 |
| -280 | -70 | L: 2,5,7 |
| -276 | -69 | L: 3,23 |
| -271 | -271 | R |
| -267 | -267 | L: 3,17,89 |
| -264 | -66 | L: 3,11 |
| -263 | -263 | R |
| -260 | -65 | L: 5,13,17 |
| -259 | -259 | L: 7,37 |
| -255 | -255 | L: 3,5 |
| -251 | -251 | R |
| -248 | -62 | L: 2,17,31 |
| -247 | -247 | L: 13 |
| -244 | -61 | L: 17,61 |
| -239 | -239 | R |
| -235 | -235 | L: 5,17 |
| -232 | -58 | L: 17,29 |
| -231 | -231 | L: 3,7,11,17 |
| -228 | -57 | L: 3,17 |
| -227 | -227 | L: 17,227 |
| -223 | -223 | R |
| -219 | -219 | L: 3,73 |
| -215 | -215 | L: 5,17 |
| -212 | -53 | R |
| -211 | -211 | L: 17,211 |
| -203 | -203 | L: 7,29 |
| -199 | -199 | L: 17,199 |
| -195 | -195 | L: 3,5,13 |
| -191 | -191 | R |
| -187 | -187 | L: 11,17 |
| -184 | -46 | L: 2,17,23 |
| -183 | -183 | L: 3,61 |
| -179 | -179 | R |
| -168 | -42 | L: 3,7 |
| -167 | -167 | L: 17,167 |
| -164 | -41 | L: 17,41 |
| -163 | -163 | L: 17,163 |
| -159 | -159 | L: 3,17 |
| -155 | -155 | L: 5,31 |
| -152 | -38 | L: 2 |
| -151 | -151 | R |
| -148 | -37 | L: 17,37 |
| -143 | -143 | L: 11,13,17 |
| -139 | -139 | L: 17,139 |
| -136 | -34 | S |
| -132 | -33 | L: 3,11 |
| -131 | -131 | L: 17,131 |
| -127 | -127 | R |
| -123 | -123 | L: 3,41 |
| -120 | -30 | L: 2,3,5 |
| -119 | -119 | L: 7,17 |
| -116 | -29 | L: 17,29 |
| -115 | -115 | L: 5,23 |
| -111 | -111 | L: 3,37 |
| -107 | -107 | L: 17,107 |
| -104 | -26 | L: 13 |
| -103 | -103 | R |
| -95 | -95 | L: 5,17 |
| -91 | -91 | L: 7,13,17 |
| -88 | -22 | L: 2,11,17 |
| -87 | -87 | L: 3,29 |
| -84 | -21 | L: 3,7 |
| -83 | -83 | R |
| -79 | -79 | L: 17,79 |
| -71 | -71 | L: 17,71 |
| -68 | -17 | S |
| -67 | -67 | R |
| -59 | -59 | R |
| -56 | -14 | L: 2,7,17 |
| -55 | -55 | L: 5,11 |
| -52 | -13 | L: 13 |
| -51 | -51 | L: 3,17 |
| -47 | -47 | R |
| -43 | -43 | R |
| -40 | -10 | L: 5,17 |
| -39 | -39 | L: 3,13,17 |
| -35 | -35 | L: 5,7 |
| -31 | -31 | L: 17,31 |
| -24 | -6 | L: 2,3,17 |
| -23 | -23 | L: 17,23 |
| -20 | -5 | L: 5,17 |
| -19 | -19 | R |
| -15 | -15 | L: 3,5 |
| -11 | -11 | L: 11,17 |
| -8 | -2 | R |
| -7 | -7 | L: 7,17 |
| -4 | -1 | R |
| -3 | -3 | L: 3,17 |
| 5 | 5 | L: 5,17 |
| 8 | 2 | L: 2 |
| 12 | 3 | L: 3,17 |
| 13 | 13 | L: 13 |
| 17 | 17 | R |
| 21 | 21 | L: 3,7 |
| 24 | 6 | L: 3,17 |
| 28 | 7 | L: 7,17 |
| 29 | 29 | L: 17,29 |
| 33 | 33 | L: 3,11 |
| 37 | 37 | L: 17,37 |
| 40 | 10 | L: 2,5,17 |
| 41 | 41 | L: 17,41 |
| 44 | 11 | L: 11,17 |
| 53 | 53 | S |
| 56 | 14 | L: 7,17 |
| 57 | 57 | L: 3,17 |
| 60 | 15 | L: 3,5 |
| 61 | 61 | L: 17,61 |
| 65 | 65 | L: 5,13,17 |
| 69 | 69 | L: 3,23 |
| 73 | 73 | L: 17,73 |
| 76 | 19 | R |
| 77 | 77 | L: 7,11 |
| 85 | 85 | L: 5,17 |
| 88 | 22 | L: 11,17 |
| 89 | 89 | L: 89 |
| 92 | 23 | L: 17,23 |
| 93 | 93 | L: 3,31 |
| 97 | 97 | L: 17,97 |
| 101 | 101 | L: 101 |
| 104 | 26 | L: 2,13 |
| 105 | 105 | L: 3,5,7,17 |
| 109 | 109 | L: 17,109 |
| 113 | 113 | L: 17,113 |
| 120 | 30 | L: 3,5 |
| 124 | 31 | L: 17,31 |
| 129 | 129 | L: 3,17 |
| 133 | 133 | L: 7,17 |
| 136 | 34 | L: 2 |
| 137 | 137 | L: 137 |
| 140 | 35 | L: 5,7 |
| 141 | 141 | L: 3,17 |
| 145 | 145 | L: 5,29 |
| 149 | 149 | S |
| 152 | 38 | S |
| 156 | 39 | L: 3,13,17 |
| 157 | 157 | R |
| 161 | 161 | L: 7,23 |
| 165 | 165 | L: 3,5,11,17 |
| 168 | 42 | L: 2,3,7 |
| 172 | 43 | S |
| 173 | 173 | L: 17,173 |
| 177 | 177 | L: 3,17 |
| 181 | 181 | L: 17,181 |
| 184 | 46 | L: 17,23 |
| 185 | 185 | L: 5,37 |
| 188 | 47 | S |
| 193 | 193 | L: 17,193 |
| 197 | 197 | L: 17,197 |
| 201 | 201 | L: 3,17 |
| 204 | 51 | L: 3,17 |
| 205 | 205 | L: 5,41 |
| 209 | 209 | L: 11,17 |
| 213 | 213 | L: 3,71 |
| 217 | 217 | L: 7,31 |
| 220 | 55 | L: 5,11 |
| 221 | 221 | L: 13 |
| 229 | 229 | L: 229 |
| 232 | 58 | L: 2,17,29 |
| 233 | 233 | L: 17,233 |
| 236 | 59 | S |
| 237 | 237 | L: 3,79 |
| 241 | 241 | L: 17,241 |
| 248 | 62 | L: 17,31 |
| 249 | 249 | L: 3,17 |
| 253 | 253 | L: 11,23 |
| 257 | 257 | L: 257 |
| 264 | 66 | L: 2,3,11 |
| 265 | 265 | L: 5,17 |
| 268 | 67 | S |
| 269 | 269 | L: 17,269 |
| 273 | 273 | L: 3,7,13 |
| 277 | 277 | L: 17,277 |
| 280 | 70 | L: 5,7 |
| 281 | 281 | S |
| 284 | 71 | L: 17,71 |
| 285 | 285 | L: 3,5 |
| 293 | 293 | R |
| 296 | 74 | L: 2,17,37 |
| 301 | 301 | L: 7,17 |
| 305 | 305 | L: 5,61 |
| 309 | 309 | L: 3,17 |
| 312 | 78 | L: 3,13,17 |
| 313 | 313 | L: 17,313 |
| 316 | 79 | L: 17,79 |
| 317 | 317 | L: 17,317 |
| 321 | 321 | L: 3,107 |
| 328 | 82 | L: 2,17,41 |
| 329 | 329 | L: 7,17 |
| 332 | 83 | S |
| 337 | 337 | L: 17,337 |
| 341 | 341 | L: 11,31 |
| 344 | 86 | R |
| 345 | 345 | L: 3,5,17,23 |
| 348 | 87 | L: 3,29 |
| 349 | 349 | R |
| 353 | 353 | R |
| 357 | 357 | L: 3,7 |
| 364 | 91 | L: 7,13,17 |
| 365 | 365 | L: 5,73 |
| 373 | 373 | L: 373 |
| 376 | 94 | S |
| 377 | 377 | L: 13,17,29 |
| 380 | 95 | L: 5,17 |
| 381 | 381 | L: 3,17 |
| 385 | 385 | L: 5,7,11,17 |
| 389 | 389 | L: 389 |
| 393 | 393 | L: 3,131 |
| 397 | 397 | L: 17,397 |
| 401 | 401 | L: 17,401 |
| 408 | 102 | L: 3,17 |
| 409 | 409 | R |
| 412 | 103 | R |
| 413 | 413 | L: 7,17 |
| 417 | 417 | L: 3,139 |
| 421 | 421 | L: 421 |
| 424 | 106 | L: 2 |
| 428 | 107 | L: 17,107 |
| 429 | 429 | L: 3,11,13 |
| 433 | 433 | L: 433 |
| 437 | 437 | L: 17,23 |
| 440 | 110 | L: 5,11 |
| 444 | 111 | L: 3,37 |
| 445 | 445 | L: 5,17,89 |
| 449 | 449 | L: 17,449 |
| 453 | 453 | L: 3,17 |
| 456 | 114 | L: 2,3,17 |
| 457 | 457 | L: 457 |
| 460 | 115 | L: 5,23 |
| 461 | 461 | R |
| 465 | 465 | L: 3,5,17,31 |
| 469 | 469 | L: 7,17 |
| 472 | 118 | R |
| 473 | 473 | L: 11,17 |
| 476 | 119 | L: 7,17 |
| 481 | 481 | L: 13,17,37 |
| 485 | 485 | L: 5,97 |
| 488 | 122 | L: 2,17,61 |
| 489 | 489 | L: 3,163 |
| 492 | 123 | L: 3,41 |
| 493 | 493 | L: 17,29 |
| 497 | 497 | L: 7,71 |
| 501 | 501 | L: 3,167 |
| 505 | 505 | L: 5,17,101 |
| 508 | 127 | R |
| 509 | 509 | S |
| 517 | 517 | L: 11,17 |
| 520 | 130 | L: 2,5,13,17 |
| 521 | 521 | L: 17,521 |
| 524 | 131 | L: 17,131 |
| 533 | 533 | L: 13,17,41 |
| 536 | 134 | S |
| 537 | 537 | L: 3,17 |
| 541 | 541 | L: 17,541 |
| 545 | 545 | L: 5,109 |
| 552 | 138 | L: 2,3,23 |
| 553 | 553 | L: 7,79 |
| 556 | 139 | L: 17,139 |
| 557 | 557 | L: 557 |
| 561 | 561 | L: 3,11 |
| 565 | 565 | L: 5,113 |
| 568 | 142 | L: 17,71 |
| 569 | 569 | R |
| 572 | 143 | L: 11,13,17 |
| 573 | 573 | L: 3,17 |
| 577 | 577 | L: 577 |
| 581 | 581 | L: 7,17 |
| 584 | 146 | L: 2,17,73 |
| 589 | 589 | L: 17,31 |
| 593 | 593 | S |
| 597 | 597 | L: 3,199 |
| 601 | 601 | L: 17,601 |
| 604 | 151 | S |
| 609 | 609 | L: 3,7,17,29 |
| 613 | 613 | S |
| 616 | 154 | L: 2,7,11 |
| 617 | 617 | L: 17,617 |
| 620 | 155 | L: 5,31 |
| 629 | 629 | L: 17,37 |
| 632 | 158 | L: 17,79 |
| 633 | 633 | L: 3,211 |
| 636 | 159 | L: 3,17 |
| 641 | 641 | L: 17,641 |
| 645 | 645 | L: 3,5 |
| 649 | 649 | L: 11,17 |
| 652 | 163 | L: 17,163 |
| 653 | 653 | L: 17,653 |
| 661 | 661 | R |
| 664 | 166 | R |
| 665 | 665 | L: 5,7 |
| 668 | 167 | L: 17,167 |
| 669 | 669 | L: 3,17 |
| 673 | 673 | L: 17,673 |
| 677 | 677 | L: 17,677 |
| 680 | 170 | L: 2,5,17 |
| 681 | 681 | L: 3,227 |
| 685 | 685 | L: 5,17,137 |
| 689 | 689 | L: 13 |
| 696 | 174 | L: 3,29 |
| 697 | 697 | L: 17,41 |
| 701 | 701 | L: 701 |
| 705 | 705 | L: 3,5 |
| 709 | 709 | L: 17,709 |
| 712 | 178 | L: 2,89 |
| 713 | 713 | L: 23,31 |
| 716 | 179 | S |
| 717 | 717 | L: 3,17 |
| 721 | 721 | L: 7,17 |
| 728 | 182 | L: 7,13,17 |
| 732 | 183 | L: 3,61 |
| 733 | 733 | S |
| 737 | 737 | L: 11,17 |
| 741 | 741 | L: 3,13,17 |
| 744 | 186 | L: 2,3,31 |
| 745 | 745 | L: 5,17 |
| 748 | 187 | L: 11,17 |
| 749 | 749 | L: 7,107 |
| 753 | 753 | L: 3,17 |
| 757 | 757 | L: 757 |
| 760 | 190 | L: 5,17 |
| 761 | 761 | L: 761 |
| 764 | 191 | S |
| 769 | 769 | L: 769 |
| 773 | 773 | L: 773 |
| 776 | 194 | L: 2,17,97 |
| 777 | 777 | L: 3,7,17,37 |
| 780 | 195 | L: 3,5,13 |
| 781 | 781 | L: 11,71 |
| 785 | 785 | L: 5,17 |
| 789 | 789 | L: 3,17 |
| 793 | 793 | L: 13,17,61 |
| 796 | 199 | L: 17,199 |
| 797 | 797 | S |
| 805 | 805 | L: 5,7,17,23 |
| 808 | 202 | L: 2,101 |
| 809 | 809 | L: 17,809 |
| 812 | 203 | L: 7,29 |
| 813 | 813 | L: 3,17 |
| 817 | 817 | S |
| 821 | 821 | L: 17,821 |
| 824 | 206 | R |
| 829 | 829 | R |
| 840 | 210 | L: 2,3,5,7,17 |
| 844 | 211 | L: 17,211 |
| 849 | 849 | L: 3,283 |
| 853 | 853 | L: 17,853 |
| 856 | 214 | L: 17,107 |
| 857 | 857 | L: 17,857 |
| 860 | 215 | L: 5,17 |
| 861 | 861 | L: 3,7,17,41 |
| 865 | 865 | L: 5,173 |
| 869 | 869 | L: 11,79 |
| 872 | 218 | L: 2,17,109 |
| 876 | 219 | L: 3,73 |
| 877 | 877 | L: 17,877 |
| 881 | 881 | L: 17,881 |
| 885 | 885 | L: 3,5 |
| 888 | 222 | L: 3,37 |
| 889 | 889 | L: 7,17 |
| 892 | 223 | S |
| 893 | 893 | S |
| 897 | 897 | L: 3,13,23 |
| 901 | 901 | S |
| 904 | 226 | L: 2,17,113 |
| 905 | 905 | L: 5,181 |
| 908 | 227 | L: 17,227 |
| 913 | 913 | L: 11,17 |
| 917 | 917 | L: 7,131 |
| 920 | 230 | L: 5,23 |
| 921 | 921 | L: 3,17 |
| 924 | 231 | L: 3,7,11,17 |
| 929 | 929 | L: 17,929 |
| 933 | 933 | L: 3,311 |
| 937 | 937 | R |
| 940 | 235 | L: 5,17 |
| 941 | 941 | L: 17,941 |
| 949 | 949 | L: 13,17,73 |
| 952 | 238 | L: 7,17 |
| 953 | 953 | L: 953 |
| 956 | 239 | S |
| 957 | 957 | L: 3,11,17,29 |
| 965 | 965 | L: 5,193 |
| 969 | 969 | L: 3,17 |
| 973 | 973 | L: 7,139 |
| 977 | 977 | S |
| 984 | 246 | L: 3,41 |
| 985 | 985 | L: 5,197 |
| 988 | 247 | L: 13 |
| 989 | 989 | L: 17,23 |
| 993 | 993 | L: 3,17 |
| 997 | 997 | L: 17,997 |
| 1001 | 1001 | L: 7,11,13 |
| 1004 | 251 | R |
| 1005 | 1005 | L: 3,5 |
| 1009 | 1009 | L: 17,1009 |
| 1013 | 1013 | L: 17,1013 |
| 1016 | 254 | S |
| 1020 | 255 | L: 3,5 |
| 1021 | 1021 | L: 1021 |
| 1032 | 258 | L: 2,3,17 |
| 1033 | 1033 | L: 1033 |
| 1036 | 259 | L: 7,37 |
| 1037 | 1037 | L: 17,61 |
| 1041 | 1041 | L: 3,347 |
| 1045 | 1045 | L: 5,11 |
| 1048 | 262 | L: 17,131 |
| 1049 | 1049 | L: 17,1049 |
| 1052 | 263 | R |
| 1057 | 1057 | L: 7,17 |
| 1061 | 1061 | L: 17,1061 |
| 1064 | 266 | L: 2,7,17 |
| 1065 | 1065 | L: 3,5,17,71 |
| 1068 | 267 | L: 3,17,89 |
| 1069 | 1069 | L: 1069 |
| 1073 | 1073 | L: 29,37 |
| 1077 | 1077 | L: 3,17 |
| 1081 | 1081 | L: 17,23 |
| 1084 | 271 | S |
| 1085 | 1085 | L: 5,7,17,31 |
| 1093 | 1093 | L: 17,1093 |
| 1096 | 274 | L: 2,137 |
| 1097 | 1097 | R |
| 1101 | 1101 | L: 3,367 |
| 1105 | 1105 | L: 5,13,17 |
| 1109 | 1109 | L: 1109 |
| 1112 | 278 | L: 17,139 |
| 1113 | 1113 | L: 3,7 |
| 1117 | 1117 | L: 17,1117 |
| 1121 | 1121 | S |
| 1128 | 282 | L: 2,3,17 |
| 1129 | 1129 | L: 17,1129 |
| 1132 | 283 | L: 17,283 |
| 1133 | 1133 | L: 11,17 |
| 1137 | 1137 | L: 3,379 |
| 1141 | 1141 | L: 7,163 |
| 1144 | 286 | L: 11,13,17 |
| 1145 | 1145 | L: 5,17,229 |
| 1148 | 287 | L: 7,41 |
| 1149 | 1149 | L: 3,17 |
| 1153 | 1153 | L: 17,1153 |
| 1157 | 1157 | L: 13,89 |
| 1160 | 290 | L: 2,5,29 |
| 1164 | 291 | L: 3,97 |
| 1165 | 1165 | L: 5,233 |
| 1169 | 1169 | L: 7,167 |
| 1173 | 1173 | L: 3,23 |
| 1177 | 1177 | L: 11,107 |
| 1180 | 295 | L: 5,17 |
| 1181 | 1181 | L: 1181 |
| 1185 | 1185 | L: 3,5,17,79 |
| 1189 | 1189 | L: 29,41 |
| 1192 | 298 | L: 2 |
| 1193 | 1193 | L: 17,1193 |
| 1196 | 299 | L: 13,17,23 |
| 1201 | 1201 | L: 17,1201 |
| 1205 | 1205 | L: 5,241 |
| 1208 | 302 | R |
| 1209 | 1209 | L: 3,13,31 |
| 1212 | 303 | L: 3,17,101 |
| 1213 | 1213 | L: 17,1213 |
| 1217 | 1217 | L: 17,1217 |
| 1221 | 1221 | L: 3,11,17,37 |
| 1228 | 307 | S |
| 1229 | 1229 | L: 17,1229 |
| 1237 | 1237 | S |
| 1240 | 310 | L: 5,31 |
| 1241 | 1241 | L: 17,73 |
| 1244 | 311 | L: 17,311 |
| 1245 | 1245 | L: 3,5 |
| 1249 | 1249 | L: 1249 |
| 1253 | 1253 | L: 7,17 |
| 1256 | 314 | L: 2 |
| 1257 | 1257 | L: 3,419 |
| 1261 | 1261 | L: 13,17,97 |
| 1265 | 1265 | L: 5,11,17,23 |
| 1272 | 318 | L: 3,17 |
| 1273 | 1273 | R |
| 1276 | 319 | L: 11,29 |
| 1277 | 1277 | L: 1277 |
| 1281 | 1281 | L: 3,7,17,61 |
| 1285 | 1285 | L: 5,17,257 |
| 1288 | 322 | L: 2,7,23 |
| 1289 | 1289 | L: 17,1289 |
| 1292 | 323 | S |
| 1293 | 1293 | L: 3,431 |
| 1297 | 1297 | L: 17,1297 |
| 1301 | 1301 | L: 1301 |
| 1304 | 326 | L: 17,163 |
| 1308 | 327 | L: 3,109 |
| 1309 | 1309 | L: 7,11 |
| 1313 | 1313 | L: 13,101 |
| 1317 | 1317 | L: 3,439 |
| 1320 | 330 | L: 2,3,5,11,17 |
| 1321 | 1321 | L: 17,1321 |
| 1324 | 331 | S |
| 1329 | 1329 | L: 3,17 |
| 1333 | 1333 | L: 17,31 |
| 1336 | 334 | L: 17,167 |
| 1337 | 1337 | L: 7,17 |
| 1340 | 335 | L: 5,17 |
| 1345 | 1345 | L: 5,269 |
| 1349 | 1349 | L: 17,71 |
| 1353 | 1353 | L: 3,11,17,41 |
| 1356 | 339 | L: 3,113 |
| 1357 | 1357 | L: 17,23 |
| 1361 | 1361 | R |
| 1365 | 1365 | L: 3,5,7,13,17 |
| 1373 | 1373 | L: 1373 |
| 1381 | 1381 | S |
| 1384 | 346 | L: 2,17,173 |
| 1385 | 1385 | L: 5,277 |
| 1388 | 347 | L: 17,347 |
| 1389 | 1389 | L: 3,17 |
| 1393 | 1393 | L: 7,199 |
| 1397 | 1397 | L: 11,17 |
| 1401 | 1401 | L: 3,17 |
| 1405 | 1405 | L: 5,17 |
| 1409 | 1409 | R |
| 1416 | 354 | L: 2,3,17 |
| 1417 | 1417 | L: 13,17,109 |
| 1420 | 355 | L: 5,71 |
| 1429 | 1429 | L: 1429 |
| 1432 | 358 | S |
| 1433 | 1433 | L: 17,1433 |
| 1436 | 359 | S |
| 1437 | 1437 | L: 3,479 |
| 1441 | 1441 | L: 11,131 |
| 1448 | 362 | L: 2,17,181 |
| 1453 | 1453 | S |
| 1457 | 1457 | L: 17,31 |
| 1461 | 1461 | L: 3,487 |
| 1464 | 366 | L: 3,61 |
| 1465 | 1465 | L: 5,17 |
| 1468 | 367 | L: 17,367 |
| 1469 | 1469 | L: 13,17,113 |
| 1473 | 1473 | L: 3,17 |
| 1477 | 1477 | L: 7,211 |
| 1480 | 370 | L: 2,5,37 |
| 1481 | 1481 | L: 1481 |
| 1484 | 371 | L: 7,17 |
| 1489 | 1489 | L: 17,1489 |
| 1493 | 1493 | L: 17,1493 |
| 1496 | 374 | L: 11,17 |
| 1497 | 1497 | L: 3,499 |
| 1501 | 1501 | L: 17,79 |
| 1505 | 1505 | L: 5,7 |
| 1509 | 1509 | L: 3,503 |
| 1513 | 1513 | L: 89 |
| 1516 | 379 | L: 17,379 |
| 1517 | 1517 | L: 37,41 |
| 1528 | 382 | S |
| 1529 | 1529 | L: 11,139 |
| 1532 | 383 | R |
| 1533 | 1533 | L: 3,7,17,73 |
| 1537 | 1537 | L: 17,29 |
| 1541 | 1541 | L: 17,23 |
| 1544 | 386 | L: 2,17,193 |
| 1545 | 1545 | L: 3,5 |
| 1549 | 1549 | L: 1549 |
| 1553 | 1553 | L: 17,1553 |
| 1560 | 390 | L: 3,5,13 |
| 1561 | 1561 | L: 7,17 |
| 1564 | 391 | L: 17,23 |
| 1565 | 1565 | L: 5,313 |
| 1569 | 1569 | L: 3,17 |
| 1576 | 394 | L: 2,17,197 |
| 1577 | 1577 | S |
| 1580 | 395 | L: 5,79 |
| 1581 | 1581 | L: 3,31 |
| 1585 | 1585 | L: 5,317 |
| 1589 | 1589 | L: 7,227 |
| 1592 | 398 | L: 17,199 |
| 1596 | 399 | L: 3,7 |
| 1597 | 1597 | S |
| 1601 | 1601 | L: 17,1601 |
| 1605 | 1605 | L: 3,5,17,107 |
| 1608 | 402 | L: 2,3,17 |
| 1609 | 1609 | L: 17,1609 |
| 1612 | 403 | L: 13,17,31 |
| 1613 | 1613 | L: 1613 |
| 1621 | 1621 | L: 17,1621 |
| 1624 | 406 | L: 7,29 |
| 1628 | 407 | L: 11,37 |
| 1633 | 1633 | L: 23,71 |
| 1637 | 1637 | L: 17,1637 |
| 1640 | 410 | L: 2,5,41 |
| 1641 | 1641 | L: 3,547 |
| 1644 | 411 | L: 3,17,137 |
| 1645 | 1645 | L: 5,7 |
| 1649 | 1649 | L: 17,97 |
| 1653 | 1653 | L: 3,29 |
| 1657 | 1657 | L: 1657 |
| 1660 | 415 | L: 5,17 |
| 1661 | 1661 | L: 11,17 |
| 1669 | 1669 | L: 17,1669 |
| 1672 | 418 | L: 2,11,17 |
| 1673 | 1673 | L: 7,17 |
| 1676 | 419 | L: 17,419 |
| 1677 | 1677 | L: 3,13,17 |
| 1685 | 1685 | L: 5,337 |
| 1688 | 422 | L: 17,211 |
| 1689 | 1689 | L: 3,17 |
| 1693 | 1693 | L: 17,1693 |
| 1697 | 1697 | L: 17,1697 |
| 1704 | 426 | L: 2,3,71 |
| 1705 | 1705 | L: 5,11,17,31 |
| 1708 | 427 | L: 7,61 |
| 1709 | 1709 | S |
| 1713 | 1713 | L: 3,571 |
| 1717 | 1717 | L: 101 |
| 1720 | 430 | L: 5,17 |
| 1721 | 1721 | R |
| 1724 | 431 | L: 17,431 |
| 1729 | 1729 | L: 7,13,17 |
| 1733 | 1733 | S |
| 1736 | 434 | L: 2,7,31 |
| 1740 | 435 | L: 3,5,17,29 |
| 1741 | 1741 | L: 17,1741 |
| 1745 | 1745 | L: 5,17 |
| 1749 | 1749 | L: 3,11 |
| 1752 | 438 | L: 3,73 |
| 1753 | 1753 | S |
| 1756 | 439 | L: 17,439 |
| 1757 | 1757 | L: 7,17 |
| 1761 | 1761 | L: 3,17 |
| 1765 | 1765 | L: 5,17 |
| 1768 | 442 | L: 2,13 |
| 1769 | 1769 | L: 29,61 |
| 1772 | 443 | R |
| 1777 | 1777 | S |
| 1781 | 1781 | L: 13,137 |
| 1784 | 446 | S |
| 1785 | 1785 | L: 3,5,7,17 |
| 1788 | 447 | L: 3,17 |
| 1789 | 1789 | L: 1789 |
| 1793 | 1793 | L: 11,163 |
| 1797 | 1797 | L: 3,17 |
| 1801 | 1801 | L: 1801 |
| 1804 | 451 | L: 11,41 |
| 1816 | 454 | L: 17,227 |
| 1817 | 1817 | L: 23,79 |
| 1820 | 455 | L: 5,7,13 |
| 1821 | 1821 | L: 3,607 |
| 1829 | 1829 | L: 17,31 |
| 1832 | 458 | L: 2,229 |
| 1833 | 1833 | L: 3,13,17 |
| 1837 | 1837 | L: 11,167 |
| 1841 | 1841 | L: 7,17 |
| 1848 | 462 | L: 3,7,11,17 |
| 1852 | 463 | S |
| 1853 | 1853 | L: 17,109 |
| 1857 | 1857 | L: 3,619 |
| 1861 | 1861 | R |
| 1864 | 466 | L: 2,17,233 |
| 1865 | 1865 | L: 5,17,373 |
| 1868 | 467 | S |
| 1869 | 1869 | L: 3,7,89 |
| 1873 | 1873 | L: 17,1873 |
| 1877 | 1877 | L: 17,1877 |
| 1880 | 470 | L: 5,17 |
| 1884 | 471 | L: 3,17 |
| 1885 | 1885 | L: 5,13,29 |
| 1889 | 1889 | L: 1889 |
| 1893 | 1893 | L: 3,17 |
| 1896 | 474 | L: 2,3,79 |
| 1897 | 1897 | L: 7,17 |
| 1901 | 1901 | L: 17,1901 |
| 1905 | 1905 | L: 3,5 |
| 1909 | 1909 | L: 17,23 |
| 1912 | 478 | S |
| 1913 | 1913 | L: 1913 |
| 1916 | 479 | L: 17,479 |
| 1921 | 1921 | L: 17,113 |
| 1928 | 482 | L: 2,17,241 |
| 1929 | 1929 | L: 3,643 |
| 1932 | 483 | L: 3,7,17,23 |
| 1933 | 1933 | L: 17,1933 |
| 1937 | 1937 | L: 13 |
| 1941 | 1941 | L: 3,17 |
| 1945 | 1945 | L: 5,17,389 |
| 1948 | 487 | L: 17,487 |
| 1949 | 1949 | L: 17,1949 |
| 1957 | 1957 | S |
| 1961 | 1961 | L: 17,37 |
| 1964 | 491 | R |
| 1965 | 1965 | L: 3,5,17,131 |
| 1969 | 1969 | L: 11,17 |
| 1973 | 1973 | L: 1973 |
| 1976 | 494 | L: 13 |
| 1977 | 1977 | L: 3,17 |
| 1981 | 1981 | L: 7,283 |
| 1985 | 1985 | L: 5,397 |
| 1992 | 498 | L: 2,3,17 |
| 1993 | 1993 | L: 1993 |
| 1996 | 499 | L: 17,499 |
| 1997 | 1997 | L: 1997 |


### Exhaustive bad-squareclass disk partitions

For each place, the two obstructed squareclasses have the same terminal disk partition. A row denotes a+p^k Z_p in the indicated t or reciprocal s chart. The final column is the unit of F(a) modulo8 at2, or its Legendre symbol at17. Values and valuations are computed exactly; all disks are stable at the thresholds in §6.4. The integral chart has total measure1 and the reciprocal chart total measure1/p. Prefix-freeness and these measures certify that the terminal disks cover their charts.


#### Place 2

| chart | a | k | v_p(F(a)) | unit class of F(a) |
| --- | --- | --- | --- | --- |
| s | 0 | 3 | 0 | 1 |
| s | 4 | 3 | 0 | 1 |
| s | 2 | 3 | 0 | 1 |
| s | 6 | 3 | 0 | 1 |
| t | 0 | 5 | 2 | 3 |
| t | 16 | 5 | 2 | 3 |
| t | 8 | 5 | 2 | 3 |
| t | 24 | 5 | 2 | 3 |
| t | 4 | 5 | 2 | 7 |
| t | 20 | 5 | 2 | 7 |
| t | 12 | 5 | 2 | 7 |
| t | 28 | 5 | 2 | 7 |
| t | 3 | 5 | 2 | 1 |
| t | 19 | 5 | 2 | 1 |
| t | 11 | 5 | 2 | 1 |
| t | 27 | 5 | 2 | 1 |
| t | 7 | 5 | 2 | 5 |
| t | 23 | 5 | 2 | 5 |
| t | 15 | 5 | 2 | 5 |
| t | 31 | 5 | 2 | 5 |
| t | 1 | 6 | 3 | 3 |
| t | 33 | 6 | 3 | 3 |
| t | 17 | 6 | 3 | 3 |
| t | 49 | 6 | 3 | 3 |
| t | 9 | 6 | 3 | 7 |
| t | 41 | 6 | 3 | 7 |
| t | 25 | 6 | 3 | 7 |
| t | 57 | 6 | 3 | 7 |
| t | 5 | 6 | 3 | 3 |
| t | 37 | 6 | 3 | 3 |
| t | 21 | 6 | 3 | 3 |
| t | 53 | 6 | 3 | 3 |
| t | 13 | 6 | 3 | 7 |
| t | 45 | 6 | 3 | 7 |
| t | 29 | 6 | 3 | 7 |
| t | 61 | 6 | 3 | 7 |
| t | 2 | 7 | 4 | 5 |
| t | 66 | 7 | 4 | 5 |
| t | 34 | 7 | 4 | 5 |
| t | 98 | 7 | 4 | 5 |
| t | 18 | 7 | 4 | 1 |
| t | 82 | 7 | 4 | 1 |
| t | 50 | 7 | 4 | 1 |
| t | 114 | 7 | 4 | 1 |
| t | 10 | 7 | 4 | 7 |
| t | 74 | 7 | 4 | 7 |
| t | 42 | 7 | 4 | 7 |
| t | 106 | 7 | 4 | 7 |
| t | 26 | 7 | 4 | 3 |
| t | 90 | 7 | 4 | 3 |
| t | 58 | 7 | 4 | 3 |
| t | 122 | 7 | 4 | 3 |
| t | 6 | 7 | 4 | 5 |
| t | 70 | 7 | 4 | 5 |
| t | 38 | 7 | 4 | 5 |
| t | 102 | 7 | 4 | 5 |
| t | 22 | 7 | 4 | 1 |
| t | 86 | 7 | 4 | 1 |
| t | 54 | 7 | 4 | 1 |
| t | 118 | 7 | 4 | 1 |
| t | 14 | 7 | 4 | 3 |
| t | 78 | 7 | 4 | 3 |
| t | 46 | 7 | 4 | 3 |
| t | 110 | 7 | 4 | 3 |
| t | 30 | 7 | 4 | 7 |
| t | 94 | 7 | 4 | 7 |
| t | 62 | 7 | 4 | 7 |
| t | 126 | 7 | 4 | 7 |


#### Place 17

| chart | a | k | v_p(F(a)) | unit class of F(a) |
| --- | --- | --- | --- | --- |
| s | 0 | 1 | 0 | 1 |
| t | 0 | 1 | 0 | 1 |
| t | 1 | 1 | 0 | 1 |
| t | 2 | 1 | 0 | 1 |
| t | 3 | 1 | 0 | 1 |
| t | 5 | 1 | 0 | 1 |
| t | 6 | 1 | 0 | 1 |
| t | 7 | 1 | 0 | 1 |
| t | 8 | 1 | 0 | 1 |
| t | 9 | 1 | 0 | 1 |
| t | 10 | 1 | 0 | 1 |
| t | 11 | 1 | 0 | 1 |
| t | 13 | 1 | 0 | 1 |
| t | 14 | 1 | 0 | 1 |
| t | 15 | 1 | 0 | 1 |
| t | 16 | 1 | 0 | 1 |
| t | 12 | 2 | 1 | 1 |
| t | 29 | 2 | 1 | 1 |
| t | 46 | 2 | 1 | 1 |
| t | 63 | 2 | 1 | 1 |
| t | 80 | 2 | 1 | 1 |
| t | 97 | 2 | 1 | 1 |
| t | 114 | 2 | 1 | 1 |
| t | 131 | 2 | 1 | 1 |
| t | 148 | 2 | 1 | 1 |
| t | 165 | 2 | 1 | 1 |
| t | 182 | 2 | 1 | 1 |
| t | 199 | 2 | 1 | 1 |
| t | 216 | 2 | 1 | 1 |
| t | 233 | 2 | 1 | 1 |
| t | 250 | 2 | 1 | 1 |
| t | 267 | 2 | 1 | 1 |
| t | 284 | 2 | 1 | 1 |
| t | 4 | 3 | 2 | 1 |
| t | 293 | 3 | 2 | 1 |
| t | 582 | 3 | 2 | 1 |
| t | 871 | 3 | 2 | 1 |
| t | 1160 | 3 | 2 | 1 |
| t | 1449 | 3 | 2 | 1 |
| t | 1738 | 3 | 2 | 1 |
| t | 2027 | 3 | 2 | 1 |
| t | 2316 | 3 | 2 | 1 |
| t | 2605 | 3 | 2 | 1 |
| t | 2894 | 3 | 2 | 1 |
| t | 3183 | 3 | 2 | 1 |
| t | 3472 | 3 | 2 | 1 |
| t | 3761 | 3 | 2 | 1 |
| t | 4050 | 3 | 2 | 1 |
| t | 4339 | 3 | 2 | 1 |
| t | 4628 | 3 | 2 | 1 |
| t | 21 | 3 | 2 | 1 |
| t | 310 | 3 | 2 | 1 |
| t | 599 | 3 | 2 | 1 |
| t | 888 | 3 | 2 | 1 |
| t | 1177 | 3 | 2 | 1 |
| t | 1466 | 3 | 2 | 1 |
| t | 1755 | 3 | 2 | 1 |
| t | 2044 | 3 | 2 | 1 |
| t | 2333 | 3 | 2 | 1 |
| t | 2622 | 3 | 2 | 1 |
| t | 2911 | 3 | 2 | 1 |
| t | 3200 | 3 | 2 | 1 |
| t | 3489 | 3 | 2 | 1 |
| t | 3778 | 3 | 2 | 1 |
| t | 4067 | 3 | 2 | 1 |
| t | 4356 | 3 | 2 | 1 |
| t | 4645 | 3 | 2 | 1 |
| t | 38 | 3 | 2 | 1 |
| t | 327 | 3 | 2 | 1 |
| t | 616 | 3 | 2 | 1 |
| t | 905 | 3 | 2 | 1 |
| t | 1194 | 3 | 2 | 1 |
| t | 1483 | 3 | 2 | 1 |
| t | 1772 | 3 | 2 | 1 |
| t | 2061 | 3 | 2 | 1 |
| t | 2350 | 3 | 2 | 1 |
| t | 2639 | 3 | 2 | 1 |
| t | 2928 | 3 | 2 | 1 |
| t | 3217 | 3 | 2 | 1 |
| t | 3506 | 3 | 2 | 1 |
| t | 3795 | 3 | 2 | 1 |
| t | 4084 | 3 | 2 | 1 |
| t | 4373 | 3 | 2 | 1 |
| t | 4662 | 3 | 2 | 1 |
| t | 55 | 3 | 2 | 1 |
| t | 344 | 3 | 2 | 1 |
| t | 633 | 3 | 2 | 1 |
| t | 922 | 3 | 2 | 1 |
| t | 1211 | 3 | 2 | 1 |
| t | 1500 | 3 | 2 | 1 |
| t | 1789 | 3 | 2 | 1 |
| t | 2078 | 3 | 2 | 1 |
| t | 2367 | 3 | 2 | 1 |
| t | 2656 | 3 | 2 | 1 |
| t | 2945 | 3 | 2 | 1 |
| t | 3234 | 3 | 2 | 1 |
| t | 3523 | 3 | 2 | 1 |
| t | 3812 | 3 | 2 | 1 |
| t | 4101 | 3 | 2 | 1 |
| t | 4390 | 3 | 2 | 1 |
| t | 4679 | 3 | 2 | 1 |
| t | 72 | 3 | 2 | 1 |
| t | 361 | 3 | 2 | 1 |
| t | 650 | 3 | 2 | 1 |
| t | 939 | 3 | 2 | 1 |
| t | 1228 | 3 | 2 | 1 |
| t | 1517 | 3 | 2 | 1 |
| t | 1806 | 3 | 2 | 1 |
| t | 2095 | 3 | 2 | 1 |
| t | 2384 | 3 | 2 | 1 |
| t | 2673 | 3 | 2 | 1 |
| t | 2962 | 3 | 2 | 1 |
| t | 3251 | 3 | 2 | 1 |
| t | 3540 | 3 | 2 | 1 |
| t | 3829 | 3 | 2 | 1 |
| t | 4118 | 3 | 2 | 1 |
| t | 4407 | 3 | 2 | 1 |
| t | 4696 | 3 | 2 | 1 |
| t | 89 | 3 | 2 | 1 |
| t | 378 | 3 | 2 | 1 |
| t | 667 | 3 | 2 | 1 |
| t | 956 | 3 | 2 | 1 |
| t | 1245 | 3 | 2 | 1 |
| t | 1534 | 3 | 2 | 1 |
| t | 1823 | 3 | 2 | 1 |
| t | 2112 | 3 | 2 | 1 |
| t | 2401 | 3 | 2 | 1 |
| t | 2690 | 3 | 2 | 1 |
| t | 2979 | 3 | 2 | 1 |
| t | 3268 | 3 | 2 | 1 |
| t | 3557 | 3 | 2 | 1 |
| t | 3846 | 3 | 2 | 1 |
| t | 4135 | 3 | 2 | 1 |
| t | 4424 | 3 | 2 | 1 |
| t | 4713 | 3 | 2 | 1 |
| t | 106 | 3 | 2 | 1 |
| t | 395 | 3 | 2 | 1 |
| t | 684 | 3 | 2 | 1 |
| t | 973 | 3 | 2 | 1 |
| t | 1262 | 3 | 2 | 1 |
| t | 1551 | 3 | 2 | 1 |
| t | 1840 | 3 | 2 | 1 |
| t | 2129 | 3 | 2 | 1 |
| t | 2418 | 3 | 2 | 1 |
| t | 2707 | 3 | 2 | 1 |
| t | 2996 | 3 | 2 | 1 |
| t | 3285 | 3 | 2 | 1 |
| t | 3574 | 3 | 2 | 1 |
| t | 3863 | 3 | 2 | 1 |
| t | 4152 | 3 | 2 | 1 |
| t | 4441 | 3 | 2 | 1 |
| t | 4730 | 3 | 2 | 1 |
| t | 123 | 3 | 2 | 1 |
| t | 412 | 3 | 2 | 1 |
| t | 701 | 3 | 2 | 1 |
| t | 990 | 3 | 2 | 1 |
| t | 1279 | 3 | 2 | 1 |
| t | 1568 | 3 | 2 | 1 |
| t | 1857 | 3 | 2 | 1 |
| t | 2146 | 3 | 2 | 1 |
| t | 2435 | 3 | 2 | 1 |
| t | 2724 | 3 | 2 | 1 |
| t | 3013 | 3 | 2 | 1 |
| t | 3302 | 3 | 2 | 1 |
| t | 3591 | 3 | 2 | 1 |
| t | 3880 | 3 | 2 | 1 |
| t | 4169 | 3 | 2 | 1 |
| t | 4458 | 3 | 2 | 1 |
| t | 4747 | 3 | 2 | 1 |
| t | 140 | 3 | 2 | 1 |
| t | 429 | 3 | 2 | 1 |
| t | 718 | 3 | 2 | 1 |
| t | 1007 | 3 | 2 | 1 |
| t | 1296 | 3 | 2 | 1 |
| t | 1585 | 3 | 2 | 1 |
| t | 1874 | 3 | 2 | 1 |
| t | 2163 | 3 | 2 | 1 |
| t | 2452 | 3 | 2 | 1 |
| t | 2741 | 3 | 2 | 1 |
| t | 3030 | 3 | 2 | 1 |
| t | 3319 | 3 | 2 | 1 |
| t | 3608 | 3 | 2 | 1 |
| t | 3897 | 3 | 2 | 1 |
| t | 4186 | 3 | 2 | 1 |
| t | 4475 | 3 | 2 | 1 |
| t | 4764 | 3 | 2 | 1 |
| t | 157 | 3 | 2 | 1 |
| t | 446 | 3 | 2 | 1 |
| t | 735 | 3 | 2 | 1 |
| t | 1024 | 3 | 2 | 1 |
| t | 1313 | 3 | 2 | 1 |
| t | 1602 | 3 | 2 | 1 |
| t | 1891 | 3 | 2 | 1 |
| t | 2180 | 3 | 2 | 1 |
| t | 2469 | 3 | 2 | 1 |
| t | 2758 | 3 | 2 | 1 |
| t | 3047 | 3 | 2 | 1 |
| t | 3336 | 3 | 2 | 1 |
| t | 3625 | 3 | 2 | 1 |
| t | 3914 | 3 | 2 | 1 |
| t | 4203 | 3 | 2 | 1 |
| t | 4492 | 3 | 2 | 1 |
| t | 4781 | 3 | 2 | 1 |
| t | 174 | 3 | 2 | 1 |
| t | 463 | 3 | 2 | 1 |
| t | 752 | 3 | 2 | 1 |
| t | 1041 | 3 | 2 | 1 |
| t | 1330 | 3 | 2 | 1 |
| t | 1619 | 3 | 2 | 1 |
| t | 1908 | 3 | 2 | 1 |
| t | 2197 | 3 | 2 | 1 |
| t | 2486 | 3 | 2 | 1 |
| t | 2775 | 3 | 2 | 1 |
| t | 3064 | 3 | 2 | 1 |
| t | 3353 | 3 | 2 | 1 |
| t | 3642 | 3 | 2 | 1 |
| t | 3931 | 3 | 2 | 1 |
| t | 4220 | 3 | 2 | 1 |
| t | 4509 | 3 | 2 | 1 |
| t | 4798 | 3 | 2 | 1 |
| t | 191 | 3 | 2 | 1 |
| t | 480 | 3 | 2 | 1 |
| t | 769 | 3 | 2 | 1 |
| t | 1058 | 3 | 2 | 1 |
| t | 1347 | 3 | 2 | 1 |
| t | 1636 | 3 | 2 | 1 |
| t | 1925 | 3 | 2 | 1 |
| t | 2214 | 3 | 2 | 1 |
| t | 2503 | 3 | 2 | 1 |
| t | 2792 | 3 | 2 | 1 |
| t | 3081 | 3 | 2 | 1 |
| t | 3370 | 3 | 2 | 1 |
| t | 3659 | 3 | 2 | 1 |
| t | 3948 | 3 | 2 | 1 |
| t | 4237 | 3 | 2 | 1 |
| t | 4526 | 3 | 2 | 1 |
| t | 4815 | 3 | 2 | 1 |
| t | 208 | 3 | 2 | 1 |
| t | 497 | 3 | 2 | 1 |
| t | 786 | 3 | 2 | 1 |
| t | 1075 | 3 | 2 | 1 |
| t | 1364 | 3 | 2 | 1 |
| t | 1653 | 3 | 2 | 1 |
| t | 1942 | 3 | 2 | 1 |
| t | 2231 | 3 | 2 | 1 |
| t | 2520 | 3 | 2 | 1 |
| t | 2809 | 3 | 2 | 1 |
| t | 3098 | 3 | 2 | 1 |
| t | 3387 | 3 | 2 | 1 |
| t | 3676 | 3 | 2 | 1 |
| t | 3965 | 3 | 2 | 1 |
| t | 4254 | 3 | 2 | 1 |
| t | 4543 | 3 | 2 | 1 |
| t | 4832 | 3 | 2 | 1 |
| t | 225 | 3 | 2 | 1 |
| t | 514 | 3 | 2 | 1 |
| t | 803 | 3 | 2 | 1 |
| t | 1092 | 3 | 2 | 1 |
| t | 1381 | 3 | 2 | 1 |
| t | 1670 | 3 | 2 | 1 |
| t | 1959 | 3 | 2 | 1 |
| t | 2248 | 3 | 2 | 1 |
| t | 2537 | 3 | 2 | 1 |
| t | 2826 | 3 | 2 | 1 |
| t | 3115 | 3 | 2 | 1 |
| t | 3404 | 3 | 2 | 1 |
| t | 3693 | 3 | 2 | 1 |
| t | 3982 | 3 | 2 | 1 |
| t | 4271 | 3 | 2 | 1 |
| t | 4560 | 3 | 2 | 1 |
| t | 4849 | 3 | 2 | 1 |
| t | 242 | 3 | 2 | 1 |
| t | 531 | 3 | 2 | 1 |
| t | 820 | 3 | 2 | 1 |
| t | 1109 | 3 | 2 | 1 |
| t | 1398 | 3 | 2 | 1 |
| t | 1687 | 3 | 2 | 1 |
| t | 1976 | 3 | 2 | 1 |
| t | 2265 | 3 | 2 | 1 |
| t | 2554 | 3 | 2 | 1 |
| t | 2843 | 3 | 2 | 1 |
| t | 3132 | 3 | 2 | 1 |
| t | 3421 | 3 | 2 | 1 |
| t | 3710 | 3 | 2 | 1 |
| t | 3999 | 3 | 2 | 1 |
| t | 4288 | 3 | 2 | 1 |
| t | 4577 | 3 | 2 | 1 |
| t | 4866 | 3 | 2 | 1 |
| t | 259 | 3 | 2 | 1 |
| t | 548 | 3 | 2 | 1 |
| t | 837 | 3 | 2 | 1 |
| t | 1126 | 3 | 2 | 1 |
| t | 1415 | 3 | 2 | 1 |
| t | 1704 | 3 | 2 | 1 |
| t | 1993 | 3 | 2 | 1 |
| t | 2282 | 3 | 2 | 1 |
| t | 2571 | 3 | 2 | 1 |
| t | 2860 | 3 | 2 | 1 |
| t | 3149 | 3 | 2 | 1 |
| t | 3438 | 3 | 2 | 1 |
| t | 3727 | 3 | 2 | 1 |
| t | 4016 | 3 | 2 | 1 |
| t | 4305 | 3 | 2 | 1 |
| t | 4594 | 3 | 2 | 1 |
| t | 4883 | 3 | 2 | 1 |
| t | 276 | 4 | 3 | 1 |
| t | 5189 | 4 | 3 | 1 |
| t | 10102 | 4 | 3 | 1 |
| t | 15015 | 4 | 3 | 1 |
| t | 19928 | 4 | 3 | 1 |
| t | 24841 | 4 | 3 | 1 |
| t | 29754 | 4 | 3 | 1 |
| t | 34667 | 4 | 3 | 1 |
| t | 39580 | 4 | 3 | 1 |
| t | 44493 | 4 | 3 | 1 |
| t | 49406 | 4 | 3 | 1 |
| t | 54319 | 4 | 3 | 1 |
| t | 59232 | 4 | 3 | 1 |
| t | 64145 | 4 | 3 | 1 |
| t | 69058 | 4 | 3 | 1 |
| t | 73971 | 4 | 3 | 1 |
| t | 78884 | 4 | 3 | 1 |
| t | 565 | 4 | 3 | 1 |
| t | 5478 | 4 | 3 | 1 |
| t | 10391 | 4 | 3 | 1 |
| t | 15304 | 4 | 3 | 1 |
| t | 20217 | 4 | 3 | 1 |
| t | 25130 | 4 | 3 | 1 |
| t | 30043 | 4 | 3 | 1 |
| t | 34956 | 4 | 3 | 1 |
| t | 39869 | 4 | 3 | 1 |
| t | 44782 | 4 | 3 | 1 |
| t | 49695 | 4 | 3 | 1 |
| t | 54608 | 4 | 3 | 1 |
| t | 59521 | 4 | 3 | 1 |
| t | 64434 | 4 | 3 | 1 |
| t | 69347 | 4 | 3 | 1 |
| t | 74260 | 4 | 3 | 1 |
| t | 79173 | 4 | 3 | 1 |
| t | 854 | 4 | 3 | 1 |
| t | 5767 | 4 | 3 | 1 |
| t | 10680 | 4 | 3 | 1 |
| t | 15593 | 4 | 3 | 1 |
| t | 20506 | 4 | 3 | 1 |
| t | 25419 | 4 | 3 | 1 |
| t | 30332 | 4 | 3 | 1 |
| t | 35245 | 4 | 3 | 1 |
| t | 40158 | 4 | 3 | 1 |
| t | 45071 | 4 | 3 | 1 |
| t | 49984 | 4 | 3 | 1 |
| t | 54897 | 4 | 3 | 1 |
| t | 59810 | 4 | 3 | 1 |
| t | 64723 | 4 | 3 | 1 |
| t | 69636 | 4 | 3 | 1 |
| t | 74549 | 4 | 3 | 1 |
| t | 79462 | 4 | 3 | 1 |
| t | 1143 | 4 | 3 | 1 |
| t | 6056 | 4 | 3 | 1 |
| t | 10969 | 4 | 3 | 1 |
| t | 15882 | 4 | 3 | 1 |
| t | 20795 | 4 | 3 | 1 |
| t | 25708 | 4 | 3 | 1 |
| t | 30621 | 4 | 3 | 1 |
| t | 35534 | 4 | 3 | 1 |
| t | 40447 | 4 | 3 | 1 |
| t | 45360 | 4 | 3 | 1 |
| t | 50273 | 4 | 3 | 1 |
| t | 55186 | 4 | 3 | 1 |
| t | 60099 | 4 | 3 | 1 |
| t | 65012 | 4 | 3 | 1 |
| t | 69925 | 4 | 3 | 1 |
| t | 74838 | 4 | 3 | 1 |
| t | 79751 | 4 | 3 | 1 |
| t | 1432 | 4 | 3 | 1 |
| t | 6345 | 4 | 3 | 1 |
| t | 11258 | 4 | 3 | 1 |
| t | 16171 | 4 | 3 | 1 |
| t | 21084 | 4 | 3 | 1 |
| t | 25997 | 4 | 3 | 1 |
| t | 30910 | 4 | 3 | 1 |
| t | 35823 | 4 | 3 | 1 |
| t | 40736 | 4 | 3 | 1 |
| t | 45649 | 4 | 3 | 1 |
| t | 50562 | 4 | 3 | 1 |
| t | 55475 | 4 | 3 | 1 |
| t | 60388 | 4 | 3 | 1 |
| t | 65301 | 4 | 3 | 1 |
| t | 70214 | 4 | 3 | 1 |
| t | 75127 | 4 | 3 | 1 |
| t | 80040 | 4 | 3 | 1 |
| t | 1721 | 4 | 3 | 1 |
| t | 6634 | 4 | 3 | 1 |
| t | 11547 | 4 | 3 | 1 |
| t | 16460 | 4 | 3 | 1 |
| t | 21373 | 4 | 3 | 1 |
| t | 26286 | 4 | 3 | 1 |
| t | 31199 | 4 | 3 | 1 |
| t | 36112 | 4 | 3 | 1 |
| t | 41025 | 4 | 3 | 1 |
| t | 45938 | 4 | 3 | 1 |
| t | 50851 | 4 | 3 | 1 |
| t | 55764 | 4 | 3 | 1 |
| t | 60677 | 4 | 3 | 1 |
| t | 65590 | 4 | 3 | 1 |
| t | 70503 | 4 | 3 | 1 |
| t | 75416 | 4 | 3 | 1 |
| t | 80329 | 4 | 3 | 1 |
| t | 2010 | 4 | 3 | 1 |
| t | 6923 | 4 | 3 | 1 |
| t | 11836 | 4 | 3 | 1 |
| t | 16749 | 4 | 3 | 1 |
| t | 21662 | 4 | 3 | 1 |
| t | 26575 | 4 | 3 | 1 |
| t | 31488 | 4 | 3 | 1 |
| t | 36401 | 4 | 3 | 1 |
| t | 41314 | 4 | 3 | 1 |
| t | 46227 | 4 | 3 | 1 |
| t | 51140 | 4 | 3 | 1 |
| t | 56053 | 4 | 3 | 1 |
| t | 60966 | 4 | 3 | 1 |
| t | 65879 | 4 | 3 | 1 |
| t | 70792 | 4 | 3 | 1 |
| t | 75705 | 4 | 3 | 1 |
| t | 80618 | 4 | 3 | 1 |
| t | 2299 | 4 | 3 | 1 |
| t | 7212 | 4 | 3 | 1 |
| t | 12125 | 4 | 3 | 1 |
| t | 17038 | 4 | 3 | 1 |
| t | 21951 | 4 | 3 | 1 |
| t | 26864 | 4 | 3 | 1 |
| t | 31777 | 4 | 3 | 1 |
| t | 36690 | 4 | 3 | 1 |
| t | 41603 | 4 | 3 | 1 |
| t | 46516 | 4 | 3 | 1 |
| t | 51429 | 4 | 3 | 1 |
| t | 56342 | 4 | 3 | 1 |
| t | 61255 | 4 | 3 | 1 |
| t | 66168 | 4 | 3 | 1 |
| t | 71081 | 4 | 3 | 1 |
| t | 75994 | 4 | 3 | 1 |
| t | 80907 | 4 | 3 | 1 |
| t | 2588 | 4 | 3 | 1 |
| t | 7501 | 4 | 3 | 1 |
| t | 12414 | 4 | 3 | 1 |
| t | 17327 | 4 | 3 | 1 |
| t | 22240 | 4 | 3 | 1 |
| t | 27153 | 4 | 3 | 1 |
| t | 32066 | 4 | 3 | 1 |
| t | 36979 | 4 | 3 | 1 |
| t | 41892 | 4 | 3 | 1 |
| t | 46805 | 4 | 3 | 1 |
| t | 51718 | 4 | 3 | 1 |
| t | 56631 | 4 | 3 | 1 |
| t | 61544 | 4 | 3 | 1 |
| t | 66457 | 4 | 3 | 1 |
| t | 71370 | 4 | 3 | 1 |
| t | 76283 | 4 | 3 | 1 |
| t | 81196 | 4 | 3 | 1 |
| t | 2877 | 4 | 3 | 1 |
| t | 7790 | 4 | 3 | 1 |
| t | 12703 | 4 | 3 | 1 |
| t | 17616 | 4 | 3 | 1 |
| t | 22529 | 4 | 3 | 1 |
| t | 27442 | 4 | 3 | 1 |
| t | 32355 | 4 | 3 | 1 |
| t | 37268 | 4 | 3 | 1 |
| t | 42181 | 4 | 3 | 1 |
| t | 47094 | 4 | 3 | 1 |
| t | 52007 | 4 | 3 | 1 |
| t | 56920 | 4 | 3 | 1 |
| t | 61833 | 4 | 3 | 1 |
| t | 66746 | 4 | 3 | 1 |
| t | 71659 | 4 | 3 | 1 |
| t | 76572 | 4 | 3 | 1 |
| t | 81485 | 4 | 3 | 1 |
| t | 3166 | 4 | 3 | 1 |
| t | 8079 | 4 | 3 | 1 |
| t | 12992 | 4 | 3 | 1 |
| t | 17905 | 4 | 3 | 1 |
| t | 22818 | 4 | 3 | 1 |
| t | 27731 | 4 | 3 | 1 |
| t | 32644 | 4 | 3 | 1 |
| t | 37557 | 4 | 3 | 1 |
| t | 42470 | 4 | 3 | 1 |
| t | 47383 | 4 | 3 | 1 |
| t | 52296 | 4 | 3 | 1 |
| t | 57209 | 4 | 3 | 1 |
| t | 62122 | 4 | 3 | 1 |
| t | 67035 | 4 | 3 | 1 |
| t | 71948 | 4 | 3 | 1 |
| t | 76861 | 4 | 3 | 1 |
| t | 81774 | 4 | 3 | 1 |
| t | 3455 | 4 | 3 | 1 |
| t | 8368 | 4 | 3 | 1 |
| t | 13281 | 4 | 3 | 1 |
| t | 18194 | 4 | 3 | 1 |
| t | 23107 | 4 | 3 | 1 |
| t | 28020 | 4 | 3 | 1 |
| t | 32933 | 4 | 3 | 1 |
| t | 37846 | 4 | 3 | 1 |
| t | 42759 | 4 | 3 | 1 |
| t | 47672 | 4 | 3 | 1 |
| t | 52585 | 4 | 3 | 1 |
| t | 57498 | 4 | 3 | 1 |
| t | 62411 | 4 | 3 | 1 |
| t | 67324 | 4 | 3 | 1 |
| t | 72237 | 4 | 3 | 1 |
| t | 77150 | 4 | 3 | 1 |
| t | 82063 | 4 | 3 | 1 |
| t | 3744 | 4 | 3 | 1 |
| t | 8657 | 4 | 3 | 1 |
| t | 13570 | 4 | 3 | 1 |
| t | 18483 | 4 | 3 | 1 |
| t | 23396 | 4 | 3 | 1 |
| t | 28309 | 4 | 3 | 1 |
| t | 33222 | 4 | 3 | 1 |
| t | 38135 | 4 | 3 | 1 |
| t | 43048 | 4 | 3 | 1 |
| t | 47961 | 4 | 3 | 1 |
| t | 52874 | 4 | 3 | 1 |
| t | 57787 | 4 | 3 | 1 |
| t | 62700 | 4 | 3 | 1 |
| t | 67613 | 4 | 3 | 1 |
| t | 72526 | 4 | 3 | 1 |
| t | 77439 | 4 | 3 | 1 |
| t | 82352 | 4 | 3 | 1 |
| t | 4033 | 4 | 3 | 1 |
| t | 8946 | 4 | 3 | 1 |
| t | 13859 | 4 | 3 | 1 |
| t | 18772 | 4 | 3 | 1 |
| t | 23685 | 4 | 3 | 1 |
| t | 28598 | 4 | 3 | 1 |
| t | 33511 | 4 | 3 | 1 |
| t | 38424 | 4 | 3 | 1 |
| t | 43337 | 4 | 3 | 1 |
| t | 48250 | 4 | 3 | 1 |
| t | 53163 | 4 | 3 | 1 |
| t | 58076 | 4 | 3 | 1 |
| t | 62989 | 4 | 3 | 1 |
| t | 67902 | 4 | 3 | 1 |
| t | 72815 | 4 | 3 | 1 |
| t | 77728 | 4 | 3 | 1 |
| t | 82641 | 4 | 3 | 1 |
| t | 4322 | 4 | 3 | 1 |
| t | 9235 | 4 | 3 | 1 |
| t | 14148 | 4 | 3 | 1 |
| t | 19061 | 4 | 3 | 1 |
| t | 23974 | 4 | 3 | 1 |
| t | 28887 | 4 | 3 | 1 |
| t | 33800 | 4 | 3 | 1 |
| t | 38713 | 4 | 3 | 1 |
| t | 43626 | 4 | 3 | 1 |
| t | 48539 | 4 | 3 | 1 |
| t | 53452 | 4 | 3 | 1 |
| t | 58365 | 4 | 3 | 1 |
| t | 63278 | 4 | 3 | 1 |
| t | 68191 | 4 | 3 | 1 |
| t | 73104 | 4 | 3 | 1 |
| t | 78017 | 4 | 3 | 1 |
| t | 82930 | 4 | 3 | 1 |
| t | 4611 | 4 | 3 | 1 |
| t | 9524 | 4 | 3 | 1 |
| t | 14437 | 4 | 3 | 1 |
| t | 19350 | 4 | 3 | 1 |
| t | 24263 | 4 | 3 | 1 |
| t | 29176 | 4 | 3 | 1 |
| t | 34089 | 4 | 3 | 1 |
| t | 39002 | 4 | 3 | 1 |
| t | 43915 | 4 | 3 | 1 |
| t | 48828 | 4 | 3 | 1 |
| t | 53741 | 4 | 3 | 1 |
| t | 58654 | 4 | 3 | 1 |
| t | 63567 | 4 | 3 | 1 |
| t | 68480 | 4 | 3 | 1 |
| t | 73393 | 4 | 3 | 1 |
| t | 78306 | 4 | 3 | 1 |
| t | 83219 | 4 | 3 | 1 |
| t | 4900 | 4 | 3 | 1 |
| t | 9813 | 4 | 3 | 1 |
| t | 14726 | 4 | 3 | 1 |
| t | 19639 | 4 | 3 | 1 |
| t | 24552 | 4 | 3 | 1 |
| t | 29465 | 4 | 3 | 1 |
| t | 34378 | 4 | 3 | 1 |
| t | 39291 | 4 | 3 | 1 |
| t | 44204 | 4 | 3 | 1 |
| t | 49117 | 4 | 3 | 1 |
| t | 54030 | 4 | 3 | 1 |
| t | 58943 | 4 | 3 | 1 |
| t | 63856 | 4 | 3 | 1 |
| t | 68769 | 4 | 3 | 1 |
| t | 73682 | 4 | 3 | 1 |
| t | 78595 | 4 | 3 | 1 |
| t | 83508 | 4 | 3 | 1 |


## Annex G. Five halving certificates

For each quartic the retained arrays give x^(q^j) modf for j=1,2,3,4 in descending coefficient order. The gcd at j=2 is1; the fourth remainder isx.


~~~json
{"squarefree_twist":-409,"G":["26176/9","6691240/27"],"A_x":["-452863/47089","-32640/47089"],"split_prime":19,"sqrt_d_mod_prime":3,"quartic_coefficients_mod_p":[1,9,15,17,16],"frobenius_residues":[[13,2,9,0],[14,12,1,10],[11,5,8,0],[1,0]],"gcd_at_p2":"1","irreducible":true,"G_x_squareclass":409}
~~~


~~~json
{"squarefree_twist":-353,"G":["29482913/5776","88769582465/438976"],"A_x":["-1689988207/114254721","-50956480/114254721"],"split_prime":59,"sqrt_d_mod_prime":1,"quartic_coefficients_mod_p":[1,45,5,25,36],"frobenius_residues":[[39,12,54,17],[10,37,50,14],[10,10,13,42],[1,0]],"gcd_at_p2":"1","irreducible":true,"G_x_squareclass":353}
~~~


~~~json
{"squarefree_twist":-281,"G":["42993","8054022"],"A_x":["137/25","-24/25"],"split_prime":3,"sqrt_d_mod_prime":1,"quartic_coefficients_mod_p":[1,1,1,1,1],"frobenius_residues":[[1,0,0,0],[2,2,2,2],[1,0,0],[1,0]],"gcd_at_p2":"1","irreducible":true,"G_x_squareclass":4777}
~~~


~~~json
{"squarefree_twist":901,"G":["202725","97416120"],"A_x":["9571/338","-255/338"],"split_prime":3,"sqrt_d_mod_prime":1,"quartic_coefficients_mod_p":[1,1,1,1,1],"frobenius_residues":[[1,0,0,0],[2,2,2,2],[1,0,0],[1,0]],"gcd_at_p2":"1","irreducible":true,"G_x_squareclass":901}
~~~


~~~json
{"squarefree_twist":323,"G":["581667054241/81812025","763153433540220086/739989766125"],"A_x":["101007094095573620153/52500624264241609","-5619965647361115960/52500624264241609"],"split_prime":7,"sqrt_d_mod_prime":1,"quartic_coefficients_mod_p":[1,2,0,4,4],"frobenius_residues":[[6,4,6],[3,6,0,5],[4,2,2,1],[1,0]],"gcd_at_p2":"1","irreducible":true,"G_x_squareclass":1}
~~~


The two modulo41 nonhalving certificates for d323 include every residue evaluation.


~~~json
{"target_x":"581667054241/81812025","prime":41,"quartic_coefficients":[1,9,26,40,40],"values_at_all_residues":[40,34,25,21,13,16,28,30,27,7,23,29,3,29,10,37,20,16,24,26,28,19,12,3,12,1,38,10,33,1,37,1,23,11,20,6,31,17,33,8,18]}
~~~


~~~json
{"target_x":"29534141025/6964321","prime":41,"quartic_coefficients":[1,16,1,21,40],"values_at_all_residues":[40,38,25,10,26,7,34,7,14,3,28,3,30,30,30,40,12,4,16,31,15,40,38,6,6,1,19,30,28,31,40,39,36,22,12,4,20,24,4,13,5]}
~~~


## Annex H. Independent executable certificate algorithms

These are the actually executed prepackaging scripts. Absolute audit paths will be replaced by package-relative paths in the separately rerun portable delivery. Their mathematical bodies are reproduced without omission.


### p06_fresh_arithmetic.py

~~~python
from pathlib import Path
from fractions import Fraction as Q
from math import gcd,isqrt,prod
from collections import defaultdict
from functools import lru_cache
import re,json,datetime
import sympy as sp

BASE=Path('/workspace/scratch/26bba572f9b0/audit_work')
SRC=(BASE/'records/p06_statement_only_input.tex').read_text()
polys={
2:[1,-48,-15808],3:[1,-24,-2772],5:[1,-12,-464],7:[1,-8,-180],
11:[1,4,-88,-668,-1272],13:[1,-4,-48],17:[1,2,-39,-176,-212],
19:[1,0,-32,-76,-48],23:[1,4,-18,-142,-351,-394,-175],
29:[1,2,-17,-66,-83,-32,-4],31:[1,4,-14,-94,-159,-98,-27],
41:[1,4,-8,-66,-120,-56,53,36,-16],
47:[1,4,2,-32,-135,-294,-424,-410,-268,-100,-19],
59:[1,4,0,-28,-84,-152,-202,-212,-176,-120,-68,-24,-11],
71:[1,4,-2,-38,-77,-26,111,148,1,-122,-70,30,40,4,-11]}

def polyev(p,t):
    out=Q(0)
    for c in polys[p]: out=out*t+c
    return out

@lru_cache(None)
def fac(n): return {int(p):int(e) for p,e in sp.factorint(abs(int(n))).items()}

def squareclass(n):
    n=Q(n)
    if not n:return 0
    return (-1 if n<0 else 1)*prod(p for p,e in fac(n.numerator*n.denominator).items() if e%2)

def isfund(d):
    if d in (0,1):return False
    if d%4==1:return all(e==1 for e in fac(d).values())
    return d%4==0 and (d//4)%4 in (2,3) and all(e==1 for e in fac(d//4).values())

def fund(d):
    s=squareclass(-d)
    disc=s if s%4==1 else 4*s
    f=isqrt(d//(-disc))
    assert -disc*f*f==d
    return -disc,f

@lru_cache(None)
def forms(d):
    ans=[]
    for a in range(1,isqrt(d//3)+2):
        for b in range(-a,a+1):
            if (b*b+d)%(4*a):continue
            c=(b*b+d)//(4*a)
            if a>c or gcd(gcd(a,b),c)!=1:continue
            if (abs(b)==a or a==c) and b<0:continue
            ans.append((a,b,c))
    return ans

def h(d):return len(forms(d))
def w(d):return 6 if d==3 else 4 if d==4 else 2

cm=[]
for p,t,ds,sc in re.findall(r'^(\d+) & \$(-?\d+)\$ & \$([^$]+)\$ & \$([^$]+)\$',SRC,re.M):
    cm.append({'p':int(p),'t':int(t),'ds':[-int(x) for x in ds.split(',')],
               'sc':0 if 'br' in sc else int(sc)})

points=[]
table=SRC.split('One rational abscissa')[1].split('\\bottomrule\\end{longtable}')[0]
for line in table.splitlines():
    vals=re.findall(r'\$([^$]+)\$',line)
    if len(vals)!=4 or not re.fullmatch(r'-?\d+',vals[0]):continue
    for a,b in (vals[:2],vals[2:]):
        b=b.replace('\\allowbreak{}','')
        points.append((int(a),Q(b)))

def valuation(n,p):
    n=Q(n)
    if n==0:raise ValueError('zero valuation')
    return fac(n.numerator).get(p,0)-fac(n.denominator).get(p,0)

def unit(n,p):
    n=Q(n); v=valuation(n,p)
    return n/(Q(p)**v),v

def resunit(n,mod):
    n=Q(n)
    return (n.numerator*pow(n.denominator,-1,mod))%mod

def hilbert(a,b,p):
    u,alpha=unit(a,p); v,beta=unit(b,p)
    if p==2:
        u=resunit(u,8);v=resunit(v,8)
        exp=((u-1)//2)*((v-1)//2)+alpha*((v*v-1)//8)+beta*((u*u-1)//8)
        return -1 if exp%2 else 1
    exp=alpha*beta*((p-1)//2)
    z=(-1 if exp%2 else 1)
    if beta%2:z*=int(sp.legendre_symbol(resunit(u,p),p))
    if alpha%2:z*=int(sp.legendre_symbol(resunit(v,p),p))
    return z

def diff(D,m,p):
    a=-m*p;b=-D
    primes={2}|set(fac(a.numerator))|set(fac(a.denominator))|set(fac(D))
    ans=[q for q in sorted(primes) if hilbert(a,b,q)==-1]
    assert len(ans)%2==1
    return ans

@lru_cache(None)
def rho(D,n):
    n=Q(n)
    if n.denominator!=1 or n<=0:return 0
    out=1
    for p,e in fac(n.numerator).items():
        chi=int(sp.kronecker_symbol(-D,p))
        if chi==1:out*=e+1
        elif chi==-1 and e%2:return 0
    return out

@lru_cache(None)
def root(p,d):
    roots=[x for x in range(2*p) if (x*x+d)%(4*p)==0]
    if not roots:raise ValueError(('no root',p,d))
    return min(roots)

@lru_cache(None)
def S(p,D,d):
    mu=root(p,D);beta=root(p,d)
    out=defaultdict(Q)
    n=isqrt(D*d-1)
    for r in range(-n,n+1):
        if (r-mu*beta)%(2*p):continue
        m=Q(D*d-r*r,4*p*D)
        dif=diff(D,m,p)
        if len(dif)!=1:continue
        q=dif[0]
        chi=int(sp.kronecker_symbol(-D,q))
        if chi==-1:B=(valuation(m,q)+1)*rho(D,m*D/q)
        elif chi==0:B=valuation(m*D,q)*rho(D,m*D)
        else:B=0
        o=sum(valuation(m*D,l)>0 for l in fac(D))
        out[q]+=2**o*B
    return dict(out)

@lru_cache(None)
def z(p,D,d):
    if d%D:return 0
    f=isqrt(d//D)
    if D*f*f!=d:return 0
    mu=root(p,D);beta=root(p,d);g=gcd(mu,2*p)
    m0=-(D+mu*mu)//(4*p)
    ans=0
    for r in [-D*f,D*f]:
        if (r-mu*beta)%(2*p):continue
        y=((mu*beta-r)//(2*p))%(D//g)
        eta=(Q(-2*m0*beta-mu*y,D),Q(mu*beta-2*p*y,D))
        if all(x.denominator==1 for x in eta):ans+=1
    return ans

def add(a,b,mul=Q(1)):
    out=defaultdict(Q,a)
    for d,c in b.items():out[d]+=mul*c
    return {d:c for d,c in out.items() if c}

def scale(a,c):return {d:c*x for d,x in a.items() if c*x}

def principal(row):
    p,t,ds=row['p'],row['t'],row['ds']
    vertical={(2,-248):{12:Q(1,2)},(2,544):{16:Q(1,2),4:Q(-1,2)},
              (2,-4073):{28:Q(1,2),7:Q(-1)},(3,-234):{27:Q(1,2),3:Q(-1,2)}}
    if (p,t) in vertical:return vertical[p,t]
    assert len(ds)==1
    d=ds[0];D,f=fund(d)
    return {d//(k*k):Q(w(d),2*h(d))*int(sp.mobius(k)) for k in sp.divisors(f) if sp.mobius(k)}

def hecke(a,l):
    out={}
    for d,c in a.items():
        b={d*l*l:Q(1),d:Q(int(sp.kronecker_symbol(-d,l)))}
        if d%(l*l)==0 and (d//(l*l))%4 in (0,3):b[d//(l*l)]=Q(l)
        out=add(out,b,c)
    return out

def transformed_eval(A,B):
    # Evaluate F_B at the conductor order of the horizontal point A.
    assert len(A['ds'])==1
    p=A['p'];D,f=fund(A['ds'][0]); pp=principal(B)
    if f==1:return D,pp,Q(1)
    fs=fac(f)
    assert len(fs)==1
    l,k=next(iter(fs.items()))
    assert l!=p
    chi=int(sp.kronecker_symbol(-D,l));a=l-chi;b=1+chi
    p0=pp;p1=add(hecke(pp,l),pp,-b)
    if k==1:return D,p1,Q(a)
    p2=add(hecke(p1,l),p0,-a)
    if k==2:return D,p2,Q(a*l)
    for j in range(3,k+1):p0,p1,p2=p1,p2,add(hecke(p2,l),p1,-l)
    return D,p2,Q(a*l**(k-1))

def eval_exponents(p,D,pp):
    out={};zc=Q(0);zero_terms=[]
    for d,c in pp.items():
        out=add(out,S(p,D,d),Q(w(D),4*h(D))*c)
        zd=z(p,D,d);zc+=c*zd
        if zd:
            f=isqrt(d//D)
            out=add(out,fac(f),c*zd)
            zero_terms.append({'d':d,'c':str(c),'z':zd,'conductor':f})
    return out,zc,zero_terms

def main():
    now=datetime.datetime.now(datetime.timezone.utc).isoformat()
    defects=[]; cmchecks=[];pointchecks=[];coverchecks=[]
    x=sp.symbols('x')
    for p,coeff in polys.items():
        poly=sum(c*x**(len(coeff)-i-1) for i,c in enumerate(coeff))
        disc=int(sp.discriminant(poly,x))
        coverchecks.append({'p':p,'degree':len(coeff)-1,'squarefree':disc!=0,'discriminant':str(disc),'disc_factorization':{str(k):v for k,v in sp.factorint(disc).items()}})
    for row in cm:
        value=polyev(row['p'],row['t']);got=squareclass(value)
        cmchecks.append(dict(row,F=str(value),computed_squareclass=got))
        if got!=row['sc']:defects.append(('cm-squareclass',row,got))
    for D,t in points:
        yy=polyev(17,t)/D
        num=isqrt(max(0,yy.numerator));den=isqrt(yy.denominator)
        good=yy>=0 and num*num==yy.numerator and den*den==yy.denominator
        pointchecks.append({'D':D,'t':str(t),'y':str(Q(num,den)) if good else None,'fundamental':isfund(D),'valid':good})
        if not good or not isfund(D):defects.append(('point',D,str(t),str(yy)))
    pairs=[]
    for i,A in enumerate(cm):
        for B in cm[i+1:]:
            if A['p']!=B['p']:continue
            actual=fac(abs(A['t']-B['t']))
            if len(A['ds'])>1 and len(B['ds'])>1:
                pairs.append({'p':A['p'],'a':A['t'],'b':B['t'],'difference':abs(A['t']-B['t']),'actual':actual,'type':'vertical pair; factorization only'})
                continue
            if len(A['ds'])>1:Aeval,Beval=B,A
            else:Aeval,Beval=A,B
            D,pp,divisor=transformed_eval(Aeval,Beval)
            expected,zc,zero_terms=eval_exponents(A['p'],D,pp)
            expected=scale(expected,1/divisor)
            good=expected==actual and zc==0
            entry={'p':A['p'],'a':A['t'],'b':B['t'],'difference':abs(A['t']-B['t']),'actual':actual,'eval_D':D,
                   'principal':{d:str(c) for d,c in pp.items()},'hecke_divisor':str(divisor),
                   'expected':{q:str(e) for q,e in expected.items()},'zero_count':str(zc),'zero_terms':zero_terms,'valid':good}
            pairs.append(entry)
            if not good:defects.append(('pair',entry))
    universe=[d for d in range(-2000,2001) if isfund(d)]
    result={'time_utc':now,'method':'Exact Python integer/rational arithmetic with SymPy factorization and Kronecker symbols. Formula checks use supplied claims as objects tested, not evidence of modular identities.',
            'versions':{'sympy':sp.__version__},'counts':{'cm':len(cm),'pairs':len(pairs),'points':len(points),'fundamental_nontrivial_twists':len(universe)},
            'cover_checks':coverchecks,'cm_checks':cmchecks,'point_checks':pointchecks,'pair_checks':pairs,'defects':defects}
    out=BASE/'records/p06_fresh_arithmetic.json'
    out.write_text(json.dumps(result,indent=2,sort_keys=True))
    print(json.dumps({'counts':result['counts'],'defect_count':len(defects),'defects_first20':defects[:20],'report':str(out)},default=str,indent=2))

if __name__=='__main__':main()

~~~


### p06_fresh_covers.py

~~~python
from pathlib import Path
from fractions import Fraction as Q
from math import gcd,factorial
import json,ast,sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar
BASE=ar.BASE

def conv(a,b,n):
    out=[Q(0)]*n
    for i,x in enumerate(a[:n]):
        if not x:continue
        for j,y in enumerate(b[:n-i]):
            if y:out[i+j]+=x*y
    return out

def divseries(a,b,n):
    assert b[0]
    out=[Q(0)]*n
    for k in range(n):out[k]=(a[k] if k<len(a) else Q(0))-sum(b[j]*out[k-j] for j in range(1,min(k+1,len(b)))) ;out[k]/=b[0]
    return out

def eta_unit(p,k,n):
    arr=[Q(1)]+[Q(0)]*(n-1)
    for j in range(1,n):
        if j%p==0:continue
        factor=[Q(0)]*n
        for v in range(min(k,(n-1)//j)+1):factor[v*j]=Q((-1)**v*int(sp.binomial(k,v)))
        arr=conv(arr,factor,n)
    return arr

def echelon_basis(raw):
    g=len(raw)
    A=sp.Matrix([[sp.Rational(raw[j][i]) for j in range(g)] for i in range(1,g+1)])
    inv=A.inv()
    return [[sum(Q(int(inv[j,k].p),int(inv[j,k].q))*Q(raw[j][n]) for j in range(g)) for n in range(len(raw[0]))] for k in range(g)]

def hecke_first2(v,k):
    cur=v[:]
    for _ in range(k):
        cur=[Q(0)]+[(cur[2*n] if 2*n<len(cur) else 0)+(2*cur[n//2] if n%2==0 else 0) for n in range(1,len(cur)//2)]
    return cur[1]

def main():
    data={}
    for line in (BASE/'records/p06_fresh_modular_basis1500.txt').read_text().splitlines():
        p,raw,cp=ast.literal_eval(line);data[p]=(raw,cp)
    x=sp.symbols('x');results=[];fn_data={}
    for p in ar.polys:
        d=gcd(12,p-1);a=(p-1)//d;k=24//d;b=p**(k//2);n=2*a+5
        G=eta_unit(p,k,n)
        if p not in data:
            t=[Q(0)]*n
            t[0]=1
            # t=q^-1*unit + b*q/unit + k, represented by q*t.
            inv=divseries([Q(1)],G,n)
            for j in range(1,n):t[j]=G[j]+(b*inv[j-2] if j>=2 else 0)
            t[1]+=k
            g=0;C=None
        else:
            raw,cp=data[p];g=len(raw);ef=echelon_basis(raw)
            cp_poly=sp.Poly.from_list(cp,x)
            assert sp.gcd(cp_poly,cp_poly.diff()).degree()==0
            if g==1:
                f=ef[0]
                H=[Q(1)]+[Q(24*(int(sp.divisor_sigma(j))-p*(int(sp.divisor_sigma(j//p)) if j%p==0 else 0)),p-1) for j in range(1,len(f))]
                t=divseries(H,f[1:],n)
                constant=t[1];t[1]=0
                relevant=[f]
                fn_data[p]={'genus':g,'numerator':[str(c) for c in H],'denominator':[str(c) for c in f],'constant_shift':str(-constant)}
            else:
                numerator=ef[g-2];denominator=ef[g-1]
                t=divseries(numerator[g-1:],denominator[g:],n)
                constant=t[1];t[1]=0
                relevant=[numerator,denominator]
                fn_data[p]={'genus':g,'numerator':[str(c) for c in numerator],'denominator':[str(c) for c in denominator],'constant_shift':str(-constant)}
            moments=[[hecke_first2(v,j) for j in range(g)] for v in relevant]
            maxmom=max(abs(v) for row in moments for v in row)
            C=g*(4**(g-1))*(6**((g-1)*(g-2)//2))*maxmom
            fn_data[p]['hecke_2_charpoly']=cp
            fn_data[p]['hecke_moments']=[[str(c) for c in row] for row in moments]
            fn_data[p]['coefficient_bound_C']=str(C)
        # Solve P(t)=G+b/G from polar part and constant.
        powers=[[Q(1)]]
        for j in range(1,a+1):powers.append(conv(powers[-1],t,a+1))
        target=G[:a+1]
        P=[Q(0)]*(a+1)
        for j in range(a,-1,-1):
            cj=target[a-j];P[j]=cj
            for r in range(a-j,a+1):
                ii=r-(a-j)
                if ii<len(powers[j]):target[r]-=cj*powers[j][ii]
        assert all(v==0 for v in target)
        Ppoly=sum(sp.Rational(c.numerator,c.denominator)*x**j for j,c in enumerate(P))
        disc=sp.Poly(Ppoly**2-4*b,x)
        scalar,factors=sp.sqf_list(disc)
        assert scalar==1
        F=sp.Poly(1,x);R=sp.Poly(1,x)
        for fact,mult in factors:
            R*=fact**(mult//2)
            if mult%2:F*=fact
        expected=sp.Poly.from_list(ar.polys[p],x)
        assert sp.expand(Ppoly**2-4*b-R.as_expr()**2*F.as_expr())==0
        same=F==expected
        row={'p':p,'genus':g,'eta_exponent':k,'eta_pole_order':a,'eta_fricke_norm':b,'trace_polynomial':str(Ppoly),
             'square_factor':str(R.as_expr()),'reconstructed_cover':str(F.as_expr()),'matches_supplied':same,
             'first_t_coeffs':[str(c) for c in t[:12]],'modular_coefficient_bound_C':str(C) if C else None}
        results.append(row);print(json.dumps(row),flush=True)
    (BASE/'records/p06_fresh_covers.json').write_text(json.dumps({'method':'Independent exact cusp-form basis (PARI mfinit/mfbasis/mfcoefs), echelon normalization, eta trace principal-part identity, exact squarefree decomposition.','results':results,'all_match':all(r['matches_supplied'] for r in results)},indent=2))
    (BASE/'records/p06_fresh_evaluation_forms.json').write_text(json.dumps(fn_data))

if __name__=='__main__':main()

~~~


### p06_fresh_cm.py

~~~python
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt,gcd,factorial
import json,sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar
BASE=ar.BASE
B=10**70

def ceildiv(a,b):return -((-a)//b)
def frac(q):
    q=Q(q);return [q.numerator*B//q.denominator,ceildiv(q.numerator*B,q.denominator)]
def add(a,b):return [a[0]+b[0],a[1]+b[1]]
def neg(a):return [-a[1],-a[0]]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    pp=[x*y for x in a for y in b]
    return [min(pp)//B,ceildiv(max(pp),B)]
def scale(a,n):return [a[0]*n,a[1]*n] if n>=0 else [a[1]*n,a[0]*n]
def den(a,n):return [a[0]//n,ceildiv(a[1],n)]
def div(a,b):
    assert not b[0]<=0<=b[1],('zero denominator',b)
    values=[Q(x*B,y) for x in a for y in b]
    lo=min(values);hi=max(values)
    return [lo.numerator//lo.denominator,ceildiv(hi.numerator,hi.denominator)]

def cadd(a,b):return [add(a[0],b[0]),add(a[1],b[1])]
def cmul(a,b):return [sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))]
def cdiv(a,b):
    conj=[b[0],neg(b[1])];num=cmul(a,conj)
    # Squaring an interval across zero must have lower bound zero.
    def sq(z):return [0 if z[0]<=0<=z[1] else min(z[0]*z[0],z[1]*z[1])//B,ceildiv(max(z[0]*z[0],z[1]*z[1]),B)]
    dd=add(sq(b[0]),sq(b[1]));return [div(num[0],dd),div(num[1],dd)]
def cconst(q):return [frac(q),[0,0]]
def cpow(a,n):
    out=cconst(1)
    while n:
        if n%2:out=cmul(out,a)
        a=cmul(a,a);n//=2
    return out
def expand(z,rad):return [[a-rad,b+rad] for a,b in z]

def atan_bounds(x,k):
    v=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(k));nxt=(-1)**k*x**(2*k+1)/(2*k+1)
    return min(v,v+nxt),max(v,v+nxt)

aa=atan_bounds(Q(1,5),80);bb=atan_bounds(Q(1,239),24)
pi=[frac(16*aa[0]-4*bb[1])[0],frac(16*aa[1]-4*bb[0])[1]]

def sqroot(d):
    s=isqrt(d*B*B)
    return [s,s if s*s==d*B*B else s+1]

def exp_minus(x):
    assert x[0]>0
    y=x[:];j=0
    while y[1]>B//2:y=den(y,2);j+=1
    term=[B,B];out=[B,B]
    for k in range(1,61):term=den(neg(mul(term,y)),k);out=add(out,term)
    # Alternating remainder is smaller than (1/2)^61/61! < 10^-100.
    out=[out[0]-1,out[1]+1]
    for _ in range(j):out=mul(out,out)
    return out

def sincos(x):
    xx=mul(x,x);ct=[B,B];st=x[:];co=ct[:];si=st[:]
    for k in range(1,61):
        ct=den(neg(mul(ct,xx)),(2*k-1)*(2*k));co=add(co,ct)
        st=den(neg(mul(st,xx)),(2*k)*(2*k+1));si=add(si,st)
    return [co[0]-1,co[1]+1],[si[0]-1,si[1]+1]

def qvalue(a,b,d):
    lam=den(mul(pi,sqroot(d)),a);rr=exp_minus(lam)
    theta=den(scale(pi,-b),a)
    co,si=sincos(theta)
    return [mul(rr,co),mul(rr,si)],rr

def rpow_upper(r,n):
    v=B
    for _ in range(n):v=ceildiv(v*r,B)
    return v

def cusp_tail(C,r,M,j=0):
    rp=rpow_upper(r,M+1)
    s=j+1
    return ceildiv(2*Q(C)*rp*(M+1)**s*factorial(s)*B**(s+1),(B-r)**(s+1))

def eisen_tail(r,M,j=0):
    rp=rpow_upper(r,M+1)
    s=j+2
    return ceildiv(96*(M+1)**s*factorial(s)*rp*B**(s+1),(B-r)**(s+1))

def qpowers(a,b,r,M):
    phases={}
    for k in range(2*a):
        z=(-b*k)%(2*a)
        if z>a:z-=2*a
        theta=den(scale(pi,z),a)
        co,si=sincos(theta);phases[k]=[co,si]
    powers=[cconst(1)];rn=[B,B]
    for n in range(1,M+1):
        rn=mul(rn,r);phase=phases[n%(2*a)]
        powers.append([mul(rn,phase[0]),mul(rn,phase[1])])
    return powers

def ceval(coeff,powers):
    out=cconst(0)
    for a,qn in zip(coeff,powers):
        if a:out=cadd(out,cmul(cconst(Q(a)),qn))
    return out

def genuszero(p,q,r,M=1500):
    k=24//(p-1);b=p**(k//2);unit=cconst(1);qn=cconst(1)
    for n in range(1,M+1):
        qn=cmul(qn,q)
        if n%p:unit=cmul(unit,cpow(cadd(cconst(1),[neg(qn[0]),neg(qn[1])]),k))
    G=cdiv(unit,q)
    rp=rpow_upper(r,M+1)
    slog=ceildiv(k*rp*B*B,(B-r)*(B-rp))
    assert slog<B//4
    size=max(abs(x) for x in G[0])+max(abs(x) for x in G[1])
    rad=ceildiv(2*slog*size,B)
    G=expand(G,rad)
    return cadd(cadd(G,cdiv(cconst(b),G)),cconst(k))

def represented_prime(p,d):
    for v in range(isqrt(4*p//d)+1):
        a2=4*p-d*v*v
        if a2<0:continue
        u=isqrt(a2)
        if u*u==a2 and (u-d*v)%2==0:return True
    return False

def candidates():
    fields=[d for d in range(3,428) if ar.isfund(-d) and ar.h(d)<=2]
    conductors=[f for f in range(1,19) if sp.totient(f)<=6]
    orders=[]
    for D in fields:
        for f in conductors:
            d=D*f*f;hh=ar.h(d)
            if hh<=2:orders.append((d,D,f,hh))
    orders=sorted(set(orders))
    out=[]
    for p in ar.polys:
        for d,D,f,hh in orders:
            if f%p==0:continue
            if hh==1 and int(sp.kronecker_symbol(-D,p))>=0:
                out.append({'p':p,'d':d,'D':D,'f':f,'h':hh,'type':'horizontal'})
            elif hh==2 and D%p==0 and not represented_prime(p,d):
                out.append({'p':p,'d':d,'D':D,'f':f,'h':hh,'type':'horizontal'})
        for d,D,f,hh in orders:
            if hh==1 and any(D2==D and f2==p*f and h2==1 for d2,D2,f2,h2 in orders):
                out.append({'p':p,'d':d,'D':D,'f':f,'h':hh,'d2':d*p*p,'type':'vertical'})
    return fields,orders,out

def main():
    forms={int(p):v for p,v in json.loads((BASE/'records/p06_fresh_evaluation_forms.json').read_text()).items()}
    fields,orders,cands=candidates();results=[]
    for row in cands:
        p=row['p'];d=row['d']
        if row['type']=='horizontal':a=p;bb=ar.root(p,d);bb=bb if bb<=p else bb-2*p
        else:
            assert row['f']==1
            a=1;bb=1 if d%4==3 else 0
        q,r=qvalue(a,bb,d)
        if p not in forms:t=genuszero(p,q,r[1])
        else:
            info=forms[p];M=len(info['denominator'])-1
            j=2 if d==3 else 1 if d==4 else 0
            powers=qpowers(a,bb,r,M)
            numer=ceval([Q(v)*n**j for n,v in enumerate(info['numerator'])],powers)
            denom=ceval([Q(v)*n**j for n,v in enumerate(info['denominator'])],powers)
            C=Q(info['coefficient_bound_C'])
            denom=expand(denom,cusp_tail(C,r[1],M,j))
            numer=expand(numer,eisen_tail(r[1],M,j) if info['genus']==1 else cusp_tail(C,r[1],M,j))
            t=cadd(cdiv(numer,denom),cconst(Q(info['constant_shift'])))
        low=ceildiv(t[0][0],B);high=t[0][1]//B
        candidate=low if low==high else None
        ds=sorted([d,row['d2']]) if row['type']=='vertical' else [d]
        expected=[r['t'] for r in ar.cm if r['p']==p and sorted(r['ds'])==ds]
        good=candidate is not None and t[1][0]<=0<=t[1][1] and expected==[candidate]
        result=dict(row,quadratic_form=[a,bb,(bb*bb+d)//(4*a)],computed_integer=candidate,expected=expected,valid=good,
                    real_interval_scaled=[str(x) for x in t[0]],imag_interval_scaled=[str(x) for x in t[1]],scale=str(B))
        results.append(result)
        print(json.dumps({k:result[k] for k in ('p','d','type','computed_integer','expected','valid')}),flush=True)
    report={'method':'Complete h<=2 order enumeration using fundamental cutoff427 imported from the proved class-number classification; primitive reduced forms and conductor bound phi(f)<=6. Rational-orbit criterion. Exact outward fixed-point CM q evaluation of independently reconstructed modular coordinates, with Deligne/Hecke-projector tails; rationality plus algebraic integrality selects one integer.',
            'fundamental_fields':fields,'orders':orders,'counts':{p:sum(r['p']==p for r in results) for p in ar.polys},'results':results,'all_valid':all(r['valid'] for r in results),'total':len(results)}
    (BASE/'records/p06_fresh_cm.json').write_text(json.dumps(report,indent=2))
    print(json.dumps({'total':len(results),'all_valid':report['all_valid'],'counts':report['counts']}),flush=True)

if __name__=='__main__':main()

~~~


### p06_fresh_local.py

~~~python
from pathlib import Path
from collections import deque
from fractions import Fraction as Q
import json,sys,datetime
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar

BASE=ar.BASE
coeff=ar.polys[17]
rev=coeff[::-1]

def valpoly(cs,a):
    out=0
    for c in cs:out=out*a+c
    return out

def deriv(cs):return [c*(len(cs)-1-i) for i,c in enumerate(cs[:-1])]

def psquare(a,p):
    if not a:return True
    u,v=ar.unit(a,p)
    if v%2:return False
    if p==2:return ar.resunit(u,8)==1
    return int(ar.sp.legendre_symbol(ar.resunit(u,p),p))==1

def padic_class(a,p):
    u,v=ar.unit(a,p)
    return [v%2,ar.resunit(u,8) if p==2 else int(ar.sp.legendre_symbol(ar.resunit(u,p),p))]

def certify(d,p):
    # Integral t chart; reciprocal chart s=1/t in p Z_p, including infinity.
    queue=deque([(0,0,'t'),(0,1,'s')]);rejected=[];maxdepth=0
    while queue:
        a,k,chart=queue.popleft();maxdepth=max(k,maxdepth)
        cs=coeff if chart=='t' else rev
        v=valpoly(cs,a)
        if psquare(Q(v,d),p):
            return {'soluble':True,'witness':{'chart':chart,'coordinate':a,'value':str(v),'quotient_class':padic_class(Q(v,d),p) if v else 'zero'},'max_depth':maxdepth}
        vf=ar.valuation(v,p)
        dv=valpoly(deriv(cs),a)
        if dv and vf>2*ar.valuation(dv,p):
            return {'soluble':True,'root_hensel':{'chart':chart,'a':a,'v_f':vf,'v_df':ar.valuation(dv,p)},'max_depth':maxdepth}
        stable=(k>=vf+3 if p==2 else k>vf)
        if stable:
            rejected.append({'chart':chart,'a':a,'k':k,'value':str(v),'v_f':vf,'quotient_class':padic_class(Q(v,d),p)})
            continue
        if k>=20:raise RuntimeError(('uncertified',d,p,a,k,chart))
        queue.extend((a+j*p**k,k+1,chart) for j in range(p))
    return {'soluble':False,'rejected_disks':rejected,'max_depth':maxdepth}

def main():
    local={p:{} for p in (2,17)}
    reps={2:[1,3,5,7,2,6,10,14],17:[1,3,17,51]}
    for p in reps:
        for d in reps[p]:local[p][str(padic_class(d,p))]=dict(representative=d,**certify(d,p))
    root_cache={}
    def roots(q):
        if q not in root_cache:root_cache[q]=[a for a in range(q) if valpoly(coeff,a)%q==0]
        return root_cache[q]
    allrows=[]
    for D in range(-2000,2001):
        if not ar.isfund(D):continue
        d=ar.squareclass(D)
        obstructions=[]
        for p in (2,17):
            if not local[p][str(padic_class(d,p))]['soluble']:obstructions.append(p)
        good_roots={}
        for q in ar.fac(d):
            if q in (2,17):continue
            rr=roots(q)
            if not rr:obstructions.append(q)
            else:good_roots[q]=rr[0]
        allrows.append({'D':D,'squarefree_d':d,'obstructions':sorted(obstructions),'good_prime_root_witnesses':good_roots,'everywhere_locally_soluble':not obstructions})
    ELS=[row['D'] for row in allrows if row['everywhere_locally_soluble']]
    known={d for d,t in ar.points}
    remaining=[d for d in ELS if d not in known]
    report={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'method':'Exact p-adic squareclass disk certificates at 2 and 17; simple roots modulo each other prime dividing the squarefree twist; good-reduction Hasse bound at remaining primes; real point at infinity for positive twists, t=0 for negative twists.',
            'special_local_certificates':local,'all_twists':allrows,'ELS':ELS,'ELS_without_supplied_points':remaining,
            'counts':{'universe':len(allrows),'local_obstruction':len(allrows)-len(ELS),'ELS':len(ELS),'provided_soluble':len(known),'ELS_without_provided_point':len(remaining)},
            'provided_points_with_local_obstruction':sorted(known-set(ELS))}
    p=BASE/'records/p06_fresh_local.json';p.write_text(json.dumps(report,indent=2,sort_keys=True))
    print(json.dumps({'counts':report['counts'],'remaining':remaining,'special_criteria':{p:{cl:v['soluble'] for cl,v in data.items()} for p,data in local.items()},'report':str(p)},indent=2))

if __name__=='__main__':main()

~~~


### p06_fresh_analytic.py

~~~python
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt,ceil
import json,ast,re,datetime,sys
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar

BASE=ar.BASE
B=10**40

def ceildiv(a,b):return -((-a)//b)
def ifrac(q):return [q.numerator*B//q.denominator,ceildiv(q.numerator*B,q.denominator)]
def mul(a,b):return [a[0]*b[0]//B,ceildiv(a[1]*b[1],B)]
def div(a,b):return [a[0]*B//b[1],ceildiv(a[1]*B,b[0])]
def add(a,b):return [a[0]+b[0],a[1]+b[1]]

def atan_bounds(x,k):
    s=sum(((-1)**j)*x**(2*j+1)/(2*j+1) for j in range(k))
    nxt=((-1)**k)*x**(2*k+1)/(2*k+1)
    return min(s,s+nxt),max(s,s+nxt)

a=atan_bounds(Q(1,5),40);b=atan_bounds(Q(1,239),12)
PI=(16*a[0]-4*b[1],16*a[1]-4*b[0])

def lam_q(N):
    scale=10**50
    s=isqrt(N*scale*scale)
    lo=2*PI[0]*scale/(s+1);hi=2*PI[1]*scale/s
    return lo,hi

def exp_minus_bounds(x):
    assert 0<x<1
    term=Q(1);ss=Q(1)
    for k in range(1,42):
        term*=-x/k;ss+=term
        if k==40:upper=ss
    return ss,upper

def qbounds(N):
    lo,hi=lam_q(N)
    low=exp_minus_bounds(hi)[0];up=exp_minus_bounds(lo)[1]
    return [ifrac(low)[0],ifrac(up)[1]], [ifrac(lo)[0],ifrac(hi)[1]]

def dec(x):
    neg=x<0;x=abs(x)
    return ('-' if neg else '')+str(x//B)+'.'+str(x%B).zfill(40)

def cf(x,n):
    t=[0,0]
    for j in range(n,0,-1):
        den=add([B,B] if j%2 else x,t)
        num=((j+1)//2)*B
        t=[num*B//den[1],ceildiv(num*B,den[0])]
    den=add(x,t)
    return [B*B//den[1],ceildiv(B*B,den[0])]

def e1bounds(x,qn,weight_num,weight_den,term_tol):
    # Stieltjes continued fraction: even convergents upper, odd lower.
    lower=0;upper=div(qn,x)[1]
    if ceildiv((upper-lower)*weight_num,weight_den)<=term_tol:return [lower,upper],0
    n=2
    while True:
        hlow=cf(x,n-1)[0];hupp=cf(x,n)[1]
        bounds=mul(qn,[hlow,hupp])
        if ceildiv((bounds[1]-bounds[0])*weight_num,weight_den)<=term_tol:return bounds,n
        n*=2
        if n>2**22:raise RuntimeError(('continued fraction limit',x,n))

def main():
    coeff=ast.literal_eval((BASE/'records/p06_fresh_coefficients.txt').read_text())
    local=json.loads((BASE/'records/p06_fresh_local.json').read_text())
    ds=local['ELS_without_supplied_points']
    negsign={-1636,-1412,-1124,901,1292}
    results=[]
    for D in ds:
        N=D*D*(1 if D%17==0 else 17)
        q,lam=qbounds(N)
        chi=[int(ar.sp.kronecker_symbol(D,n)) for n in range(abs(D))]
        sign=-1 if D in negsign else 1
        M=ceildiv((40 if sign==-1 else 80)*B,lam[0])
        assert M+1<=len(coeff)
        total=[0,0];qn=[B,B];cfmax=0;cfwork=0;terms=0
        term_tol=B//(10000*M) # Total continued-fraction width <= 1e-4.
        for n in range(1,M+1):
            qn=mul(qn,q)
            an=coeff[n-1]*chi[n%abs(D)]
            if an==0:continue
            terms+=1
            if sign==1:kernel=qn
            else:
                kernel,depth=e1bounds([lam[0]*n,lam[1]*n],qn,2*abs(an),n,term_tol)
                cfmax=max(cfmax,depth);cfwork+=depth
            if an>0:
                total[0]+=(2*an*kernel[0])//n
                total[1]+=ceildiv(2*an*kernel[1],n)
            else:
                total[0]+=(2*an*kernel[1])//n
                total[1]+=ceildiv(2*an*kernel[0],n)
        qnext=mul(qn,q)
        tail=ceildiv(4*qnext[1]*B,B-q[1])
        if sign==-1:tail=ceildiv(tail*B,lam[0]*(M+1))
        total=[total[0]-tail,total[1]+tail]
        row={'D':D,'conductor':N,'root_number':sign,'derivative_order':0 if sign==1 else 1,
             'terms_cutoff':M,'nonzero_terms':terms,'interval_lower':dec(total[0]),'interval_upper':dec(total[1]),
             'positive_certified':total[0]>0,'tail_bound':dec(tail),'fixed_point_scale':str(B),
             'max_CF_depth':cfmax,'total_CF_depth':cfwork}
        results.append(row)
        (BASE/'records/p06_fresh_analytic.json').write_text(json.dumps({'method':'Exact rational/fixed-point outward intervals: Machin pi; integer sqrt; alternating exp Taylor; functional equation; positive Stieltjes continued-fraction bounds for E1; |a_n|<=2n tail. Coefficients and root numbers use exact PARI elliptic algorithms.','results':results,'complete':len(results)==len(ds)},indent=2))
        print(json.dumps({k:row[k] for k in ('D','derivative_order','interval_lower','interval_upper','positive_certified','terms_cutoff','max_CF_depth')}),flush=True)
    print('All complete:',len(results),'; all positive:',all(r['positive_certified'] for r in results),flush=True)

if __name__=='__main__':main()

~~~


### p06_fresh_final_controls.py

~~~python
from pathlib import Path
from fractions import Fraction as Q
import json,sys,datetime
import sympy as s
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar
B=ar.BASE
x,t,y,d=s.symbols('x t y d')
F=t**4+2*t**3-39*t**2-176*t-212
X=2*y+2*t*t+2*t-23
Y=(X-17)*(2*t+1)-136
identity=s.rem(s.expand(Y*Y-X**3-30*X*X-289*X),y*y-F,y)
assert identity==0
A=json.load(open(B/'records/p06_fresh_arithmetic.json'))
integ=[]
for row in A['pair_checks']:
 if 'principal' not in row:continue
 for dd,cc in row['principal'].items():
  dd=int(dd);cc=Q(cc);beta=ar.root(row['p'],dd)
  coeff=cc*(2 if (2*beta)%(2*row['p'])==0 else 1)
  assert coeff.denominator==1
 integ.append({'p':row['p'],'a':row['a'],'b':row['b'],'integral_principal_part':True})
R=json.load(open(B/'records/p06_fresh_analytic.json'))
rootchecks=[]
for r in R['results']:
 D=r['D'];w=-s.sign(D) if D%17==0 else s.kronecker_symbol(D,-17)
 assert int(w)==r['root_number']
 rootchecks.append({'D':D,'root_number':int(w),'formula':'-sign(D)' if D%17==0 else 'Kronecker(D,-17)'})
data=[(-409,Q(26176,9),Q(6691240,27),Q(-452863,47089),Q(-32640,47089),19,3),(-353,Q(29482913,5776),Q(88769582465,438976),Q(-1689988207,114254721),Q(-50956480,114254721),59,1),(-281,Q(42993),Q(8054022),Q(137,25),Q(-24,25),3,1),(901,Q(202725),Q(97416120),Q(9571,338),Q(-255,338),3,1),(323,Q(581667054241,81812025),Q(763153433540220086,739989766125),Q(101007094095573620153,52500624264241609),Q(-5619965647361115960,52500624264241609),7,1)]
cert=[]
for dd,gx,gy,aa,bb,p,z in data:
 assert gy*gy==gx**3+30*dd*gx*gx+289*dd*dd*gx
 assert (z*z-dd)%p==0
 # x(Q+T)=(y(Q)-136)^2/(x(Q)-17)^2-30-x(Q)-17.
 qx=gx/dd; qyc=gy/(dd*dd)
 a=(dd*qyc*qyc+136**2)/(qx-17)**2-47-qx
 b=-272*qyc/(qx-17)**2
 assert (a,b)==(aa,bb)
 av=ar.resunit(aa+bb*z,p)
 f=s.Poly((x*x-289)**2-4*av*x*(x*x+30*x+289),x,modulus=p)
 # Rabin irreducibility: gcd(f,x^(p^2)-x)=1 and x^(p^4)=x modf.
 xx=s.Poly(x,x,modulus=p);h=xx
 residues=[]
 for i in range(1,5):
  h=s.rem(h**p,f);residues.append([int(c)%p for c in h.all_coeffs()])
  if i==2:g=s.gcd(f,h-xx); assert g.degree()==0
 assert s.rem(h-xx,f).is_zero
 cert.append({'squarefree_twist':dd,'G':[str(gx),str(gy)],'A_x':[str(aa),str(bb)],'split_prime':p,'sqrt_d_mod_prime':z,'quartic_coefficients_mod_p':[int(c)%p for c in f.all_coeffs()],'frobenius_residues':residues,'gcd_at_p2':str(g.as_expr()),'irreducible':True,'G_x_squareclass':ar.squareclass(gx)})
# Last rank-one point requires a separate mod2-basis certificate.
dd=323;gx=data[-1][1];b=Q(289*dd*dd);tx=b/gx
halves=[]
for v in [gx,tx]:
 f=s.Poly((x*x-int(b))**2-4*ar.resunit(v,41)*x*(x*x+30*dd*x+int(b)),x,modulus=41)
 vals=[int(f.eval(j))%41 for j in range(41)]
 assert all(vals)
 halves.append({'target_x':str(v),'prime':41,'quartic_coefficients':[int(c)%41 for c in f.all_coeffs()],'values_at_all_residues':vals})
# Rational 2-isogeny descent and torsion reduction controls.
counts={}
for p in [3,5]:
 counts[str(p)]=1+sum(1+int(s.legendre_symbol((xx**3+30*xx*xx+289*xx)%p,p)) for xx in range(p))
assert counts=={'3':4,'5':8}
out={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'quartic_map_identity':True,'integral_vector_principal_parts':integ,'root_number_checks':rootchecks,'rank_one_halving_certificates':cert,'last_mod2_basis_certificates':halves,'torsion_reduction_counts':counts}
(B/'records/p06_fresh_final_controls.json').write_text(json.dumps(out,indent=2))
print('All final controls passed',len(integ),'principal parts;',len(rootchecks),'root numbers;',len(cert),'rank-one halving certificates')

~~~


### p06_fresh_general2.py

~~~python
from pathlib import Path
from fractions import Fraction as Q
import sympy as sp
import ast,json,sys
sys.path.insert(0,str(Path(__file__).parent))
import p06_fresh_arithmetic as ar
BASE=ar.BASE
u,t=sp.symbols('u t')

def substitute_h(cp,num,den):
    h=len(cp)-1
    return sp.Poly(sum(c*num**(h-i)*den**i for i,c in enumerate(cp)),u)

def main():
    cycles={};rows=[]
    for line in (BASE/'records/p06_fresh_polclass.txt').read_text().splitlines():
        D,cp=ast.literal_eval(line);h=len(cp)-1
        a=substitute_h(cp,(u+256)**3,u*u)
        b=substitute_h(cp,(u+16)**3,u)
        hor=sp.gcd(a,b).monic()
        c=sp.Poly(sp.resultant(hor.as_expr(),u*u-(t-24)*u+4096,u),t).monic()
        chi=int(sp.kronecker_symbol(-D,2))
        if chi==1:
            scalar,facts=sp.sqf_list(c);assert scalar==1
            assert all(e%2==0 for f,e in facts)
            c=sp.Poly(1,t)
            for f,e in facts:c*=f**(e//2)
        assert c.degree()==h,(D,hor,c)
        cycles[D]=c
    items=list(cycles.items())
    for i,(D,a) in enumerate(items):
        for d,b in items[i+1:]:
            norm=abs(int(sp.resultant(a.as_expr(),b.as_expr(),t)))
            pred=Q(1)
            exps={q:v/2 for q,v in ar.S(2,D,d).items() if v}
            assert all(v.denominator==1 for v in exps.values())
            for q,v in exps.items():pred*=Q(q)**v.numerator
            rows.append({'p':2,'D':D,'d':d,'hD':a.degree(),'hd':b.degree(),'resultant':str(norm),'predicted':str(pred),'match':norm==pred,'exponents':{q:str(e) for q,e in exps.items()}})
    report={'method':'Exact horizontal-cycle elimination using j=(u+256)^3/u² and j(2tau)=(u+16)^3/u with u=(eta/eta2)^24; Hilbert class polynomials from PARI polclass; compare absolute resultants to universal exponent formula. Controls only, not a proof for arbitrary discriminants.','cycle_polynomials':{D:str(c.as_expr()) for D,c in cycles.items()},'checks':rows,'all_match':all(r['match'] for r in rows)}
    (BASE/'records/p06_fresh_general2.json').write_text(json.dumps(report,indent=2))
    print(json.dumps({'cycles':len(cycles),'pairs':len(rows),'all_match':report['all_match'],'defects':[r for r in rows if not r['match']]},indent=2),flush=True)

if __name__=='__main__':main()

~~~


## Annex I. Complete exposure inventory

This inventory retains every recorded substantive public exposure and incidental search result, with source IDs and exact available read scopes. It includes version differences, failed requests, the authorized runtime path, the statement-only auxiliary inputs, the host outage, and the snippet-removal correction. It contains metadata and original scope descriptions, not raw external passages.


### Exposure event 1

~~~json
{
  "bytes": 19856,
  "event": "initial_statement_exposure",
  "mode": "0444",
  "path": "/workspace/scratch/26bba572f9b0/audit_work/records/p06_statement_only_input.tex",
  "scope": "Entire statement-only file: opening four main theorems; fifteen explicit cover polynomials; complete 121-row CM table; 122 soluble-twist abscissae; auxiliary CM cycle definitions; Hilbert-symbol/ideal-count exponent formula; Borcherds vector-input proposition including conductor formula and four vertical inputs; zero-index correction definition; Hecke operator formula and conductor recurrence. All are supplied claims, not independently established evidence. No target proof, bibliography, manuscript, program, other notes or sibling output read.",
  "sha256": "96e73eafd6ca32c6f52ceb81c012da832ed7abab2c91c2d94ae60c43ac25a238",
  "time_utc": "2026-12-07T02:18:03.011543+00:00"
}
~~~


### Exposure event 2

~~~json
{
  "event": "public_search",
  "time_utc": "2026-12-07T02:18:35.151Z",
  "queries": [
    "Fricke Hauptmodul differences singular moduli factorization prime level Ye Borcherds",
    "X0(17) quadratic twists Hasse principle 2000 57 Tate Shafarevich"
  ],
  "search_system": "system2",
  "sources": [
    {
      "title": "ACTA ARITHMETICA",
      "url": "https://pure.mpg.de/pubman/item/item_3377804_4/component/file_3377805/Ozman_Points%2Bon%2Bquadratic%2Btwists%2Bof%2BX_0%28N%29_2012.pdf#page=3",
      "ref": "turn332524068search24",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 1.1 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "SCIENCE CHINA",
      "url": "https://files.sciengine.com/pdfs/1674-7283/683912ABF1FE47EDA517D9BD652AAB82.pdf#page=1",
      "ref": "turn332524068search25",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 4.9 years ago",
        "Crawled: 4 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "ACTA ARITHMETICA",
      "url": "https://pure.mpg.de/pubman/item/item_3377804_4/component/file_3377805/Ozman_Points%2Bon%2Bquadratic%2Btwists%2Bof%2BX_0%28N%29_2012.pdf#page=23",
      "ref": "turn332524068search26",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 1.1 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Hasse principle for Kummer varieties in the case of generic 2&#x02010;torsion",
      "url": "https://api.repository.cam.ac.uk/server/api/core/bitstreams/cd15c83e-4515-41c7-b6bc-daf3c3b6f2c3/content#page=34",
      "ref": "turn332524068search27",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 1.4 years ago",
        "Crawled: last week"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Points on Quadratic Twists of X0(N) | Modular Curves & Number Theory",
      "url": "https://studylib.net/doc/27979596/a9-acta",
      "ref": "turn332524068search0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last week"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "On Quadratic Twists of Elliptic Curves and Some Applications of a Refined Version of Yu's Formula",
      "url": "https://www.tandfonline.com/doi/full/10.1080/00927872.2013.830731",
      "ref": "turn332524068search1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 12.5 years ago",
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Hasse principle for Kummer varieties in the case of generic 2-torsion",
      "url": "https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/plms.70066",
      "ref": "turn332524068search2",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 1.4 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "FINDING ELEMENTS OF GIVEN ORDER IN TATE-SHAFAREVICH",
      "url": "https://getd.libs.uga.edu/pdfs/donnelly_stephen_r_200308_phd.pdf#page=82",
      "ref": "turn332524068search28",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 1.1 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "On Elliptic Curves with Large Tate–Shafarevich Groups",
      "url": "https://www.sciencedirect.com/science/article/pii/S0022314X0092599X",
      "ref": "turn332524068search3",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 25.7 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "ARBITRARILY LARGE p-TORSION IN TATE-SHAFAREVICH GROUPS",
      "url": "https://people.maths.ox.ac.uk/flynn/arts/art42.pdf#page=1",
      "ref": "turn332524068search29",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 7 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Hasse principle for Kummer varieties in the case of generic 2-torsion",
      "url": "https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.70066",
      "ref": "turn332524068search4",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 1.4 years ago",
        "Crawled: 2 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "On Quadratic Twists of Elliptic Curves and Some Applications of a Refined Version of Yu's Formula",
      "url": "https://www.tandfonline.com/doi/abs/10.1080/00927872.2013.830731",
      "ref": "turn332524068search5",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 12.5 years ago",
        "Crawled: 4 days ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Journal of the Ramanujan Mathematical Society",
      "url": "https://www.mathjournals.org/jrms/2026-041-001/2026-041-001-004.html",
      "ref": "turn332524068search6",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 9 months ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Behaviour of the order of Tate-Shafarevich groups for the quadratic twists of elliptic curves",
      "url": "https://pith.science/paper/1611.07840",
      "ref": "turn332524068search7",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 10.0 years ago",
        "Crawled: today"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Distribution of Selmer groups of quadratic twists of a family of elliptic curves",
      "url": "https://www.sciencedirect.com/science/article/pii/S0001870808001382",
      "ref": "turn332524068search8",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 18.2 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Large Shafarevich–Tate groups over quadratic number fields",
      "url": "https://www.sciencedirect.com/science/article/pii/S0022314X19300241",
      "ref": "turn332524068search9",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 4 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Quadratic twists of X0(14)",
      "url": "https://www.sciencedirect.com/science/article/pii/S0022314X21000524",
      "ref": "turn332524068search10",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 4 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Singular moduli of higher level and special cycles",
      "url": "https://link.springer.com/article/10.1186/s40687-015-0030-0",
      "ref": "turn332524068search11",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 11.3 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Quadratic twists of X0(14)",
      "url": "https://www.sciencedirect.com/science/article/abs/pii/S0022314X21000524",
      "ref": "turn332524068search12",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 5.4 years ago",
        "Crawled: 2 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Isogenies of small prime degree — Sage 9.4 Reference Manual: Elliptic curves",
      "url": "https://sagemath.gitlab.io/documentation/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/isogeny_small_degree.html",
      "ref": "turn332524068search13",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "The Hauptmodul at elliptic points of certain arithmetic groups",
      "url": "https://www.academia.edu/181076371/The_Hauptmodul_at_elliptic_points_of_certain_arithmetic_groups",
      "ref": "turn332524068search14",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 7.4 years ago",
        "Crawled: 2 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "PRINCIPAL MODULI AND CLASS FIELDS",
      "url": "https://www.cambridge.org/core/journals/bulletin-of-the-london-mathematical-society/article/abs/principal-moduli-and-class-fields/8641404C9BDD043DD9E74A2B3B767621",
      "ref": "turn332524068search15",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 23.0 years ago",
        "Crawled: 4 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Borcherds Forms and Generalizations of Singular Moduli",
      "url": "https://drum.lib.umd.edu/items/cfc93029-122f-49bc-bb83-90d1090ed482",
      "ref": "turn332524068search16",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 21.7 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Difference of a Hauptmodul for Γ0(N) and certain Gross-Zagier type CM value formulas",
      "url": "https://ouci.dntb.gov.ua/en/works/4gWqrw34/",
      "ref": "turn332524068search17",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 5.9 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "TRACES OF SINGULAR VALUES AND BORCHERDS PRODUCTS",
      "url": "https://www.cambridge.org/core/journals/bulletin-of-the-london-mathematical-society/article/abs/traces-of-singular-values-and-borcherds-products/F9223281868BD9C14E3EBE8980806A47",
      "ref": "turn332524068search18",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 20.2 years ago",
        "Crawled: 2 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Automorphic products that are singular modulo primes",
      "url": "https://link.springer.com/article/10.1007/s40993-023-00495-1",
      "ref": "turn332524068search19",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 3.0 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "The Hauptmodul at elliptic points of certain arithmetic groups",
      "url": "https://www.researchgate.net/publication/301872664_The_Hauptmodul_at_elliptic_points_of_certain_arithmetic_groups",
      "ref": "turn332524068search20",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 10.9 years ago",
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Behaviour of the order of Tate-Shafarevich groups for the quadratic twists of elliptic curves",
      "url": "https://arxiv.org/abs/1611.07840",
      "ref": "turn332524068academia30",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 10.0 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Isogenies of small prime degree - Elliptic curves",
      "url": "https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/isogeny_small_degree.html",
      "ref": "turn332524068search21",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 3 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Revisiting the Gross–Zagier discriminant formula",
      "url": "https://www.researchgate.net/publication/342412025_Revisiting_the_Gross-Zagier_discriminant_formula",
      "ref": "turn332524068search22",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 6.5 years ago",
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Elliptic Modular Forms and Their Applications",
      "url": "https://studyres.com/doc/7907375/elliptic-modular-forms-and-their-applications?page=24",
      "ref": "turn332524068search23",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last week"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Small Central $L$-Values of Prime Quadratic Twists of Elliptic Curves under the Generalized Riemann Hypothesis",
      "url": "https://arxiv.org/abs/2611.38650",
      "ref": "turn332524068academia31",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: last week"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Elements of given order in Tate-Shafarevich groups of abelian varieties in quadratic twist families",
      "url": "https://arxiv.org/abs/1904.00116",
      "ref": "turn332524068academia32",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 7.7 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "On quadratic twists of elliptic curves and some applications of a refined version of Yu's formula",
      "url": "https://arxiv.org/abs/1003.4393",
      "ref": "turn332524068academia33",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 16.7 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Tate–Shafarevich group",
      "url": "https://en.wikipedia.org/wiki/Tate%E2%80%93Shafarevich_group",
      "ref": "turn332524068search34",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 6 days ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Hasse principle",
      "url": "https://en.wikipedia.org/wiki/Hasse_principle",
      "ref": "turn332524068search35",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 3 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Shafarevich–Weil theorem",
      "url": "https://en.wikipedia.org/wiki/Shafarevich%E2%80%93Weil_theorem",
      "ref": "turn332524068search36",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 9 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Manin obstruction",
      "url": "https://en.wikipedia.org/wiki/Manin_obstruction",
      "ref": "turn332524068search37",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 1.3 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Twists of elliptic curves",
      "url": "https://en.wikipedia.org/wiki/Twists_of_elliptic_curves",
      "ref": "turn332524068search38",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 10 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Hasse–Minkowski theorem",
      "url": "https://en.wikipedia.org/wiki/Hasse%E2%80%93Minkowski_theorem",
      "ref": "turn332524068search39",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 6 days ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    }
  ]
}
~~~


### Exposure event 3

~~~json
{
  "event": "public_search",
  "time_utc": "2026-12-07T02:20:59.708Z",
  "queries": [
    "Dongxi Ye Fricke groups Gross Zagier CM value formula Hauptmodul p*",
    "\"X_0(17)\" \"y\" \"elliptic\" 17a"
  ],
  "search_system": "system1",
  "sources": [
    {
      "title": "Gross–Zagier type CM value formulas on X0⁎(p)",
      "url": "https://www.sciencedirect.com/science/article/pii/S0022314X18302713",
      "ref": "turn738179584search0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Gross-Zagier Type CM Value Formulas on $X_{0}^{*}(p)$",
      "url": "https://arxiv.org/abs/1707.09712",
      "ref": "turn738179584academia7",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 9.4 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Dongxi Ye | ScienceDirect",
      "url": "https://www.sciencedirect.com/author/55588104600/dongxi-ye",
      "ref": "turn738179584search1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Gross-Zagier Type CM Value Formulas on $X_{0}^{*}(p)$",
      "url": "https://www.researchgate.net/publication/318814096_Gross-Zagier_Type_CM_Value_Formulas_on_X_0p",
      "ref": "turn738179584search2",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 4 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "GALOIS GROUPS VIA ATKIN-LEHNER TWISTS — 3",
      "url": "https://www.ams.org/proc/2007-135-03/S0002-9939-06-08493-0/S0002-9939-06-08493-0.pdf#page=3",
      "ref": "turn738179584search8",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 15.4 years ago",
        "Crawled: last week"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "**Example 2b.** The precedin",
      "url": "https://www.math.uchicago.edu/~emerton/pdffiles/galois-talk.pdf#page=4",
      "ref": "turn738179584search9",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 11.1 years ago",
        "Crawled: 3 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "7  Type \\(L_2(17)\\)",
      "url": "https://web.mat.upc.edu/joan.carles.lario/types.pdf#page=46",
      "ref": "turn738179584search10",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 3.5 years ago",
        "Crawled: 7 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Elliptic curves over the rational numbers — Sage 9.4 Reference Manual: Elliptic curves",
      "url": "https://sagemath.gitlab.io/documentation/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_rational_field.html",
      "ref": "turn738179584search3",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: today"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Ye D · *Sci China Math* · February 2022 · Vol. 65 · No. 2 · 225",
      "url": "https://files.sciengine.com/pdfs/1674-7283/683912ABF1FE47EDA517D9BD652AAB82.pdf#page=5",
      "ref": "turn738179584search11",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 4.9 years ago",
        "Crawled: 4 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "File: isogeny_small_degree.py | Debian Sources",
      "url": "https://sources.debian.org/src/sagemath/10.10-3/src/sage/schemes/elliptic_curves/isogeny_small_degree.py",
      "ref": "turn738179584search4",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "TRACES OF SINGULAR VALUES AND BORCHERDS PRODUCTS",
      "url": "https://www.cambridge.org/core/journals/bulletin-of-the-london-mathematical-society/article/abs/traces-of-singular-values-and-borcherds-products/F9223281868BD9C14E3EBE8980806A47",
      "ref": "turn738179584search5",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 20.2 years ago",
        "Crawled: 2 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Principal Moduli and Class Fields",
      "url": "https://academic.oup.com/blms/article-abstract/36/1/3/266169",
      "ref": "turn738179584search6",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 22.9 years ago",
        "Crawled: 3 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    }
  ]
}
~~~


### Exposure event 4

~~~json
{
  "event": "public_open",
  "time_utc": "2026-12-07T02:21:16.257Z",
  "sources": [
    {
      "url": "https://arxiv.org/pdf/1707.09712",
      "ref": "turn549170295view0",
      "author": "Dongxi Ye",
      "title": "Gross-Zagier Type CM Value Formulas on X_0^*(p)",
      "version": "arXiv:1707.09712v2, 1 September 2017",
      "pages_total": 14,
      "read_scope": "Tool-returned lines 0–488, PDF pages 1–6, through definition of regularized lift; especially Theorem 1.1 and remarks on pages 2–3. Later pages not yet read."
    },
    {
      "url": "https://www.ams.org/proc/2007-135-03/S0002-9939-06-08493-0/S0002-9939-06-08493-0.pdf",
      "ref": "turn549170295view1",
      "read_scope": "Failed open; no document content."
    }
  ]
}
~~~


### Exposure event 5

~~~json
{
  "event": "authorized_tooling_exposure",
  "time_utc": "2026-12-07T02:23:01.382Z",
  "source": "Parent message; no target mathematical content",
  "content_scope": "Working PARI/GP runtime location authorized: /workspace/scratch/6215ed17d0f0/tool_builds/pari-2.19.1/gp; executable and official help only, no target manuscript or sibling code."
}
~~~


### Exposure event 6

~~~json
{
  "event": "public_search_and_open",
  "time_utc": "2026-12-07T02:25:40.373Z",
  "queries": [
    "Gonzalez equations hyperelliptic modular curves 1991 794 17 quartic",
    "\"X_0(71)\" \"148\" \"122\"",
    "imaginary quadratic orders class number two complete list Watkins 2004 427"
  ],
  "search_system": "system1",
  "sources": [
    {
      "title": "Equations of hyperelliptic modular curves",
      "url": "https://www.numdam.org/item/AIF_1991__41_4_779_0/",
      "ref": "turn758134816search0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 36.0 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Equations of hyperelliptic modular curves",
      "url": "https://www.numdam.org/article/AIF_1991__41_4_779_0.pdf#page=17",
      "ref": "turn758134816search6",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 10 months ago",
        "Crawled: last week"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Rational torsion of J0(N) for hyperelliptic modular curves and families of Jacobians of genus 2 and genus 3 curves with a rational point of order 5,7 or 10",
      "url": "https://www.researchgate.net/publication/238845841_Rational_torsion_of_J0N_for_hyperelliptic_modular_curves_and_families_of_Jacobians_of_genus_2_and_genus_3_curves_with_a_rational_point_of_order_57_or_10",
      "ref": "turn758134816search1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Equations of hyperelliptic modular curves",
      "url": "https://www.numdam.org/article/AIF_1991__41_4_779_0.pdf#page=13",
      "ref": "turn758134816search7",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 10 months ago",
        "Crawled: last week"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "url": "https://arxiv.org/pdf/1707.09712",
      "ref": "turn758134816view0",
      "version": "arXiv:1707.09712v2 (1 Sep 2017)",
      "read_scope": "Open around line489 returned lines360–655, PDF pages5–8; Theorem2.5 Kim product normalization, start of smallCM setup."
    }
  ]
}
~~~


### Exposure event 7

~~~json
{
  "event": "public_open",
  "time_utc": "2026-12-07T02:30:14.282Z",
  "sources": [
    {
      "url": "https://www.numdam.org/article/AIF_1991__41_4_779_0.pdf",
      "ref": "turn639551868view0",
      "title": "Equations of hyperelliptic modular curves",
      "author": "Josep González Rovira",
      "version": "Annales de l'Institut Fourier 41(4),1991,779–795; digitized PDF18pages including cover",
      "read_scope": "Tool-returned lines0–114, PDFpages1–5, publishedpages779–782; introduction and general setup."
    },
    {
      "url": "https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html",
      "ref": "turn639551868view1",
      "title": "Catalogue of GP/PARI Functions: Elliptic curves",
      "version": "Live stable official documentation accessed2026-12-07; runtime independently reported2.19.1",
      "read_scope": "Tool-returned lines0–68, general structure definitions only."
    },
    {
      "url": "https://dlmf.nist.gov/8.19",
      "ref": "turn639551868view2",
      "title": "NIST DLMF §8.19 Generalized Exponential Integral",
      "version": "Live official reference accessed2026-12-07",
      "read_scope": "Tool-returned lines0–150, definition and integral representations8.19.1–8.19.4; later continued-fraction section not yet read."
    }
  ]
}
~~~


### Exposure event 8

~~~json
{
  "event": "public_search_and_find",
  "time_utc": "2026-12-07T02:32:17.622Z",
  "queries": [
    "Kolyvagin finiteness E(Q) Sha Weil curves L derivative nonzero 1988 pdf",
    "Watkins class numbers imaginary quadratic fields class number 2 427 pdf",
    "rational CM points X0 prime plus class number two rational singular moduli Fricke"
  ],
  "search_system": "system1",
  "sources": [
    {
      "title": "Math-Net.Ru",
      "url": "https://www.mathnet.ru/php/getFT.phtml?jrnid=im&paperid=1191&what=fullteng#page=2",
      "ref": "turn342055493search6",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 10 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "V. A. Kolyvagin, вЂњFiniteness of $E(\\mathbf Q)$ and $РЁ(E,\\mathbf Q)$ for a subclass of Weil curvesвЂќ, Math. USSR-Izv., 32:3 (1989), 523вЂ“541",
      "url": "https://www.mathnet.ru/eng/im1191",
      "ref": "turn342055493search0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 6 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Персоналии: Колывагин Виктор Александрович",
      "url": "https://www.mathnet.ru/php/person.phtml?option_lang=rus&personid=8907",
      "ref": "turn342055493search1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Class numbers of imaginary quadratic fields",
      "url": "https://magma.maths.usyd.edu.au/~watkins/papers/smallcn.pdf#page=1",
      "ref": "turn342055493search7",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "A005847 - OEIS",
      "url": "https://oeis.org/A005847",
      "ref": "turn342055493search2",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Equations For Modular Curves",
      "url": "https://paperzz.com/doc/8800933/equations-for-modular-curves",
      "ref": "turn342055493search3",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 31.0 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Milne: Jacobian Varieties",
      "url": "https://wstein.org/edu/Fall2003/252/references/rubin-kolyvagin/",
      "ref": "turn342055493search4",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "DLMF: §8.19 Generalized Exponential Integral ‣ Related Functions ‣ Chapter 8 Incomplete Gamma and Related Functions",
      "url": "https://dlmf.nist.gov/8.19",
      "ref": "turn342055493view0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: today"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Catalogue of GP/PARI Functions: Elliptic curves",
      "url": "https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html",
      "ref": "turn342055493view1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: today"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Equations of hyperelliptic modular curves",
      "url": "https://www.numdam.org/article/AIF_1991__41_4_779_0.pdf",
      "ref": "turn342055493view2",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: today"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "url": "https://dlmf.nist.gov/8.19",
      "ref": "turn342055493view0",
      "read_scope": "Find-returned lines23–51 and409–447, includes continued fraction8.19.17."
    },
    {
      "url": "https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html",
      "ref": "turn342055493view1",
      "read_scope": "Find-returned lines1776–1817; root-number and saturation function documentation."
    },
    {
      "url": "https://www.numdam.org/article/AIF_1991__41_4_779_0.pdf",
      "ref": "turn342055493view2",
      "read_scope": "Find-returned lines555–630, PDFpages16–17/published793–794; composite eta table and prime equation table through29."
    }
  ]
}
~~~


### Exposure event 9

~~~json
{
  "event": "public_open",
  "time_utc": "2026-12-07T02:33:09.350Z",
  "sources": [
    {
      "url": "https://www.numdam.org/article/AIF_1991__41_4_779_0.pdf",
      "ref": "turn883599089view0",
      "version": "Published1991",
      "read_scope": "Tool-returned lines300–479 PDFpages10–15, published787–792. Propositions4–8 and explicit eta/trace/squarefactor construction."
    },
    {
      "url": "https://www.numdam.org/article/AIF_1991__41_4_779_0.pdf",
      "ref": "turn883599089view1",
      "version": "Published1991",
      "read_scope": "Tool-returned lines482–673 PDFpages15–18, published792–795. All prime equations and explicit normalized q^-1+0 constant condition. The printed31 row appears with a minus4 fifth-degree coefficient, whereas the supplied target has plus4; this discrepancy is under independent verification."
    },
    {
      "url": "https://magma.maths.usyd.edu.au/~watkins/papers/smallcn.pdf",
      "ref": "turn883599089view2",
      "read_scope": "Failed open; no additional content beyond earlier search snippet."
    }
  ]
}
~~~


### Exposure event 10

~~~json
{
  "event": "public_search_and_open",
  "time_utc": "2026-12-07T02:37:06.082Z",
  "queries": [
    "\"Watkins\" \"Class numbers\" \"427\"",
    "\"On the Mordell–Weil and Shafarevich–Tate groups\" Kolyvagin",
    "\"Equations for Modular Curves\" Galbraith pdf CM"
  ],
  "search_system": "system1",
  "sources": [
    {
      "title": "Statistics of Class Groups",
      "url": "https://mcl.math.uic.edu/wp-content/uploads/2016/05/S16-SCG-poster.pdf#page=1",
      "ref": "turn529460916search7",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 10.6 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "File: cm.py | Debian Sources",
      "url": "https://sources.debian.org/src/sagemath/8.6-6/sage/src/sage/schemes/elliptic_curves/cm.py",
      "ref": "turn529460916search0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Class Number",
      "url": "https://mathworld.wolfram.com/ClassNumber.html",
      "ref": "turn529460916search1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: today"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "File: cm.py | Debian Sources",
      "url": "https://sources.debian.org/src/sagemath/7.4-9/sage/src/sage/schemes/elliptic_curves/cm.py",
      "ref": "turn529460916search2",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "V. A. Kolyvagin, вЂњOn the MordellвЂ“Weil and ShafarevichвЂ“Tate groups for Weil elliptic curvesвЂќ, Math. USSR-Izv., 33:3 (1989), 473вЂ“499",
      "url": "https://www.mathnet.ru/eng/im1225",
      "ref": "turn529460916search3",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 6 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Hyperelliptic modular curves",
      "url": "https://www.numdam.org/article/BSMF_1974__102__449_0.pdf",
      "ref": "turn529460916view0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: today"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "url": "https://www.numdam.org/article/BSMF_1974__102__449_0.pdf",
      "ref": "turn529460916view0",
      "title": "Hyperelliptic modular curves",
      "author": "Andrew P. Ogg",
      "version": "Bulletin de la Société Mathématique de France102(1974),449–462;15-page digitized PDF including cover",
      "read_scope": "Tool-returned lines0–150, PDFpages1–6, published449–453; Theorem2 and its prime-level genus/involution table read."
    }
  ]
}
~~~


### Exposure event 11

~~~json
{
  "event": "public_search",
  "time_utc": "2026-12-07T02:38:19.501Z",
  "queries": [
    "Mark Watkins \"Class numbers of imaginary\" \"907\" doi",
    "\"Gross Zagier Kolyvagin\" \"finite\" \"rank\" theorem research pdf"
  ],
  "search_system": "system1",
  "sources": [
    {
      "title": "Class numbers of imaginary quadratic fields",
      "url": "https://pascal-francis.inist.fr/vibad/index.php?action=getRecordDetail&idt=15540676",
      "ref": "turn518771175search0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 22.9 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Class numbers of imaginary quadratic fields",
      "url": "https://www.mendeley.com/catalogue/575ac5e2-c2b9-3266-8388-40ca23aaeefb/",
      "ref": "turn518771175search1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "MATHEMATICS OF COMPUTATION",
      "url": "https://citeseerx.ist.psu.edu/document?doi=07609b37a1f0de8e280eadd512c3a7ece678d140&repid=rep1&type=pdf#page=1",
      "ref": "turn518771175search6",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: last year"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Mathematics of Computation",
      "url": "https://doi.org/10.1090/mcom/3954",
      "ref": "turn518771175search2",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 2.7 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Class numbers of imaginary quadratic fields",
      "url": "https://oamonitor.ireland.openaire.eu/national/search/publication?pid=10.1090%2Fs0025-5718-03-01517-5",
      "ref": "turn518771175search3",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 23.2 years ago",
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "dblp: Mark Watkins",
      "url": "https://dblp.org/pid/74/38.html",
      "ref": "turn518771175search4",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "**236 — Gross – Kolyvagin’s work on modular elliptic curves**",
      "url": "https://users.dm.unipi.it/lombardo/Kolyvagin/Gross.pdf#page=2",
      "ref": "turn518771175search7",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 18.6 years ago",
        "Crawled: last week"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Explicit Heegner points: Kolyvagin's conjecture and non-trivial elements in the Shafarevich–Tate group",
      "url": "https://www.sciencedirect.com/science/article/pii/S0022314X08001212/pdf?md5=eae27e20de3eba42a03c98c87692d2d1&pid=1-s2.0-S0022314X08001212-main.pdf#page=2",
      "ref": "turn518771175search8",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 18.0 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "**Theorem 3",
      "url": "https://math.mcgill.ca/darmon/pub/Articles/Research/36.NSF-CBMS/chapter.pdf#page=50",
      "ref": "turn518771175search9",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 2 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Czechoslovak Mathematical Journal",
      "url": "https://articles.math.cas.cz/10.21136/CMJ.2026.0455-25",
      "ref": "turn518771175search5",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 7 months ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    }
  ]
}
~~~


### Exposure event 12

~~~json
{
  "event": "public_open",
  "time_utc": "2026-12-07T02:39:04.755Z",
  "sources": [
    {
      "url": "https://www.ams.org/journals/mcom/2004-73-246/S0025-5718-03-01517-5/S0025-5718-03-01517-5.pdf",
      "ref": "turn531263824view0",
      "read_scope": "Failed open; no contents."
    },
    {
      "url": "https://www.sciencedirect.com/science/article/pii/S0022314X08001212/pdf?md5=eae27e20de3eba42a03c98c87692d2d1&pid=1-s2.0-S0022314X08001212-main.pdf",
      "ref": "turn531263824view1",
      "read_scope": "Failed open; no contents beyond earlier indexed search snippet stating Theorem1.1 at p285."
    }
  ]
}
~~~


### Exposure event 13

~~~json
{
  "event": "public_search",
  "time_utc": "2026-12-07T02:41:18.508Z",
  "queries": [
    "site:magma.maths.usyd.edu.au/~watkins/papers/smallcn.pdf \"427\"",
    "site:math.auckland.ac.nz Galbraith \"Equations for Modular Curves\"",
    "\"Explicit Heegner points\" Jetchev Lauter Stein pdf"
  ],
  "search_system": "system1",
  "sources": [
    {
      "title": "Explicit Heegner points: Kolyvagin's conjecture and non-trivial elements in the Shafarevich–Tate group",
      "url": "https://www.sciencedirect.com/science/article/pii/S0022314X08001212",
      "ref": "turn158703681search0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 4 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Explicit Heegner Points: Kolyvagin’s Conjecture and",
      "url": "https://citeseerx.ist.psu.edu/document?doi=1dddcdb2a6132df8c53569298385813977480125&repid=rep1&type=pdf#page=1",
      "ref": "turn158703681search25",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: last year"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Explicit Heegner points: Kolyvagin's conjecture and non-trivial elements in the Shafarevich–Tate group",
      "url": "https://doi.org/10.1016%2Fj.jnt.2008.05.007",
      "ref": "turn158703681search1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 17.9 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Equations for Modular Curves",
      "url": "https://www.math.auckland.ac.nz/~sgal018/thesis.pdf#page=2",
      "ref": "turn158703681search26",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 15.5 years ago",
        "Crawled: 7 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "DIMITAR JETCHEV, KRISTIN LAUTER AND WILLIAM STEIN",
      "url": "https://wstein.org/misc/sagedays18_papers/jetchev-lauter-stein-explicit_Heegner_points_Kolyvagins_conjecture_and_nontrivial_elements_in_the_Shafarevich_Tate_group.pdf#page=6",
      "ref": "turn158703681search27",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 19.4 years ago",
        "Crawled: 7 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "# Explicit Heegner points: Kolyvagin’s conjecture and non-trivial elements in the Shafarevich-Tate group",
      "url": "https://wstein.org/papers/kolyconj/paper/jetchev-lauter-stein-kolyconj.pdf#page=1",
      "ref": "turn158703681search28",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 19.4 years ago",
        "Crawled: 3 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Dimitar Jetchev, Kristin Lauter and William Stein",
      "url": "https://wstein.org/misc/sagedays18_papers/jetchev-lauter-stein-explicit_Heegner_points_Kolyvagins_conjecture_and_nontrivial_elements_in_the_Shafarevich_Tate_group.pdf#page=12",
      "ref": "turn158703681search29",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 19.4 years ago",
        "Crawled: 7 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "# EXPLICIT HEEGNER POINTS",
      "url": "https://wstein.org/papers/kolyconj/paper/jetchev-lauter-stein-kolyconj.pdf#page=3",
      "ref": "turn158703681search30",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 19.4 years ago",
        "Crawled: 3 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Steven Galbraith Thesis",
      "url": "https://www.math.auckland.ac.nz/~sgal018/thesis.html",
      "ref": "turn158703681search3",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 31.0 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Kristin Estella Lauter | ScienceDirect",
      "url": "https://www.sciencedirect.com/author/6603558095/kristin-estella-lauter",
      "ref": "turn158703681search4",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Explicit Heegner Points: Kolyvagin's Conjecture and Non-trivial Elements in the Shafarevich-Tate Group",
      "url": "https://arxiv.org/abs/0707.0032",
      "ref": "turn158703681academia31",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 19.5 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Explicit Heegner Points: Kolyvagin's Conjecture and Non-trivial Elements in the Shafarevich-Tate Group",
      "url": "https://www.researchgate.net/publication/222655316_Explicit_Heegner_Points_Kolyvagin%27s_Conjecture_and_Non-trivial_Elements_in_the_Shafarevich-Tate_Group",
      "ref": "turn158703681search5",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "EPFL - Dimitar Jetchev",
      "url": "https://people.epfl.ch/dimitar.jetchev/?lang=en",
      "ref": "turn158703681search6",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Heegner points in Coleman families",
      "url": "https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12363",
      "ref": "turn158703681search7",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 6.4 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Heegner points in Coleman families",
      "url": "https://onlinelibrary.wiley.com/doi/10.1112/plms.12363",
      "ref": "turn158703681search8",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 6.4 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Explicit Heegner points: Kolyvagin&apos;s conjecture and non-trivial elements in the Shafarevich–Tate group",
      "url": "https://eurekamag.com/research/083/893/083893798.php",
      "ref": "turn158703681search9",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 17.9 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "au:Jetchev_D in:math - SciRate Search",
      "url": "https://scirate.com/search?q=au%3AJetchev_D+in%3Amath",
      "ref": "turn158703681search10",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "au:Stein_W in:math - SciRate Search",
      "url": "https://scirate.com/search?q=au%3AStein_W+in%3Amath",
      "ref": "turn158703681search11",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Heegner points on elliptic curves over the rational numbers - Elliptic curves",
      "url": "https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/heegner.html",
      "ref": "turn158703681search12",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: today"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Finite Fields",
      "url": "https://magma.maths.usyd.edu.au/magma/info/topic_com_rng_ffld",
      "ref": "turn158703681search13",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    }
  ]
}
~~~


### Exposure event 14

~~~json
{
  "event": "public_open",
  "time_utc": "2026-12-07T02:41:50.760Z",
  "sources": [
    {
      "url": "https://citeseerx.ist.psu.edu/document?doi=07609b37a1f0de8e280eadd512c3a7ece678d140&repid=rep1&type=pdf",
      "ref": "turn528088088view0",
      "read_scope": "Failed open; no contents."
    },
    {
      "url": "https://www.math.auckland.ac.nz/~sgal018/thesis.pdf",
      "ref": "turn528088088view1",
      "title": "Equations for Modular Curves",
      "author": "Steven D. Galbraith",
      "version": "Oxford DPhil thesis, MichaelmasTerm1996;97PDFpages",
      "read_scope": "Tool-returned lines0–141, PDFpages1–7; title/abstract/contents/introduction only."
    },
    {
      "url": "https://arxiv.org/pdf/0707.0032",
      "ref": "turn528088088view2",
      "title": "Explicit Heegner Points: Kolyvagin's Conjecture and Non-trivial Elements in the Shafarevich-Tate Group",
      "authors": "Dimitar Jetchev, Kristin Lauter, William Stein",
      "version": "arXiv:0707.0032v1,30June2007;20PDFpages",
      "read_scope": "Tool-returned lines0–132, PDFpages1–4; Theorem1.1 at p2 asserts rank equality only in this preprint; ring-class-field Heegner definitions at p3. Published2009 search snippet contains the added finite-Sha clause; version difference explicitly retained."
    }
  ]
}
~~~


### Exposure event 15

~~~json
{
  "event": "public_open_and_find",
  "time_utc": "2026-12-07T02:45:09.829Z",
  "sources": [
    {
      "url": "https://wstein.org/papers/kolyconj/paper/jetchev-lauter-stein-kolyconj.pdf",
      "ref": "turn494262828view0",
      "title": "Explicit Heegner points: Kolyvagin's conjecture and non-trivial elements in the Shafarevich-Tate group",
      "authors": "Jetchev,Lauter,Stein",
      "version": "Author-hosted18-page final-style PDF, undated file; corresponds to published2009JNTarticle",
      "read_scope": "Tool-returned lines0–64, PDFpages1–2. Theorem1.1 at p1 includes finite Sha and analytic/algebraic rank equality, exactly the imported theorem."
    },
    {
      "url": "https://pari.math.u-bordeaux.fr/dochtml/html-stable/Modular_forms.html",
      "ref": "turn494262828view1",
      "version": "Live stable official docs, accessed2026-12-07",
      "read_scope": "Tool-returned lines0–91; exact algebraic cusp-space bases and Fourier coefficients documented."
    },
    {
      "url": "https://www.math.auckland.ac.nz/~sgal018/thesis.pdf",
      "ref": "turn494262828view2",
      "version": "Oxford1996DPhil thesis",
      "read_scope": "Find-returned lines6029–6245, PDFpages85–88/published79–82. CM reciprocity/oriented-isogeny orbit criterion; complete29 class-number-two order list; rationality discussion. Read after independently deriving and coding the candidate criterion and all121 interval checks."
    },
    {
      "url": "https://www.math.auckland.ac.nz/~sgal018/thesis.pdf",
      "ref": "turn494262828view3",
      "read_scope": "Find for13 orders returned no match; no new content."
    }
  ]
}
~~~


### Exposure event 16

~~~json
{
  "event": "public_open_and_find",
  "time_utc": "2026-12-07T02:49:04.220Z",
  "sources": [
    {
      "url": "https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/cm.html",
      "ref": "turn140168565view0",
      "version": "Sage10.10 reference manual",
      "read_scope": "Tool-returned lines0–179; order-class-number formula cites Cox1989Theorem7.24, plus rational CM j list."
    },
    {
      "url": "https://magma.maths.usyd.edu.au/~watkins/papers/smallcn.pdf#page=1",
      "ref": "turn140168565view1",
      "title": "Class numbers of imaginary quadratic fields",
      "author": "Mark Watkins",
      "version": "Author-hosted preprint retrieved through indexed-search reference; displayed printed pagination22–23 near final table; not publisher32-page typesetting",
      "read_scope": "Find-returned lines925–1019: final computational completeness paragraph, completeh<=100number/maxdiscriminanttable, bibliography. Imported only rows h1:(9,163),h2:(18,427) and unconditional completeness; no other results imported."
    }
  ]
}
~~~


### Exposure event 17

~~~json
{
  "event": "public_search_and_open",
  "time_utc": "2026-12-07T02:49:55.296Z",
  "queries": [
    "Schofer Borcherds forms generalizations singular moduli kappa m ramified ord q m discriminant formula",
    "\"Gross–Zagier type CM value\" \"correction\" Ye"
  ],
  "search_system": "system1",
  "sources": [
    {
      "title": "Borcherds Forms and Generalizations of Singular Moduli",
      "url": "https://drum.lib.umd.edu/items/cfc93029-122f-49bc-bb83-90d1090ed482",
      "ref": "turn935577476search0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 21.7 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Explicit methods for Shimura curves",
      "url": "https://www.birs.ca/workshops/2016/16w5009/files/ExplicitMethods-Banff.pdf#page=85",
      "ref": "turn935577476search8",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 1.9 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Special values of hypergeometric functions and periods of CM elliptic curves",
      "url": "https://www.researchgate.net/publication/274263425_Special_values_of_hypergeometric_functions_and_periods_of_CM_elliptic_curves",
      "ref": "turn935577476search1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 9.0 years ago",
        "Crawled: 4 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Borcherds forms and generalizations of singular moduli",
      "url": "https://www.degruyterbrill.com/document/doi/10.1515/CRELLE.2009.025/html",
      "ref": "turn935577476search2",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 17.8 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "The second method is to realize mer",
      "url": "https://www.ams.org/tran/2018-370-09/S0002-9947-2017-07134-8/S0002-9947-2017-07134-8.pdf#page=2",
      "ref": "turn935577476search9",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 11.7 years ago",
        "Crawled: last week"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Singular Moduli of Shimura Curves",
      "url": "https://citeseerx.ist.psu.edu/document?doi=ec69e2642734b5d4b283d12f16894b3139931650&repid=rep1&type=pdf#page=2",
      "ref": "turn935577476search10",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: last year"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Gross–Zagier type CM value formulas on X0⁎(p)",
      "url": "https://www.sciencedirect.com/science/article/pii/S0022314X18302713",
      "ref": "turn935577476search3",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Difference of a Hauptmodul for $\\boldsymbol\\Gamma_{\\boldsymbol0}{\\boldsymbol(}{\\boldsymbol~N}\\boldsymbol)$ and certain Gross-Zagier type CM value formulas",
      "url": "https://www.sciengine.com/doi/10.1007/s11425-019-1830-3",
      "ref": "turn935577476search4",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 5.6 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Revisiting the Gross–Zagier discriminant formula",
      "url": "https://onlinelibrary.wiley.com/doi/abs/10.1002/mana.201900298",
      "ref": "turn935577476search5",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 6.5 years ago",
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Revisiting the Gross–Zagier discriminant formula",
      "url": "https://www.researchgate.net/publication/342412025_Revisiting_the_Gross-Zagier_discriminant_formula",
      "ref": "turn935577476search6",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 6.5 years ago",
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "url": "https://arxiv.org/pdf/1707.09712",
      "ref": "turn935577476view0",
      "version": "arXiv1707.09712v2,1Sep2017",
      "read_scope": "Tool-returned lines686–813,PDFpages8–9; explicit negative-binary Eisenstein coefficient Theorem3.2 (including v_q(mD) for ramifiedq); SchoferTheorem3.3; lattice definitions."
    },
    {
      "url": "https://arxiv.org/pdf/1707.09712",
      "ref": "turn935577476view1",
      "version": "Samev2",
      "read_scope": "Tool-returned lines989–1189,PDFpages11–12; Proposition4.3 normalization and explicit perpendicular/gluing lattice calculations."
    }
  ]
}
~~~


### Exposure event 18

~~~json
{
  "event": "public_search_and_open",
  "time_utc": "2026-12-07T02:50:22.383Z",
  "queries": [
    "Chang Heon Kim \"Traces of singular values and Borcherds products\" pdf",
    "Schofer Borcherds forms singular moduli arxiv 0603714"
  ],
  "search_system": "system1",
  "sources": [
    {
      "title": "Traces of Singular Values and Borcherds Products",
      "url": "https://londmathsoc.onlinelibrary.wiley.com/doi/pdf/10.1112/S0024609306018789",
      "ref": "turn821931794search0",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 20.2 years ago",
        "Crawled: 3 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Traces of singular values and Borcherds products",
      "url": "https://arxiv.org/abs/math/0305183",
      "ref": "turn821931794academia6",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 23.6 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Borcherds Forms and Generalizations of Singular Moduli",
      "url": "https://arxiv.org/abs/math/0603714",
      "ref": "turn821931794academia7",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 20.7 years ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "TRACES OF SINGULAR VALUES AND BORCHERDS PRODUCTS",
      "url": "https://www.cambridge.org/core/journals/bulletin-of-the-london-mathematical-society/article/abs/traces-of-singular-values-and-borcherds-products/F9223281868BD9C14E3EBE8980806A47",
      "ref": "turn821931794search1",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 20.2 years ago",
        "Crawled: 2 weeks ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Borcherds Forms and Generalizations of Singular Moduli",
      "url": "https://drum.lib.umd.edu/items/cfc93029-122f-49bc-bb83-90d1090ed482",
      "ref": "turn821931794search2",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 21.7 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Borcherds forms and generalizations of singular moduli",
      "url": "https://www.degruyterbrill.com/document/doi/10.1515/CRELLE.2009.025/html",
      "ref": "turn821931794search3",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 17.8 years ago",
        "Crawled: last month"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "title": "Borcherds Forms and Generalizations of Singular Moduli",
      "url": "https://drum.lib.umd.edu/items/cfc93029-122f-49bc-bb83-90d1090ed482/full",
      "ref": "turn821931794search4",
      "read_scope": "Search result title, URL, metadata and returned snippet only; not opened.",
      "retrieval_date_metadata": [
        "Published: 21.7 years ago",
        "Crawled: 2 months ago"
      ],
      "snippet_exposure": "Returned search snippet was seen; its raw text is not retained. Scope and source identity remain recorded."
    },
    {
      "url": "https://arxiv.org/pdf/1707.09712",
      "ref": "turn821931794view0",
      "version": "arXiv1707.09712v2",
      "read_scope": "Tool-returned lines740–904,PDFpages9–10; CMcycle construction and lattice/CMintegral embedding details."
    },
    {
      "url": "https://arxiv.org/pdf/1707.09712",
      "ref": "turn821931794view1",
      "version": "Samev2",
      "read_scope": "Tool-returned lines1106–1262,PDFpages11–13; explicitgluing/equation4.6reindexing andnoncoprime remark."
    }
  ]
}
~~~


### Exposure event 19

~~~json
{
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/math/0305183",
  "version": "arXiv:math/0305183v2,14 May2003",
  "ref": "turn944529469view0",
  "scope": "PDF pp1-2,returned lines0-116; introduction and Heegner-point convention; first output truncated before compaction and then inspected from retained toolresult",
  "utc": "2026-12-07T02:53:54.178216+00:00"
}
~~~


### Exposure event 20

~~~json
{
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/math/0603714",
  "version": "arXiv:math/0603714v1,30 March2006",
  "ref": "turn944529469view1",
  "scope": "PDF pp1-2,returned lines0-100; definitions and divisor of Psi squared; first output truncated before compaction and then inspected from retained toolresult",
  "utc": "2026-12-07T02:53:54.178243+00:00"
}
~~~


### Exposure event 21

~~~json
{
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/1707.09712",
  "version": "arXiv:1707.09712v2,1 September2017",
  "ref": "turn944529469view2",
  "scope": "PDF pp9-12,returned lines776-1105; CM cycle identification,Propositions4.2 and4.3,beginning lattice computations; first output truncated before compaction then inspected from retained toolresult",
  "utc": "2026-12-07T02:53:54.178252+00:00"
}
~~~


### Exposure event 22

~~~json
{
  "utc": "2026-12-07T02:54:02.142433+00:00",
  "kind": "public_primary_find",
  "url": "https://arxiv.org/pdf/math/0305183",
  "ref": "turn892852813view0",
  "scope": "find Theorem3.1;returned noncontiguous lines131-135,341-358,907-972,1288-1339,1340-1419,1964-2006;obstruction space,product multiplicity and incidentally twisted products"
}
~~~


### Exposure event 23

~~~json
{
  "utc": "2026-12-07T02:54:02.142458+00:00",
  "kind": "public_primary_find",
  "url": "https://arxiv.org/pdf/math/0305183",
  "ref": "turn892852813view1",
  "scope": "find principal:no match"
}
~~~


### Exposure event 24

~~~json
{
  "utc": "2026-12-07T02:54:02.142466+00:00",
  "kind": "public_primary_find",
  "url": "https://arxiv.org/pdf/math/0603714",
  "ref": "turn892852813view2",
  "scope": "find Corollary3.5;returned PDFpp26-28,lines2547-2719"
}
~~~


### Exposure event 25

~~~json
{
  "utc": "2026-12-07T02:54:02.142471+00:00",
  "kind": "public_primary_find",
  "url": "https://arxiv.org/pdf/math/0603714",
  "ref": "turn892852813view3",
  "scope": "find Corollary3.4;returned PDFpp25-28,lines2379-2705"
}
~~~


### Exposure event 26

~~~json
{
  "utc": "2026-12-07T02:54:09.388728+00:00",
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/math/0305183",
  "ref": "turn480075784view0",
  "scope": "open lines96-174,PDFpp2-3:existence of normalized weak modular forms,trace polynomials"
}
~~~


### Exposure event 27

~~~json
{
  "utc": "2026-12-07T02:54:09.388756+00:00",
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/math/0305183",
  "ref": "turn480075784view1",
  "scope": "open lines884-1043,PDFpp10-12:Theorem3.3 and equations14-16,principal coefficients and product multiplicities"
}
~~~


### Exposure event 28

~~~json
{
  "utc": "2026-12-07T02:54:09.388765+00:00",
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/math/0305183",
  "ref": "turn480075784view2",
  "scope": "open lines623-876,PDFpp8-10:scalar-vector transformation,exceptional p2 verification"
}
~~~


### Exposure event 29

~~~json
{
  "utc": "2026-12-07T02:54:09.388773+00:00",
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/1707.09712",
  "ref": "turn480075784view3",
  "scope": "open lines603-685,PDFpp7-8:CM-cycle and Eisenstein definitions"
}
~~~


### Exposure event 30

~~~json
{
  "utc": "2026-12-07T02:54:24.623437+00:00",
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/math/0305183",
  "ref": "turn868244092view0",
  "scope": "open PDFpp3-4 lines169-216:all15-prime scope and extension of product formula"
}
~~~


### Exposure event 31

~~~json
{
  "utc": "2026-12-07T02:54:24.623496+00:00",
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/math/0305183",
  "ref": "turn868244092view1",
  "scope": "open PDFpp6-8 lines379-622:scalar-vector coefficient normalization and Weil transformation"
}
~~~


### Exposure event 32

~~~json
{
  "utc": "2026-12-07T02:54:24.623508+00:00",
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/1707.09712",
  "ref": "turn868244092view2",
  "scope": "open PDFpp8-9 lines664-775:Theorem3.2 inert/ramified local coefficients,Theorem3.3 CM mass"
}
~~~


### Exposure event 33

~~~json
{
  "utc": "2026-12-07T02:54:24.623516+00:00",
  "kind": "public_primary_open",
  "url": "https://arxiv.org/pdf/math/0603714",
  "ref": "turn868244092view3",
  "scope": "open PDFpp14-16 lines1188-1349:measure and finite CM sum normalization"
}
~~~


### Exposure event 34

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "La conjecture de Weil : I",
  "url": "https://numdam.org/articles/10.1007/BF02684373/",
  "ref": "turn971095214search0",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 35

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "La conjecture de Weil : I",
  "url": "https://doi.org/10.1007/bf02684373",
  "ref": "turn971095214search1",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 36

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "La conjecture de Weil : I",
  "url": "https://www.numdam.org/articles/10.1007/BF02684373/",
  "ref": "turn971095214search2",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 37

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "La conjecture de Weil I",
  "url": "https://publications.ias.edu/book/export/html/368",
  "ref": "turn971095214search3",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 38

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "# THE WEIL CONJECTURE. I",
  "url": "https://jmilne.org/math/Documents/DeligneWeilI.pdf#page=1",
  "ref": "turn971095214search12",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 39

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "La conjecture de Weil I | publications.ias.edu",
  "url": "https://publications.ias.edu/node/368",
  "ref": "turn971095214search4",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 40

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "La conjecture de Weil I.",
  "url": "https://scispace.com/pdf/la-conjecture-de-weil-i-53ttkzhsvb.pdf#page=1",
  "ref": "turn971095214search13",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 41

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Weil Conjectures I (translation of La Conjecture de Weil I by Pierre Deligne)",
  "url": "https://www.researchgate.net/publication/326696765_Weil_Conjectures_I_translation_of_La_Conjecture_de_Weil_I_by_Pierre_Deligne",
  "ref": "turn971095214search5",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 42

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Twists, level N and Hecke's converse theorem · Modular forms",
  "url": "https://kokunoyumeto.github.io/open-math-courses-public/courses/LG-MF/LG-MF-12.html",
  "ref": "turn971095214search6",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 43

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "ANNALES SCIENTIFIQUES DE L’É.N.S.PIERRE DELIGNE",
  "url": "https://www.numdam.org/article/ASENS_1974_4_7_4_507_0.pdf#page=25",
  "ref": "turn971095214search14",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 44

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Weil Conjectures I (translation of La Conjecture de Weil I by Pierre Deligne)",
  "url": "https://www.academia.edu/77642771/Weil_Conjectures_I_translation_of_La_Conjecture_de_Weil_I_by_Pierre_Deligne_",
  "ref": "turn971095214search7",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 45

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Bibliographie",
  "url": "https://www.numdam.org/item/CIF_1975__10__A6_0/",
  "ref": "turn971095214search8",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 46

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Formes modulaires de poids $1$",
  "url": "https://www.numdam.org/articles/10.24033/asens.1277/",
  "ref": "turn971095214search9",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 47

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "publications.ias.edu",
  "url": "https://publications.ias.edu/deligne/paper/368",
  "ref": "turn971095214search10",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 48

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "SÉMINAIRE N. BOURBAKI",
  "url": "https://www.numdam.org/item/SB_1974-1975__17__183_0.pdf#page=38",
  "ref": "turn971095214search15",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 49

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Galois representations",
  "url": "https://www.numdam.org/item/AFST_2004_6_13_1_73_0/",
  "ref": "turn971095214search11",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 50

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Bibliography 113",
  "url": "https://www.math.purdue.edu/~jlipman/MA598/Serre-Course%20in%20Arithmetic.pdf#page=123",
  "ref": "turn971095214search16",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 51

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Mathematical",
  "url": "https://www.ams.org/books/surv/291/surv291-endmatter.pdf#page=21",
  "ref": "turn971095214search17",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 52

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Conjecture de Ramanujan",
  "url": "https://fr.wikipedia.org/wiki/Conjecture_de_Ramanujan",
  "ref": "turn971095214search18",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 53

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "André Weil",
  "url": "https://en.wikipedia.org/wiki/Andr%C3%A9_Weil",
  "ref": "turn971095214search19",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 54

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Pierre Deligne",
  "url": "https://de.wikipedia.org/wiki/Pierre_Deligne",
  "ref": "turn971095214search20",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 55

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Pierre Deligne",
  "url": "https://en.wikipedia.org/wiki/Pierre_Deligne",
  "ref": "turn971095214search21",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 56

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Riemann hypothesis",
  "url": "https://en.wikipedia.org/wiki/Riemann_hypothesis",
  "ref": "turn971095214search22",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 57

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "search_result_metadata",
  "title": "Arithmetic geometry",
  "url": "https://en.wikipedia.org/wiki/Arithmetic_geometry",
  "ref": "turn971095214search23",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "searchresult snippet returned and seen; not opened"
}
~~~


### Exposure event 58

~~~json
{
  "utc": "2026-12-07T02:56:52.134Z",
  "kind": "public_primary_open",
  "title": "",
  "url": "https://arxiv.org/pdf/1707.09712",
  "ref": "turn971095214view0",
  "query": "Deligne1974 La conjecture de Weil I numdam273307 theorem8.2 modular forms",
  "scope": "YePDFpp12-14 returnedlines1199-1434:remaininglattice snippets,Hilbertclasspolynomialexamples,andreferences"
}
~~~


### Exposure event 59

~~~json
{
  "utc": "2026-12-07T02:57:01.780Z",
  "kind": "search_result_metadata",
  "title": "SCIENCE CHINA",
  "url": "https://people.math.wisc.edu/~tonghaiyang/EisensteinFinal2010.pdf#page=1",
  "ref": "turn754473471search4",
  "query": "Kudla Yang Eisenstein series for SL2 2010 pdf22752316",
  "scope": "returned search snippets,not opened"
}
~~~


### Exposure event 60

~~~json
{
  "utc": "2026-12-07T02:57:01.780Z",
  "kind": "search_result_metadata",
  "title": "KUDLA Stephen S. et al. *Sci China Math* September 2010 Vol. 53 No. 9 2277",
  "url": "https://people.math.wisc.edu/~tonghaiyang/EisensteinFinal2010.pdf#page=3",
  "ref": "turn754473471search5",
  "query": "Kudla Yang Eisenstein series for SL2 2010 pdf22752316",
  "scope": "returned search snippets,not opened"
}
~~~


### Exposure event 61

~~~json
{
  "utc": "2026-12-07T02:57:01.780Z",
  "kind": "search_result_metadata",
  "title": "Vita",
  "url": "https://people.math.wisc.edu/~tonghaiyang/publ.html",
  "ref": "turn754473471search0",
  "query": "Kudla Yang Eisenstein series for SL2 2010 pdf22752316",
  "scope": "returned search snippets,not opened"
}
~~~


### Exposure event 62

~~~json
{
  "utc": "2026-12-07T02:57:01.780Z",
  "kind": "search_result_metadata",
  "title": "Search Results | Scholarly Articles, Journals, and E-Books | EBSCOhost",
  "url": "https://openurl.ebsco.com/results?bquery=AU+Tonghai+Yang&page=1&sid=ebsco%3Aocu_results%3Acache",
  "ref": "turn754473471search1",
  "query": "Kudla Yang Eisenstein series for SL2 2010 pdf22752316",
  "scope": "returned search snippets,not opened"
}
~~~


### Exposure event 63

~~~json
{
  "utc": "2026-12-07T02:57:01.780Z",
  "kind": "search_result_metadata",
  "title": "Search Results | Scholarly Articles, Journals, and E-Books | EBSCOhost",
  "url": "https://openurl.ebsco.com/results?bquery=AU+Kudla%2C+Stephen&link_origin=&searchDescription=Kudla%2C+Stephen&sid=ebsco%3Aocu%3Arecord",
  "ref": "turn754473471search2",
  "query": "Kudla Yang Eisenstein series for SL2 2010 pdf22752316",
  "scope": "returned search snippets,not opened"
}
~~~


### Exposure event 64

~~~json
{
  "utc": "2026-12-07T02:57:01.780Z",
  "kind": "search_result_metadata",
  "title": "On the distribution of critical points of the Eisenstein series $E_6$ and monodromy interpretation",
  "url": "https://www.researchgate.net/publication/392405708_On_the_distribution_of_critical_points_of_the_Eisenstein_series_E_6_and_monodromy_interpretation",
  "ref": "turn754473471search3",
  "query": "Kudla Yang Eisenstein series for SL2 2010 pdf22752316",
  "scope": "returned search snippets,not opened"
}
~~~


### Exposure event 65

~~~json
{
  "utc": "2026-12-07T02:57:01.780Z",
  "kind": "public_primary_open",
  "title": "La conjecture de Weil : I",
  "url": "https://www.numdam.org/article/PMIHES_1974__43__273_0.pdf",
  "ref": "turn754473471view0",
  "query": "Kudla Yang Eisenstein series for SL2 2010 pdf22752316",
  "scope": "DeligneoriginalPDFpp1-6,lines0-175:introduction,FrobeniusboundTheorem1.6"
}
~~~


### Exposure event 66

~~~json
{
  "utc": "2026-12-07T02:57:08.914429+00:00",
  "kind": "public_primary_read",
  "url": "https://people.math.wisc.edu/~tonghaiyang/EisensteinFinal2010.pdf",
  "ref": "turn259571951view0",
  "scope": "Publishedfinal2010,PDFp1 lines0-38,abstract/introduction only"
}
~~~


### Exposure event 67

~~~json
{
  "utc": "2026-12-07T02:57:08.914556+00:00",
  "kind": "public_primary_read",
  "url": "https://www.numdam.org/article/PMIHES_1974__43__273_0.pdf",
  "ref": "turn259571951view1",
  "scope": "find8.2returned noncontiguouslines602-799,1064-1199;Theorem8.2 publishedp302 read plus incidentalLefschetz/application fragments"
}
~~~


### Exposure event 68

~~~json
{
  "utc": "2026-12-07T02:57:15.237283+00:00",
  "kind": "public_primary_find",
  "url": "https://people.math.wisc.edu/~tonghaiyang/EisensteinFinal2010.pdf",
  "ref": "turn867460273view0",
  "scope": "findDiff,PDFpp30-31 lines4070-4138:positive andnegative Fourier derivative formulas"
}
~~~


### Exposure event 69

~~~json
{
  "utc": "2026-12-07T02:57:15.237309+00:00",
  "kind": "public_primary_find",
  "url": "https://people.math.wisc.edu/~tonghaiyang/EisensteinFinal2010.pdf",
  "ref": "turn867460273view1",
  "scope": "findramifiedquadratic:no match"
}
~~~


### Exposure event 70

~~~json
{
  "utc": "2026-12-07T02:57:15.237317+00:00",
  "kind": "public_primary_find",
  "url": "https://people.math.wisc.edu/~tonghaiyang/EisensteinFinal2010.pdf",
  "ref": "turn867460273view2",
  "scope": "findTheorem6.2 returns PDFpp26-29 lines3241-3985:noncontiguous rank-one theta formulas and beginning section7,incidental exposure"
}
~~~


### Exposure event 71

~~~json
{
  "kind": "public_primary_open",
  "url": "https://people.math.wisc.edu/~tonghaiyang/EisensteinFinal2010.pdf",
  "ref": "turn294382259view0",
  "version": "Published2010 ScienceChinaMathematics53(9),2275–2316",
  "scope": "Returnedlines3622–4212,PDFpp28–31:incidentalsection6,fullsection7hypotheses,Proposition7.1,Theorem7.2,beginningsection8. Localformula validforarbitraryfundamentaldiscriminantsincludingeven. Entrydelayedbyhostofflineerrorandretainedintool/sessionstateuntilrecovery.",
  "utc": "2026-12-07T03:09:34.620794+00:00"
}
~~~


### Exposure event 72

~~~json
{
  "kind": "infrastructure_event",
  "scope": "Hostofflineatapprox03:03–03:08UTC;exec_commandandapply_patchfailed.No manuscriptaccessorfilelossobserved. Threeownproofdraftpartsretainedinfunctions.store,andwrittenafterowninput/outputverificationonrecovery.",
  "utc": "2026-12-07T03:09:34.620818+00:00"
}
~~~


### Exposure event 73

~~~json
{
  "kind": "computational_tooling_exposure",
  "scope": "PARI/GP2.19.1 authorizedexecutableonly;officialhelp consulted for ellrank,elltwist,ell2cover,ellheegner,ellheight,ellsaturation,ellratpoints,mfinit,mfbasis,mfcoefs,mfheckemat,ellan,polclass. Exactmodularbases,Heckematrices,coefficients,pointsearchesandclasspolynomialsused;rankboundsandheuristicnumericanswersnotproofinputs. SymPy1.14.0 exactfactorization,Kroneckersymbols,polynomialarithmetic. Alltarget-specificprogramswrittenbythisagent;noneimported.",
  "utc": "2026-12-07T03:09:34.620846+00:00"
}
~~~


### Exposure event 74

~~~json
{
  "kind": "independence_closure",
  "scope": "No targetmanuscript,otherworkspaceproofs,notes,records,orsiblingcodehavebeenread. Initialstatementinputandexplicitformulaauxiliariesweredisclosed. Parentmessageslimitedtotaskscope,authorizedruntimepath,status,andinfrastructure. Otherownsavedoutputswereverifiedafterrecovery.",
  "utc": "2026-12-07T03:09:34.620852+00:00"
}
~~~


### Exposure event 75

~~~json
{
  "utc": "2026-12-07T03:11:00.893041+00:00",
  "kind": "inventory_format_correction",
  "scope": "Initial metadata fields in119search-result records inadvertently retained raw returned snippets. Before freeze these fields were removed and replaced by date metadata plus an explicit snippet-exposure marker. Every URL,sourceID,title,query,readscope,andversion remains retained. No raw external source excerpts remain in the final inventory. This correction does not conceal the earlier storage error."
}
~~~


## Annex J. Existing exact artifact hashes at mathematical freeze

The separate manifest provides the authoritative freeze time and the hash of this complete proof. The following files existed before that freeze and are the exact outputs and algorithms referred to above. The portable rerun receipt is deliberately absent because that gate was pending.

| artifact relative to audit_work | bytes | SHA256 |
| --- | --- | --- |
| records/p06_fresh_analytic.json | 30705 | 777f4730273f2a16bc1e8deb13a9b32e1c241c18353d722fee4217b197c7807b |
| records/p06_fresh_arithmetic.json | 248553 | 1fb1126c401402b47f909124325f63464b32637e79e55438deddabdb4c23a0c6 |
| records/p06_fresh_cm.json | 81451 | 285e0cd9fcf4fa7d64b85eca27a906f0474fed12227c0b0142638c76b5aef344 |
| records/p06_fresh_cm_stdout.txt | 12152 | a5f71cf86a9e65901ef5cd117e87e0c2d03dbfe5468d36b98f146b6d84c4398e |
| records/p06_fresh_coefficients.txt | 516717 | cb12b747a4e31572753d9b7054e797f8377fc88771142460839ac351bf563ad4 |
| records/p06_fresh_covers.json | 11031 | 30944ee2840e0bd6ebbc2bff57d6cc5734bd6a3cacad38be6c893cce9d44cf6c |
| records/p06_fresh_evaluation_forms.json | 189402 | 210fdd61f2387ca76b6017fc86abefab4b4508c65473a4a2cd27779c328678cf |
| records/p06_fresh_exposures.jsonl | 89178 | 04c6c57e0f3175fd215b7384e8b6e1c6d9a8d93921af1f9b5e7259224ab475ad |
| records/p06_fresh_final_controls.json | 59622 | d13d4c5a539254d56886df06301b77ac3eb2fe84e4f433859fcff4a98c3ed6d0 |
| records/p06_fresh_general2.json | 174642 | 21c53a8d74df0682b212b3bcf6c00fd9455615ca072628661b2884c1fc639b26 |
| records/p06_fresh_general_symmetry.json | 130902 | 2a60b523db5425dd85e62abf6ba95c903735cb56a581c3e1b3415685245d1aa7 |
| records/p06_fresh_local.json | 562085 | f86f55f99b89915135f262591628870dec722e22cc843f4dff19848f2142e765 |
| records/p06_fresh_modular_basis.txt | 11220 | d22815824aa5ddf567e336e4e90435def327154f4dd65606a5200ae6f38f889b |
| records/p06_fresh_modular_basis1500.txt | 185620 | f37e6567fe501079470c027e26d7cc95a4589cd53dc67a853b6ea89977e9a5d0 |
| records/p06_fresh_polclass.txt | 2561 | 54f0df53071e721cdd5c21a2c239906709ab25485f72b2ab595bac331c2ec5aa |
| records/p06_fresh_progress.md | 317 | 753b9bb5fb25b8c44b0dbafae1f7309176981edb9b9b76c52fb37bfac6d7498d |
| records/p06_fresh_rank1_cover_output.txt | 2728 | a6cdcea6edffd87918fd9569c62109a958a2ea52a16c8c2568a4d1e1e3982a85 |
| records/p06_fresh_rank1_output.txt | 248 | 098b6121d52bdbcc94a7335d5e247f2781b3dbdaecfad712d889d9e8ed523c61 |
| records/p06_fresh_rank57_output.txt | 1966 | 79b72739d5f073a46bc692aa1e75cf7b6181aa39cec0db145e85022e4c288a43 |
| tmp/p06_fresh_analytic.py | 4540 | d0048cc2a2791561a00fe440a9ebbc82500349b6fb5fc55d9a0a1eda294fb7bf |
| tmp/p06_fresh_arithmetic.py | 9389 | 16e9e41e511fff65562556965b19709e69e18052ec11c2433ca6289873afdc40 |
| tmp/p06_fresh_assemble.py | 14600 | 67c2d4e47c65eb04e0557655fa685dab7c4defa3ab910389483e154acef0945f |
| tmp/p06_fresh_cm.py | 7752 | a0801a3642e7024daf80b5c5063658213fcf966cbb751f87232716ef347a0c1e |
| tmp/p06_fresh_covers.py | 5023 | c9fd437766aff3827afa92f6c51f218b6505daabd81a513cb2c08a83096fafd6 |
| tmp/p06_fresh_final_controls.py | 3553 | c8898c5dc77f954e4536c26b8df5f1897b81e10aa0485f1e7340b85ddf43e571 |
| tmp/p06_fresh_general2.py | 2234 | a9b4d862113059cb2e70751a2030615e629ee13358d7d1100df55c0a36fc78e0 |
| tmp/p06_fresh_local.py | 4023 | 5588095fb41f9517e698d4444c9157426deeea3700a042d61780ac9c72c32a02 |
| tmp/p06_fresh_polclass.gp | 253 | e3c72707a905ae653536d0397a36cef9bb8ed9f7275dd5b0f1982d043375b89c |
| tmp/p06_fresh_rank1.gp | 160 | 0b0c5b9e36e4f4c66941f58dcd20fd1470faa74afa377109e8de29d9d32ee2c9 |
| tmp/p06_fresh_rank1_cover.gp | 413 | ad27a6fc39d3f3bce2ce13ae808716628606c3e5d465acc45f80f8efe2f510a0 |
| tmp/p06_fresh_rank57.gp | 484 | 11467a92694d3f274c97fc2e4e11987b6757edbbbfb128d7b892a5a9858a067f |
