# Relocation map for the complete introductory CM-difference theorem

This is a nonediting referee proposal. The root must independently read and approve the proposed text before inserting it. The proposal is p06_referee_proposed_main_difference.tex.

The following line references describe the revised draft inspected before relocation (93,739 bytes; SHA-256 6b0763086263d362c7363da849885e10b9d4d17490f18fd6b1046d14f3a0d577). They are location aids, not instructions to apply a blind line-number patch.

1. Replace the reference-only introductory thm-ogg-cm-differences-main (then lines67–69) with the proposed subsection and complete theorem. If the level17 statement is to lead under the new title, place this longer subsection after it; that is an editorial ordering choice.

2. Keep the general fundamental-cycle setup and theorem later: distinct fundamental discriminants, residue choices, the class sets and cycle product (then477–495), and thm-ogg-fricke-factorization (521–539). They apply beyond the finite rational table.

3. Replace the later repeated definitions of Diff, o, rho and B (497–519) by a reference to Section subsec-ogg-difference-data. The later general cycle setup may still choose either sign of its residues: the local sums are invariant under sign by r→−r, whereas the introductory finite recipe fixes smallest nonnegative representatives for reproducibility.

4. Keep the later definition of the actual vector-valued forms F_d and their principal parts. Explicitly say these realize the formal symbols introduced in Section1. Keep the full Kim product, its corrected Γ0(p) stabilizers, and the proof.

5. In prop-ogg-cm-borcherds-inputs, replace the repeated Möbius formula and four-row input table (673–688) by: the formal row input I_s from Section1 is realized by a vector form F_s with integral principal part, zero constant term and Ψ_{F_s}=T_{pA}−s. The notation I_s deliberately distinguishes row input from an indexed F_d; retain that distinction in the reference. Keep the full proof, including all four vertical products and the denominator/self-opposite-component check. If the proof calls the Möbius formula (dagger), its tag has moved to the introduction.

6. Replace the repeated S_q and z_D definitions (745–766) by a reference to the introductory definitions, while retaining the sentence fixing a fundamental evaluation image and h_D,w_D as needed for readability. Keep the general conductor lemma and its entire proof: it has a wider input scope than the finite main theorem. Its displayed (ddagger) is the general product formula, distinct from the main theorem’s (ddagger_CM), which includes division by n.

7. Replace the repeated formal H_l display (around842–850) by a reference to equation(H), now in the introduction. Keep the Hecke equivariance identity, source hypotheses, subgroup count and proof. Replace the repeated a,b,P_j definitions (867–879) by a reference to the introduction. Keep the hypothesis that all conductor images are constant and the complete Hecke-reduction lemma/proof.

8. The later thm-ogg-all-cm-differences is now a redundant finite assertion. It can become the proof heading for thm-ogg-cm-differences-main, retaining every line of its proof, every numerical control and all three level-one norm calculations. Alternatively keep a short supporting corollary with an explicit reference; avoid presenting it as an additional independent main result.

## Checks on the proposed block

The indexed symbols F_d, row inputs I_s and Hecke combination G have distinct roles. D is the fundamental evaluation parameter; D_s,f_s describe the other row’s order only inside its input definition. μ denotes the evaluation residue and μ_Mob the Möbius function. All Kronecker symbols and valuation arguments preserve the checked signs and ramified normalization v_q(mD).

When f=1, G=I_s and n=1, so no artificial choice of ℓ is required. When f=ℓ^k>1, the evaluation-side D determines a,b,P_k and the denominator aℓ^{k−1}. The zero-index terms are included even though their total multiplicity cancels. The four vertical inputs are unchanged. The residual differences are792=2³3²11,3825=3²5²17 and4617=3⁵19.

For source orientation, the choices β_d and μ lie in[0,2p); all admissible roots are exchanged by sign, including self-opposite components. The same η-integrality test is preserved. The finite theorem supplies the already checked facts that every required conductor is a prime power, all intermediate images occur in the table, and all952 orientations give the same integer differences. It introduces no new general claim about arbitrary nonmaximal orders.

