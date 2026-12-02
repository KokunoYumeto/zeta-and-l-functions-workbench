# Rational cutoff proof audit

Date: 2026-11-24. Reviewer: GPT-6 Astra Pro, inherited reasoning effort
(the runtime does not expose a separately verifiable effort label), worker
`/root/cutoff_audit`. This is an audit and proof development by the same
model family, not human review or formal verification.

## Scope and status

The latest attached modules `ours/ALP_CONNES_cp44/modules/trace_*.tex`
were used. The following complete proofs were read and their principal
algebraic and analytic steps rederived: T38--T41, T42--T45, T47--T48,
T49--T50, and the dependencies T21, T25, T27--T31 and the approximation
inequality in T33. The whole classical proofs of the prolate transition
asymptotic and the zero-free-region estimates were not independently
reproved. Their primary published statements were opened and matched.

No fatal error was found in the RH-conditional chain T38--T48 at the
fixed-character and fixed-semilocal-set scope it states. This conclusion
does not certify the new unconditional all-zero upper bound. In
particular, the RH-conditional statements cannot be imported into that
bound with their hypotheses deleted.

Two original mathematical sections were written in this run:

- `unconditional_lower.tex`: all-zero harmonic-measure lower bound,
  conditional on explicitly listed analytic cutoff inputs, with its
  full proof and both character types.
- `local_upper_asymptotic.tex`: an abstract endpoint theorem proving
  local equality from a precise boundary decomposition, fixed-packet
  annihilation, half-line approximation, and model-space summability.
  Its final discussion separates proved Hilbert-space reasoning from
  the arithmetic inputs still needing assembly in the paper.

## Exact changes to the starting interpretation

1. **T31 is conditional as written.** Its statement says `Assume A`,
   and its estimate (TB.60) uses the RH-dependent inverse Gram bound
   T28. It bounds the critical-line zero measure, not an off-line
   harmonic-measure measure. T50 can replace that inverse Gram step.
   The replacement gives arbitrary logarithmic decay and makes the
   finite critical-line packet argument unconditional.
2. **All off-line jets also give a lower bound.** At
   \(\rho=\beta+i\gamma\), the tail kernel outside raw time has
   squared norm \(O(\Lambda^{-2\beta-1})\). T50 converts this to
   \(O(\Lambda^{-2(\beta-1/2)}(\log\Lambda)^{-2B})\).
   Endpoint-normalized jets cancel the growing factor when
   \(\beta<1/2\); when \(\beta>1/2\) they give additional decay.
   The resulting half-line model-space traces are Poisson kernels,
   with every multiplicity. This is written out in
   `unconditional_lower.tex`.
3. **Positivity is not positivity of the difference from Weil's
   distribution.** The root's sign calculation was checked after
   seeing its proof outline, so this is a targeted check, not an
   independent re-proof. For a symmetric off-line pair with displacement
   \(a>0\), the difference between harmonic balayage and the Weil pair
   has convolution-square kernel
   \(-2\sinh(a|t-s|)e^{i\gamma(t-s)}\). Its diagonal is zero and its
   off-diagonal is nonzero; two narrow equal/opposite bumps give both
   signs. The positive object remains the cutoff defect and its
   harmonic-measure candidate limit.

## Proof audit by component

| Component | What was checked | Result and scope |
| --- | --- | --- |
| T21, exact arithmetic Gram | Mellin continuation from bounded character partial sums; finite projection formula; positive-half-line normalization | Correct at its stated fixed nonprincipal sector scope. |
| T25, theta smoothing | Hardy projection commutator; divided-difference square integrability because the convexity exponent is below 1/2; graph-core extension | The estimate is unconditional. The exponent 5/16 and its derivative bound are consistent with strip convexity. |
| T27--T28, Gram estimates | Finite Möbius inversion; raw mass away from zero; shifted-line logarithm and three-circles estimate; fractional Sobolev interpolation | T27 is unconditional; T28 genuinely uses the RH half-plane. |
| T29--T30, tails and compression | Abel kernel outside raw time; Hilbert--Schmidt bound; concentration order inequality; exact expansion of the tested trace | The raw tail estimate is unconditional. T30 as printed uses T28; T50 subsequently supplies its unconditional replacement. |
| T31, zero packets | Tail functionals; normalized polynomial jets; finite Gram blocks; Bessel inequality; order of limits | Correct under its stated assumption. The new section replaces the assumption and treats off-line packets. |
| T38, strict-margin approximation | Fourier gap from a smooth multiplier; prolate omitted-eigenvalue estimate; interpolation between raw smallness and H^(3/8) | Correct. The exponent in the graph interpolation is consistent. |
| T39, local upper under RH | Finite-pole distribution inverse; cancellation of the negative polynomial tail; Fourier reflection; two boundary families; exact residual decomposition; outside-input boundary; half-line absorption | All steps preceding full half-line absorption are independent of RH for each fixed frequency interval. The absorption becomes a Hardy model-space projection without RH. |
| T40, polynomial boundary bounds | Local Blaschke factorization; Harnack bound; adaptive cutoff derivative budget; convolution simplex factorial; cancellation of opposite tail | Its RH assumption places all local poles on the real axis. The factorial is essential to the height-polynomial estimate. No minimum zero-gap assumption is hidden in the stated argument. |
| T41, global tightness under RH | Shifted real-entire product ratio; quantitative half-line approximation; support and exponential-tail contour shifts; polynomial height threshold | Correct as a conditional argument. It cannot presently be used unconditionally: arbitrarily close off-line poles change the boundary-tail estimates. |
| T42, principal constraints | Corrected theta identity; two correction profiles; constraint matrix; evaluation estimate with scaled normalization | The apparent c^(1/2) in the pointwise Sobolev estimate is canceled by the normalized evaluation's factor Lambda^(-1), leaving the stated c^(-m/2). |
| T43--T44, principal trace under RH | Removal of the pole using (s-1)zeta(s); exact mean zero; two-polar residual identity; analytic-numerator endpoint rows; tightness modifications | The pole cancellation is correct and introduces no unmentioned RH-free inverse estimate. The corrected bulk includes both principal constraints. |
| T45, polar completion | Cyclic density from a nonzero Mellin product almost everywhere; finite constraint correction; rank-two graph; trace-norm convergence | Its polar rank-two conclusion is unconditional and does not require simplicity of zeros. |
| T47, semilocal dictionary | Orbit-sum norm; bounded Euler-product metric; transported time projection; Fourier conductor dilation; band range | Correct for fixed finite S. The ordinary raw metric is exact only for the minimal set of places. |
| T48, fixed-S angle cutoffs | Compact concentration operator; band extension; summability of n^(s-1/2) over S-integers; graph approximation; fixed-S tail transfer | No equality of finite ranges is asserted. The proof compares tested limiting traces under RH and gives no uniformity as S grows. |
| T49--T50, unconditional replacement | Published Möbius polynomial bound; dyadic specialization; frequency split at N^16; c^(-1/8) absorption; compressed trace comparison | The exponents and the cited theorem match. This is sufficient for fixed zero packets at arbitrary positions in the strip. |

## Landau source gate

Landau's *An overview of time and frequency limiting* was opened anew,
downloaded outside the deliverable tree, and its printed pp. 209 and
211 were visually inspected. At angular bandwidth pi the source gives

\[
\nu_{\lfloor2T+(b/\pi)\log T\rfloor}
 \longrightarrow (1+e^{\pi b})^{-1}.
\]

For Fourier phase \(e^{-2\pi iu\xi}\), radius pair
\((\Lambda,R)\), and \(c=\Lambda R\), its parameter is \(T=2c\).
Thus the retained edge \(n=\lfloor4c\rfloor\) tends to 1/2, as do
any fixed index offsets. Monotonicity gives a lower bound 1/4 on
the retained concentration eigenvalues and an upper bound 3/4 on
the first omitted one for large c. The source thereby validates both
ends of the prolate approximation inequality. This does not identify
the arithmetic theta-image Gram matrix or prove the zero formula.

The overview's printed reference number beside the transition formula
appears inconsistent with its bibliography (the time-frequency
distribution paper is Landau--Widom, 1980). Cite the statement on p.211
and the correctly identified original paper; do not infer an original
proof locator from that numerical cross-reference alone.

## Burnol source gate and principal constraint clarification

Burnol, arXiv:math/0001013v3, printed pp.13--15, was opened anew in
the downloaded PDF. Theorem 3.2 identifies \(V\Delta=B H^2\), where
B is the Blaschke product over right-half-plane zeros with their
multiplicities. The spectral multiplier V is 1 on nonprincipal
characters and (s-1)/s on the principal character. The number-field
proof fixes standard local finite-place vectors and varies smooth
infinite-place functions supported in (0,1). It is therefore relevant
to the fixed rational tensor family; it is not merely a statement
requiring all finite test vectors to vary.

For the principal **two-constraint** time family there is a direct
version of the same invariant-subspace argument. Choose
\(\psi=(u\partial_u+1)\phi\), with smooth \(\phi\) supported in
(0,1) and even extension. Then \(I\psi=\psi(0)=0\) and its theta
Mellin transform is \((1-s)\zeta(s)\mathcal M\phi(s)\). Common
zeros in Re(s)>1/2 are exactly the nontrivial zeros; the value at s=1
is regular and nonzero for a suitable phi. Analytic continuation
across each finite boundary point excludes a common singular inner
factor there. A common exponential inner factor would force a
uniform target support gap below x=1; choosing phi supported
arbitrarily near 1 contradicts that because for x>1/2 the theta
sum has only its n=1 term. Thus the closure is exactly B H^2,
with no extra polar zero. This uses the standard Beurling invariant
subspace theorem, not RH.

## Remaining unconditional global gate

The endpoint criterion proves local equality once the fixed-interval
decomposition and half-line closures are assembled. The full class
of compact norm tests still requires frequency tightness. A qualitative
local theorem does not supply it.

The RH proof's quantitative inverse has only real boundary poles.
Without RH a pole at distance a from the frequency axis contributes
an exponential tail of range 1/a, so the unprojected first log moment
may blow up as a tends to zero. An attempted route is to remove the
right-half-plane Blaschke factor first, apply the shifted-line inverse
to the resulting outer factor, and use fractional moments of order
less than 1/2 for the model projection. This has not been established
in this audit and is not a theorem in these files.

## Source receipts

The separately written `cutoff_sources.tsv` records addresses, byte
hashes, pages used and access results. Source PDFs and text extractions
are deliberately outside `research_output`; none belongs in a returned
archive. No source proof is claimed to have been formally verified.


## Subsequent uniform-height argument (23:35 UTC)

`unconditional_tightness.tex` now contains a proposed closure of the frequency-tail gate. It chooses cutoff transitions inside quantitative zero-ordinate gaps, subtracts the full meromorphic principal part inside a rectangle, and projects out all local complex zero jets before estimating the two boundary kernels. The difference of the positive- and negative-time residue polynomials is one contour integral and is uniformly bounded on the bounded triangle where it survives. This removes reciprocal zero-gap factors. The principal mean/value rows use meromorphic continuation of the fixed exponential test weights; their possible pole has real frequency zero and lies outside the large-height rectangles. The argument has author self-check only at this entry. Independent checking is pending, so the earlier open-gate discussion describes the previous obstruction rather than an established failure of this later argument.
