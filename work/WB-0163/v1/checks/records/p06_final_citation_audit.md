# Paper 06: final citation audit

**Result:** all **32 bibliography keys** and **46 citation occurrences** in the pinned draft have matching inspected-source records. There are **no undefined keys, unused bibliography entries or uncovered mathematical citation uses at the stated scopes**. This does not claim that every proof in every cited paper was read in full.

**Draft:** `drafts/06_E_SO_OGG/paper.tex`, 100,770 bytes, SHA-256 `4b470e73d965bba9ec65e81ebdfc6b4c4965f1ef4e323c11da2460c0a50d25ea`.

**Reviewer:** `/root/p06_arithmetic`, GPT-6 Astra, ChatGPT Pro mode; the runtime does not expose a reasoning-effort setting. This reviewer read the current citation-bearing paragraphs, bibliography, all relevant team source records and the final citation changes. Primary-source readings performed by the root and referee are expressly attributed to them. The isolated main-proof worker and its records were not consulted.

## 1. Source gates and limits

The final rank paragraph now uses a correctly separated source chain. Kolyvagin–Logachev, in the rank-zero scope actually read, and Stoll’s Corollary 6.3 support the nonzero-central-value case. Gross–Zagier V.1.3 supplies the auxiliary-field/nonvanishing step; I.6.3 supplies the height input; Nekovář Theorem 3.2 supplies the CM-point Euler-system conclusion. The rank-zero complementary twist, restriction and isogeny decomposition then give the rational-field conclusions. Keller–Stoll’s published §1.2 is confined explicitly to absolutely simple RM factors. No analytic-order-two component is assigned an algebraic rank by these references, and no order of a Tate–Shafarevich group is claimed.

Derickx–Stoll is pinned to **arXiv:2505.14109v2**, submitted 4 November 2026, with a 32-page PDF dated 5 November. Its §8, Propositions 8.1–8.2 and Table 3 are on pp.22–24. The 111-prime table below 10,000 starts at 389; the bound 200,000 belongs to a different table. The earlier 27-page author version is kept distinct.

González Rovira’s printed **p.794**, not a page numbered 31, contains the level-31 sign error. The referee and root inspected the actual table and local construction. The independent eta-trace identity and the forced-translation adverse control reject the printed negative coefficient while verifying the target’s positive coefficient. The source DOI was checked directly on Numdam: **10.5802/aif.1273**.

Ye’s source-error statements are restricted to **arXiv:1707.09712v2**, and Clark’s subscript issue to **arXiv:math/0506490v3**. Journal metadata is not evidence that an uninspected journal typesetting has the same error. AGHMP’s global odd-discriminant assumptions remain distinct from the target’s independently proved local tail calculation. Schofer’s pointwise regularized lift and the continuous logarithmic finite part are distinguished throughout.

The former Workbench citation has been removed. Both retained provenance repository URLs returned HTTP 200 in bounded ordinary HTTP checks; the web-opening tool itself could not access them. Repository certificate contents and a public upload of the new audit artifacts were **not** verified. The delivered reconstructed certificates are independently checked and do not depend on those contents.

## 2. Every citation occurrence

Line numbers refer only to the pinned source hash. The JSON contains the raw TeX locator, section and a paragraph digest for each occurrence. “Complete proof” below means the identified local proof; it does not silently include all results that proof cites.

| ID / line | Key | Exact inspected locator | Supported use | Actual reading level |
|---|---|---|---|---|
| C01 / 32 | Ogg | Theorem2, printed p.451 | Classification of the fifteen prime Fricke genus-zero quotients. | complete cited theorem proof (whole source read) |
| C02 / 42 | CN | Table2, printed pp.327–329; normalization §§2–4 pp.309–312 | Monster class labels and q^(-1)+0+… normalization. | table/definition check, not a general moonshine proof |
| C03 / 42 | Ogg | Theorem2, printed p.451 | Same classification, including the seven positive-genus hyperelliptic cases. | complete cited theorem proof |
| C04 / 61 | Galbraith | Theorem1 p.210; Proposition8 p.212; inspected §§3–5 pp.208–212 | Rational Heegner classification by the ideal defining the cyclic isogeny. | Theorem1 statement/local explanation; complete Proposition8 proof |
| C05 / 61 | CMS | Theorem1.1 and Corollary1.2, arXiv v1 pp.1–11 | Class fields at Fricke fixed points. | both complete local proofs; fixed-cycle scope |
| C06 / 61 | HSY | Theorem3.10/Remark3.11, online-first pp.23–24; Tables6–7 pp.36–38 | Existing rational/quadratic CM lists for11/17 and endpoint/resultant method. | complete theorem proof and every relevant table row |
| C07 / 63 | GalbraithEquations | Chapter4, printed pp.38–46 | Prior differential models up to coordinate translation. | entire chapter read |
| C08 / 63 | Tsukazaki | §§5.1–5.3 pp.67–75; AppendixA TablesA.1–A.10 pp.94–107 | Known positive-genus models up to translation. | relevant construction and tables read, not whole Chapter5 |
| C09 / 75 | Clark | Proposition5 and proof, arXiv v3 p.3 | Prior level17 quartic and nonsquare-unit obstruction over Q17. | complete local proof; v3 subscript typo separately checked |
| C10 / 75 | Tsukazaki | AppendixA TableA.12, printed p.109 | All four untwisted level17 rational points are prior. | entire table and birational formulas read |
| C11 / 75 | Ozman | Example6.4, published pp.344–345 | Earlier higher-genus Hasse failure N=23,d=17. | complete example read; example software not rerun |
| C12 / 236 | GKZ | ChapterIII Proposition2, printed p.531; full local proof pp.527–536 | Prior coprime-fundamental horizontal CM factorization. | complete cited proposition proof and assumptions |
| C13 / 236 | YeFricke | Lemma2.2, published p.30; §2.1 pp.27–30 | Genus-zero Fricke specialization of the GKZ mechanism. | complete local lemma proof |
| C14 / 236 | Ye | Theorem1.1, arXiv1707.09712v2 introductory pp.2–3 | Prior small-CM formula without a coprimality restriction; target explicitly corrects its normalization. | statement plus relevant complete local derivations elsewhere in v2 |
| C15 / 236 | YeFricke | Theorem1.3/Remark1.5, published pp.17–25; proof §2.6 pp.43–45 | Conductor-p ring-class cycles differ from horizontal cycles. | complete final local proof; §§2.2–2.5 supporting inputs not fully reread |
| C16 / 236 | LauterViray | Theorems1.1 and1.5, author PDF opening; zero-index terms | Prior level-one nonmaximal-order/conductor phenomenon. | contextual theorem statements; not complete main proofs |
| C17 / 271 | Gonzalez | Complete §§3–4.3, printed pp.787–791 | Known eta/modular-function model construction and cusp-pole identities. | complete local construction/proofs |
| C18 / 372 | GalbraithEquations | Chapter4 §§4.1–4.4 and Tables3–4, printed pp.38–46 | Triangular cusp-form ratio and derivative construction. | complete chapter proofs and tables |
| C19 / 374 | Tsukazaki | Chapter5 equations5.1–5.2; AppendixA TablesA.1–A.10 pp.94–107 | Ten model translations; symmetric j-functions after translation. | complete relevant construction/tables; exact independent translation checks |
| C20 / 387 | Gonzalez | Printed p.794, level31 row; eta setup §§3–4.3 | Printed −4t^5 is a source-table sign error; target +4 is correct. | visual table read; independent eta trace and adverse translation check |
| C21 / 398 | Ogg | Fixed-point calculation, printed pp.454–455 | Branch discriminants and class-number multiplicities, with p=2 exception. | complete calculation (whole paper read) |
| C22 / 443 | BLP | Tables1–2 and surrounding explanation, arXiv1410.1806v2 pp.1–3 | Lists of13 class-number-one and29 class-number-two orders/polynomials. | complete tables and context; classification proof not independently rederived |
| C23 / 465 | HSY | Theorem3.10 and proof, online-first pp.23–24 | Endpoint/resultant completeness method. | complete local theorem proof |
| C24 / 627 | EngeSchertz | §4 Theorem9 and proof, printed pp.416–417 | Nonprincipal ramified norm-N class acts trivially on the Fricke invariant. | complete local theorem proof |
| C25 / 627 | EngeSutherland | §§3–4.1, arXiv1001.3394v2 pp.5–8; Lemma2 and proof | Repeated Fricke roots and class-group quotient by the norm-N ideal. | complete cited sections and local proof |
| C26 / 628 | Ye | Description following Remark1.3, arXiv1707.09712v2 p.3 | Claim equating class product with minimal polynomial; the ramified −20 example disproves the unrestricted assertion. | actual source assertion read; independent counterexample; v2 only |
| C27 / 696 | KimProducts | §3 Theorem3.3 and equation15; full equations14–16 argument, v2 pp.10–11 | Correct unsquared Borcherds class product and Γ0(p) stabilizers. | complete product derivation; scalar/vector map and examples also read |
| C28 / 730 | Ye | §4.2 equations4.3–4.6, v2 pp.11–12 | Lattice projection/gluing and the r-congruence. | complete local calculation read |
| C29 / 739 | Schofer | Corollary3.5(i) and proof, arXiv v1 pp.27–28 | CM average converted to logarithm away from individual divisors. | complete local corollary proof; off-divisor condition retained |
| C30 / 745 | KudlaYang | Theorem7.2, published p.2305, with §7 local derivation | Singleton difference-set coefficients; even fundamental discriminants and ramified v_q(mD). | complete local theorem derivation |
| C31 / 770 | Ye | Theorem2.5 p.6 and Proposition4.3 proof pp.9–11, arXiv v2 | Extra square/power-eight source normalization corrected using Kim and the explicit control. | statements and complete local proof compared; error claim v2 only |
| C32 / 898 | BorcherdsSingularities | Theorem13.3(2), author PDF pp.47–50 | Divisor multiplicity forces zero-index cancellation at a finite nonzero value. | complete theorem proof and preceding Lemma13.2 read |
| C33 / 906 | Schofer | Theorem3.4 and proof, arXiv v1 pp.25–26 | Raw regularized lift on input support before replacing it by a logarithm. | complete local theorem proof |
| C34 / 917 | BorcherdsSingularities | §6 Lemma6.1 and Theorem6.2, author PDF pp.21–24 | Local cusp-tail singularity integral. | complete local proof read by referee; root read complete theorem and lemma tail |
| C35 / 917 | AGHMP | §5.5 Proposition5.5.1, equations5.14–5.17, author pp.49–50 | Pointwise regularization versus continuous logarithmic finite part. | complete local proof; global odd-discriminant hypothesis not generalized |
| C36 / 958 | JKKHecke | §3 equation3.1 and Theorem3.1, arXiv2208.03924v2 | Normalized multiplicative Hecke norm, including prime2 at odd level. | complete product proof and operator hypotheses read |
| C37 / 1134 | FisherQuartic | §2 equation2, author version pp.2–3 | Binary-quartic Jacobian and invariant scaling to E_D. | formula and all surrounding §2, including Lemma2.1 proof |
| C38 / 1248 | DerickxStoll | §8 Propositions8.1–8.2 and Table3, arXiv2505.14109v2 pp.22–24 | Prior positive-even-rank table begins at389, hence p≤97 assertion is known tabular information. | complete local proofs and every Table3 row; no rerun of111-prime table |
| C39 / 1258 | Stein | Chapter8 counterpart: Manin symbols, Heilbronn C_n, boundary and pairing subsections of author HTML | Exact Manin/Hecke winding computation and central-period interpretation. | local relation/pairing proofs read; nondegeneracy input has proof references |
| C40 / 1307 | KL | Russian original Theorem0.3 and §§0–1, pp.171–177; relevant §2.1 pp.178–179 | Nonzero central value implies modular factor rank zero and finite full Sha. | theorem statements and proof outline; full original proof not read |
| C41 / 1308 | Stoll | Corollary6.3 and proof context, printed pp.374–375; complete errata | Unconditional rank-zero/full-Sha input as used by the finite-descent corollary. | local corollary/proof context and all errata read |
| C42 / 1312 | GZ | ChapterV §1, especially Corollary1.3 and proof, printed pp.306–309 | Auxiliary Heegner field and complementary nonzero central value for the analytic-order-one argument. | complete local corollary proof/deduction read; underlying cited nonvanishing theorem not separately re-proved |
| C43 / 1313 | GZ | ChapterI Theorem6.3, printed p.230; ChapterV local deduction | Nonzero derivative gives a non-torsion Heegner component via height. | statement/hypotheses and local deduction read; long I.6.1 proof not fully read |
| C44 / 1314 | Nekovar | Theorem3.2, author p.19; §§3.1–3.6 and §7 pp.43–51 | Euler-system rank bound and full-Sha finiteness for the non-torsion CM component; auxiliary/GZ inputs supplied separately. | statement/setup/outline plus complete Theorem7.3 proof; §§4–6 construction not fully reread |
| C45 / 1320 | KS | Published §1.2, pp.4–5, Forum Math Sigma13 e20 (2025) | Same rank/full-Sha summary explicitly restricted to absolutely simple RM factors. | entire cited survey subsection read; not a new proof of its cited theorems |
| C46 / 1335 | Mazur | Theorem1, printed pp.129–130 | No rational noncuspidal points for the seven untwisted higher-genus prime levels. | classification statement/context read; full classification proof not read |

## 3. Every bibliography key: source version, reading and scope

### AGHMP

Andreatta, F., Goren, E. Z., Howard, B., & Madapusi Pera, K. (2017). Height pairings on orthogonal Shimura varieties. Compositio Mathematica,153(3),474–534.

**Inspected version:** 59-page author final PDF, from Goren’s publication host; published metadata Compositio Mathematica 153(3) (2017), 474–534.

**Primary source:** https://www.math.mcgill.ca/goren/PAPERSpublic/GSpin_final.pdf

**DOI:** https://doi.org/10.1112/S0010437X1600779X

**Source copy:** 669,847 bytes; SHA-256 `23212d9ac7760a47b9dbe12a2b8e04fc543b1957e5fa1bc08431ccf812951e1f`.

**Actual reading records:**

- **/root/p06_referee**: §3.2 definitions and Remark3.2.1, printedpp26–27; §5.5 setup and complete Proposition5.5.1 proof, printedpp49–50, equations5.13–5.17. Not the whole arithmetic intersection theorem or whole article. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.
- **/root**: Web PDF§5.5 setup and complete Proposition5.5.1 proof, equations5.14–5.17, lines3811–3970. Provenance: `records/p06_root_source_verification.json`.

**Proof-reading class:** complete local cited proof.

**Use boundary:** The complete local proof of Proposition5.5.1 is read. Its global arithmetic setup assumes odd CM discriminant/maximal lattice. Only the local E1 singular-tail mechanism is credited; the draft supplies the parity-independent local computation.

**Occurrences:** C35.

### BLP

Bilu, Y., Luca, F., & Pizarro-Madariaga, A. (2016). Rational products of singular moduli. Journal of Number Theory, 158, 397–410.

**Inspected version:** arXiv:1410.1806v2, preprint pp.1–3; journal metadata JNT158 (2016),397–410.

**Primary source:** https://arxiv.org/pdf/1410.1806v2

**Source copy:** 185,913 bytes; SHA-256 `976e516695aaadcfa0b7f9be4f92a23f035fb3f1b6c58a503021d4680b951363`.

**Actual reading records:**

- **/root/p06_referee**: arXiv:1410.1806v2, preprint pp.1–3, entire introductory scope and every entry of Tables1–2 and surrounding explanation. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** tables and contextual statements.

**Use boundary:** Tables and introductory statements were read; no complete proof of class-number classification is claimed. The audit separately reconstructs the needed Hilbert polynomials.

**Occurrences:** C22.

### BorcherdsSingularities

Borcherds, R. E. (1998). Automorphic forms with singularities on Grassmannians. Inventiones Mathematicae, 132, 491–562.

**Inspected version:** Author-hosted preprint containing a 2018 correction remark; exact bytes pinned below, not silently identified with the 1998 typesetting.

**Primary source:** https://math.berkeley.edu/~reb/papers/aut/aut.pdf

**Source copy:** 448,471 bytes; SHA-256 `93618b64a0c07f68a085b0b520079b1062a98ff7672159f34f77b1463e0724d2`.

**Actual reading records:**

- **/root/p06_referee**: Preprint Theorem13.3 and complete proof, pp.47–50, plus preceding Lemma13.2. Complete §6 setup, Lemma6.1 and Theorem6.2 with both complete proofs, pp.21–24; wall-crossing Corollary6.3 and proof pp.25–26 also read, but not used. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.
- **/root**: Text1240–1335: tail of Lemma6.1 and complete Theorem6.2 proof;2610–2750: Theorem13.3 and complete proof. Provenance: `records/p06_root_source_verification.json`.

**Proof-reading class:** complete local cited proofs.

**Use boundary:** Referee read complete Lemma6.1/Theorem6.2 and Theorem13.3 proofs; root read complete theorems but only the tail of Lemma6.1. No whole-paper proof claim.

**Occurrences:** C32, C34.

### Clark

Clark, P. L. (2007). Galois groups via Atkin–Lehner twists. Proceedings of the American Mathematical Society, 135(3), 617–624.

**Inspected version:** arXiv:math/0506490v3, preprint pp.1–3. Published metadata verified; publisher PDF inaccessible and not treated as inspected.

**Primary source:** https://arxiv.org/pdf/math/0506490v3

**DOI:** https://doi.org/10.1090/S0002-9939-06-08493-0

**Source copy:** 155,094 bytes; SHA-256 `46a1fbdd486cc3baf7c1ee861e03a8f369a90ad97c294a12f5ffbad32b1f69ee`.

**Actual reading records:**

- **/root/p06_referee**: Preprint pp.1–3, including complete Theorem3 and Proposition5 proofs. Page3 visually inspected. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.
- **/root**: Text1–190: complete preprint pp1–3, Theorem3 and Proposition5 proofs, beginning of examples. Provenance: `records/p06_root_source_verification.json`.

**Proof-reading class:** complete local cited proof.

**Use boundary:** Proposition5 and Theorem3 proofs were read. The Q_p versus Q_17 subscript error is verified only in v3. Prior quartic and local obstruction are credited without attributing the new bounded classification to Clark.

**Occurrences:** C09.

### CN

Conway, J. H., & Norton, S. P. (1979). Monstrous moonshine. Bulletin of the London Mathematical Society, 11(3), 308–339.

**Inspected version:** Original 32-page scan, reconstructed from public archived CiteSeer bytes; all three Table 2 pages visually inspected.

**Primary source:** https://web.archive.org/web/20231201190946if_/https://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.103.3704&rep=rep1&type=pdf

**DOI:** https://doi.org/10.1112/blms/11.3.308

**Source copy:** 1,887,248 bytes; SHA-256 `e3cdd1ef96a5c7697759806cd1b3f9454944cbd8a2bdd2a9e27ec3795aca3cc6`.

**Actual reading records:**

- **/root/p06_referee**: §2 pp.309–310; complete §§3–4 pp.311–312; §5 p.313; §11 table explanation pp.322–323; full Table2 pp.327–329 read as text and all three pages visually inspected; Table2a p.330 also read. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** normalization definitions and complete cited table.

**Use boundary:** Normalization and complete table checked. This historical paper formulates moonshine conjectures; the cited use is identification and normalization, not a proof of all moonshine.

**Occurrences:** C02.

### CMS

Cox, D., McKay, J., & Stevenhagen, P. (2004). Principal moduli and class fields. Bulletin of the London Mathematical Society, 36(1), 3–12.

**Inspected version:** arXiv:math/0311202v1, preprint pp.1–12; published metadata BLMS36(1)(2004),3–12.

**Primary source:** https://arxiv.org/pdf/math/0311202

**DOI:** https://doi.org/10.1112/S0024609303002583

**Source copy:** 186,831 bytes; SHA-256 `3a42d0ddcbb00c7703537472542150a0b0e9b7b054f545ef97a6dd3ba5d90885`.

**Actual reading records:**

- **/root/p06_referee**: arXiv:math/0311202v1, pp.1–11: Theorem1.1 and Corollary1.2 statements; all preparatory lemmas; complete theorem proof; complete corollary proof. Initial level71 example on p.12 also read. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** complete local cited proofs.

**Use boundary:** Complete Theorem1.1/Corollary1.2 local proofs read. Class-field generation concerns Fricke fixed cycles; it is not asserted for arbitrary horizontal class products.

**Occurrences:** C05.

### DerickxStoll

Derickx, M., & Stoll, M. (2026). Prime order torsion on elliptic curves over number fields. Part I: Asymptotics (Version2). arXiv. https://doi.org/10.48550/arXiv.2505.14109

**Inspected version:** arXiv:2505.14109v2, submitted 4 November 2026 10:40:38 UTC, PDF dated 5 November 2026, 32 pages. Separate from the 27-page May 2025 author version.

**Primary source:** https://arxiv.org/pdf/2505.14109v2

**DOI:** https://doi.org/10.48550/arXiv.2505.14109

**Source copy:** 336,893 bytes; SHA-256 `a50e22b3a96833850847e7e635df027d617d05e68ed80486312a3a2fe41048a6`.

**Actual reading records:**

- **/root/p06_referee**: Complete §8 setup and Proposition8.1 proof p.22, all Table3 p.23 and surrounding attribution, and complete Proposition8.2 proof p.24. Table3 visually inspected. Earlier27-page author version: same local scope pp17–20, read separately; pagination not merged. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.
- **/root**: Current v2 §8, Propositions8.1–8.2 and Table3 web reading completed. Earlier cached 27-page author reading is recorded separately in p06_root_source_verification.json and not used for v2 pagination. Provenance: `Root message to /root/p06_arithmetic received in this citation-audit turn; version bytes in records/p06_source_final_edits.json`.

**Proof-reading class:** complete local cited proofs and table; source computations not rerun.

**Use boundary:** Complete local proofs of Propositions8.1–8.2 and all Table3 read in v2. The table’s 111 prime levels below10000 begin at389; the 200000 range concerns another table. Underlying Brumer computations and all111 cases were not rerun.

**Occurrences:** C38.

### EngeSchertz

Enge, A., & Schertz, R. (2013). Singular values of multiple eta-quotients for ramified primes. LMS Journal of Computation and Mathematics, 16, 407–418.

**Inspected version:** Published LMS JCM16 (2013) PDF, printed pp.416–417.

**Primary source:** https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C229311D3C3708A2CCE18FABE8EC658E/S146115701300020Xa.pdf/singular-values-of-multiple-eta-quotients-for-ramified-primes.pdf

**DOI:** https://doi.org/10.1112/S146115701300020X

**Source copy:** 315,492 bytes; SHA-256 `82440bbd96b307ee2af90410cb9f9876c35f575afc46e708042d24d01f14f2e2`.

**Actual reading records:**

- **/root/p06_referee**: §4, Theorem9 and its complete proof, printed pp.416–417. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** complete local cited proof.

**Use boundary:** Theorem9 and its complete proof read; application checks a nonprincipal ramified norm-N ideal and the relevant conductor conditions.

**Occurrences:** C24.

### EngeSutherland

Enge, A., & Sutherland, A. V. (2010). Class invariants by the CRT method. In Algorithmic Number Theory (LNCS6197, pp.142–156). Springer.

**Inspected version:** arXiv:1001.3394v2, preprint pp.5–8; ANTS IX/LNCS6197 (2010) metadata.

**Primary source:** https://arxiv.org/pdf/1001.3394v2

**DOI:** https://doi.org/10.1007/978-3-642-14518-6_14

**Source copy:** 230,046 bytes; SHA-256 `95ab23e1c7faed8191a6cc0868070faa0af9566bbf3c68b5632e1d14f085b3c0`.

**Actual reading records:**

- **/root/p06_referee**: arXiv:1001.3394v2, complete §§3–4.1, pp.5–8, including Lemma2 and full proof. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** complete cited subsection and local proof.

**Use boundary:** Complete §§3–4.1 including Lemma2 proof read; used for the class-group quotient/repeated-root phenomenon, not as the new example’s sole computation.

**Occurrences:** C25.

### FisherQuartic

Fisher, T. (2022). On binary quartics and the Cassels–Tate pairing. Research in Number Theory, 8, Article 74.

**Inspected version:** 15-page author version dated 1 August 2022.

**Primary source:** https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf

**DOI:** https://doi.org/10.1007/s40993-022-00376-z

**Source copy:** 336,667 bytes; SHA-256 `c1cc7f14eff42828765d7e5e0621b3d445198be48f9a589592d0bd9683f76a69`.

**Actual reading records:**

- **/root/p06_arithmetic**: Introduction; all §2, pp.2–3, including equation (2), invariant definitions, and Lemma 2.1 with complete proof. Provenance: `records/p06_arithmetic_sources.md`.

**Proof-reading class:** formula, definitions and complete adjacent lemma proof.

**Use boundary:** The Jacobian formula and locally soluble quartic interpretation do not calculate a Selmer group or Sha order. The manuscript covariant has a separate exact proof.

**Occurrences:** C37.

### GalbraithEquations

Galbraith, S. D. (1996). Equations for modular curves [Doctoral thesis, University of Oxford].

**Inspected version:** Original Oxford DPhil thesis (1996), complete Chapter 4, printed pp.38–46.

**Primary source:** https://www.math.auckland.ac.nz/~sgal018/thesis.pdf

**Source copy:** 571,880 bytes; SHA-256 `d462ac060bd723c273466412ed51170753b427b31eddaaaec59573520a330743`.

**Actual reading records:**

- **/root/p06_referee**: Complete Chapter4, printed pp.38–46 (PDF44–52): §§4.1–4.5, both model tables and all construction/proof text. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** complete chapter with constructions and proofs.

**Use boundary:** Entire Chapter4 read, including local constructions/proofs and both tables. Previously known models are explicitly credited.

**Occurrences:** C07, C18.

### Galbraith

Galbraith, S. D. (2002). Rational points on X_0^+(N) and quadratic Q-curves. Journal de Théorie des Nombres de Bordeaux, 14(1), 205–219.

**Inspected version:** Published JTNB14(1) (2002), printed pp.208–212.

**Primary source:** https://jtnb.centre-mersenne.org/article/JTNB_2002__14_1_205_0.pdf

**DOI:** https://doi.org/10.5802/jtnb.354

**Source copy:** 1,613,455 bytes; SHA-256 `c0f93abd6357571a68f4db9dc2ff1f4ca86abaf26d04ce11a08a50892794840d`.

**Actual reading records:**

- **/root/p06_referee**: Printed pp.208–212, complete §§3–5 through Proposition8, including Theorem1 and its local proof explanation and Proposition8 and complete proof; references also read. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** mixed: theorem statement/referenced proof and complete proposition proof.

**Use boundary:** Theorem1 statement/local explanation and Proposition8 complete proof read; Theorem1 itself refers to earlier work, whose full proof is not newly claimed read. The target supplies its endpoint argument.

**Occurrences:** C04.

### Gonzalez

González Rovira, J. (1991). Equations of hyperelliptic modular curves. Annales de l’Institut Fourier,41(4),779–795.

**Inspected version:** Published Annales de l’Institut Fourier41(4) (1991), printed pp.787–794; DOI independently checked on Numdam.

**Primary source:** https://www.numdam.org/article/AIF_1991__41_4_779_0.pdf

**DOI:** https://doi.org/10.5802/aif.1273

**Source copy:** 1,250,504 bytes; SHA-256 `40d909d1a8baddbfb8f7aa757fa59746f058506142e5fc6d44c5456a94cad034`.

**Actual reading records:**

- **/root/p06_referee**: Complete §§3–4.3, printedpp787–791, including Propositions4–8 and their local proofs; all displayed tables printedpp792–794. Visually inspected pp789–791 and794, resolving the exact eta transformation, the N=37 heading misread by OCR, and the printed minus sign in the level31 row. No whole-paper read claimed. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.
- **/root**: Complete §§3–4.3 printed pp.787–791; p.794 visually inspected; complete independent GP program and isolated receipt read. Provenance: `records/p06_source_final_edits.json`.

**Proof-reading class:** complete local construction proofs, visual table check and independent computation.

**Use boundary:** Complete §§3–4.3 local proofs and all tables read by referee; root read §§3–4.3 and visually p.794. The minus sign in the level31 row is a verified source-table error; an independent eta trace and an adverse translation control reject it. No change to the correct target polynomial is needed.

**Occurrences:** C17, C20.

### GKZ

Gross, B., Kohnen, W., & Zagier, D. (1987). Heegner points and derivatives of L-series. II. Mathematische Annalen, 278, 497–562.

**Inspected version:** Original journal scan, Mathematische Annalen278 (1987),497–562, author-hosted.

**Primary source:** https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01458081/fulltext.pdf

**DOI:** https://doi.org/10.1007/BF01458081

**Source copy:** 3,079,122 bytes; SHA-256 `81f70261d4a2d1904bf86a6a960627f06378c0af19340e1c2d5838a329565b48`.

**Actual reading records:**

- **/root/p06_referee**: Printed pp.527–536 (ChapterIII assumptions, construction, Fourier coefficient Propositions1–2 and whole proofs; Proposition2 p.531 visually inspected); pp.537–538 supplementary calculation; ChapterIV §§1–3 pp.542–546, including Green-function Propositions1–2 and whole proofs. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** complete local cited proposition proof.

**Use boundary:** Complete cited ChapterIII Proposition2 proof and the surrounding local constructions, plus the inspected ChapterIV Green-function proofs. No full66-page read claimed; coprime fundamental horizontal hypotheses remain explicit.

**Occurrences:** C12.

### GZ

Gross, B. H., & Zagier, D. B. (1986). Heegner points and derivatives of L-series. Inventiones Mathematicae, 84, 225–320.

**Inspected version:** 96-page original journal scan, author-hosted.

**Primary source:** https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01388809/fulltext.pdf

**DOI:** https://doi.org/10.1007/BF01388809

**Source copy:** 4,395,679 bytes; SHA-256 `8afee839cdc0e2056c6dcbe348e39c0a6aa27344125d8c3b80dd735f2e6d9521`.

**Actual reading records:**

- **/root/p06_arithmetic**: I.3–I.6, printed pp.227–230, including I.6.3 and all hypotheses; p.230 visually inspected. All V.1, pp.306–309, including the deduction of I.6.3 from I.6.1 and Corollaries V.1.1–V.1.3 with their local proofs. Provenance: `records/p06_arithmetic_sources.md`.

**Proof-reading class:** mixed: height statement/local deduction; complete local corollary proof; long height proof not fully read.

**Use boundary:** The long proof of the height formula I.6.1 is not reread in full. An auxiliary negative odd fundamental Heegner discriminant, coprime to the twist conductor and square modulo 4N, is distinct from the manuscript twist parameter. Nonzero height alone is not a rank upper bound or a full-Sha theorem.

**Occurrences:** C42, C43.

### HSY

Huber, T., Schultz, D., & Ye, D. (2023). Ramanujan–Sato series for 1/π. Acta Arithmetica, 207(2), 121–160.

**Inspected version:** Institutional online-first 40-page PDF; article-relative pp.23–24 and36–38, not journal pp.23–38; published Acta Arith207(2)(2023),121–160 metadata.

**Primary source:** https://web.archive.org/web/20240524043733if_/https://scholarworks.utrgv.edu/cgi/viewcontent.cgi?article=1365&context=mss_fac

**DOI:** https://doi.org/10.4064/aa220621-19-12

**Source copy:** 741,492 bytes; SHA-256 `12ab95e5c2cb878588a9d91567fda8b30a18c31bb85914c3ed0899a668a0adf7`.

**Actual reading records:**

- **/root/p06_referee**: Institutional online-first PDF: complete introduction pp.1–3; Proposition3.3 and adjacent classification statement p.16; Proposition3.4 statement/initial setup p.17; complete Theorem3.10 and proof plus Remark3.11 pp.23–24; beginning of §4 and relevant normalization formulas/Table3 pp.25–26; full Tables6–7 pp.36–38; complete reference list pp.38–40. All three pages of Tables6–7 (printed pp.36–38) visually inspected. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** complete local cited theorem proof and tables; upstream proof inputs partly read.

**Use boundary:** Complete Theorem3.10 proof and every relevant table entry read. Earlier Proposition3.4 was read only as statement/setup; no full proof of all upstream inputs claimed. The 17 rational level11/17 entries are already prior.

**Occurrences:** C06, C23.

### JKKHecke

Jeon, D., Kang, S.-Y., & Kim, C. H. (2023). Hecke equivariance of generalized Borcherds products of type O(2,1). Journal of Mathematical Analysis and Applications, 527, 127386.

**Inspected version:** Exact argument read in arXiv:2208.03924v2. Publication metadata JMAA527 (2023),127386 separately verified.

**Primary source:** https://arxiv.org/pdf/2208.03924v2

**DOI:** https://doi.org/10.1016/j.jmaa.2023.127386

**Source copy:** 208,313 bytes; SHA-256 `99471bb7084023f30c2e829b8557563a23ac529c8bcc30a5b0e56c49a071e272`.

**Actual reading records:**

- **/root**: Text250–455: equation(3.1), all operator hypotheses and complete Theorem3.1 product proof. Provenance: `records/p06_root_source_verification.json`.

**Proof-reading class:** complete local cited proof.

**Use boundary:** Complete Theorem3.1 product proof, equation3.1 and all operator hypotheses read in v2. Its prime condition is l∤N and includes l=2 at odd level.

**Occurrences:** C36.

### KS

Keller, T., & Stoll, M. (2025). Complete verification of strong BSD for many modular abelian surfaces over Q. Forum of Mathematics, Sigma, 13, e20, 1–82.

**Inspected version:** Published 82-page article, online 30 January 2025; distinct from the 102-page author version of 15 December 2023.

**Primary source:** https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8154162660F5F225C45787570719D85D/S2050509424001336a.pdf/complete-verification-of-strong-bsd-for-many-modular-abelian-surfaces-over-dollarmathbf-qdollar.pdf

**DOI:** https://doi.org/10.1017/fms.2024.133

**Source copy:** 1,117,297 bytes; SHA-256 `f690494756fb50d4f1cdd940b6f4ac4abe7773c6507c533d78614947fa150391`.

**Actual reading records:**

- **/root/p06_arithmetic**: All published §1.2, pp.4–5; p.4 visually inspected. Published Theorem 3.14 and complete short proof, p.42. Published Theorem 5.7 statement, p.59, only. The older 2023 version was read in all §1.2 pp.5–6, all §3.7 pp.51–53 including Theorem 3.7.1 proof and Corollary 3.7.2, and Theorem 5.2.3 with complete proof pp.72–73. Provenance: `records/p06_arithmetic_sources.md`.

**Proof-reading class:** complete cited survey subsection; not a new proof of Euler-system theorems.

**Use boundary:** The rank-zero/rank-one summary is for absolutely simple factors with real multiplication. It does not replace the broader GL2-type argument. No strong BSD order computation is imported. The complete proof reading for old Theorem 5.2.3 is not relabelled as a reading of published Theorem 5.7.

**Occurrences:** C45.

**Distinct earlier copy:** https://www.mathe2.uni-bayreuth.de/stoll/papers/FiniteSupport.pdf; 1,239,524 bytes; SHA-256 `dc51418f4f3fb3d48f6eeb9ad3e8293ab4871e0afc777550cfea6b6d1810660b`. Its old numbering is not merged with the published numbering.

### KimProducts

Kim, C. H. (2006). Traces of singular values and Borcherds products. Bulletin of the London Mathematical Society, 38, 730–740.

**Inspected version:** arXiv:math/0305183v2; cited theorem/equation numbers belong to that preprint.

**Primary source:** https://arxiv.org/pdf/math/0305183v2

**Source copy:** 258,804 bytes; SHA-256 `4d0d324db400c7db4a4d42d7a62515e8615f31ba1d3102bb3c0a3c1340e8a5d3`.

**Actual reading records:**

- **/root/p06_referee**: arXiv v2: scalar/vector conversion p.7; Theorem3.3 and complete derivation of equations(14)–(16), pp.10–11; Example3.4 p.12. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.
- **/root**: Text lines110–600: definitions, complete scalar/vector conversion for odd p and p=2, Theorem3.3 and the full equations(14)–(16) argument, Example3.4. Provenance: `records/p06_root_source_verification.json`.

**Proof-reading class:** complete local cited proof and product derivation.

**Use boundary:** Theorem3.3 and complete equations14–16 derivation read. Stabilizers belong to Γ0(p); the scalar/vector conversion and self-opposite components are retained. The class product has no additional square.

**Occurrences:** C27.

### KL

Kolyvagin, V. A., & Logachev, D. Yu. (1990). Finiteness of the Shafarevich–Tate group and the group of rational points for some modular abelian varieties. Leningrad Mathematical Journal, 1, 1229–1253. Russian original: Algebra i Analiz, 1(5), 171–196 (1989).

**Inspected version:** Russian original, primary Math-Net PDF viewed through web extraction; English publication metadata separately identified.

**Primary source:** https://www.mathnet.ru/eng/aa47

**Copy limitation:** primary web/HTML reading; no downloaded PDF byte hash is claimed. The combined web receipt is identified in the JSON as a payload receipt, not a PDF, and is not bundled.

**Actual reading records:**

- **/root/p06_arithmetic**: Russian original §§0–1, pp.171–177, including Theorems 0.3, 1.3.2 and 1.3.3 and the proof outline; relevant §2.1 passage, pp.178–179. Provenance: `records/p06_arithmetic_sources.md`.

**Proof-reading class:** theorem statements and proof outline; full proof not read.

**Use boundary:** Full 26-page proof not read. This original supplies the stated rank-zero/nonzero-central-value use, not an unrestricted printed rank-one theorem. No downloaded PDF hash is claimed.

**Occurrences:** C40.

### KudlaYang

Kudla, S. S., & Yang, T. (2010). Eisenstein series for SL(2). Science China Mathematics, 53, 2275–2316.

**Inspected version:** Author final EisensteinFinal2010.pdf; cited published Theorem7.2, p.2305.

**Primary source:** https://people.math.wisc.edu/~tonghaiyang/EisensteinFinal2010.pdf

**DOI:** https://doi.org/10.1007/s11425-010-4097-1

**Source copy:** 342,374 bytes; SHA-256 `5644756ed67d94ad6059d3d4f864228a8d6ce1f242b7ad373b84b0f29dd60227`.

**Actual reading records:**

- **/root**: Text2200–2380: §7 setup, Proposition7.1 and complete local derivation/Theorem7.2, including the even-discriminant cases. Provenance: `records/p06_root_source_verification.json`.

**Proof-reading class:** complete local cited theorem derivation.

**Use boundary:** Complete local Theorem7.2 derivation plus §7 setup/Proposition7.1 read. Even fundamental discriminants and v_q(mD), not v_q(m), are included; the complete paper is not claimed read.

**Occurrences:** C30.

### LauterViray

Lauter, K., & Viray, B. (2015). On singular moduli for arbitrary discriminants. International Mathematics Research Notices, 2015, 9206–9250.

**Inspected version:** Viray-author-hosted PDF of On singular moduli for arbitrary discriminants; publication IMRN2015,9206–9250.

**Primary source:** https://sites.math.washington.edu/~bviray/papers/LV_SingularModuliArbitraryDiscriminants.pdf

**DOI:** https://doi.org/10.1093/imrn/rnu223

**Source copy:** 522,975 bytes; SHA-256 `5af77dea819ca01e14210af39affe659032f85ed73762d4c6649789e5837bf1b`.

**Actual reading records:**

- **/root**: Text1–190: Theorems1.1/1.5 and zero-index terms;630–685 complete Lemma3.1 proof and connection to3.6;1690–1760 Proposition8.1 and substantial opening proof. Provenance: `records/p06_root_source_verification.json`.

**Proof-reading class:** theorem statements for contextual comparison; adjacent lemma proof complete.

**Use boundary:** Theorems1.1/1.5 statements and zero-index terms read, complete Lemma3.1 proof read; only the opening of Proposition8.1 proof read. This is prior level-one scope, not a source for the full Fricke specialization.

**Occurrences:** C16.

### Mazur

Mazur, B., with an appendix by Goldfeld, D. (1978). Rational isogenies of prime degree. Inventiones Mathematicae, 44, 129–162.

**Inspected version:** Original journal copy.

**Primary source:** https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf

**DOI:** https://doi.org/10.1007/BF01390348

**Source copy:** 1,789,871 bytes; SHA-256 `f3da9ef0d3d184225c4799951897be7b90d8b25050c5d508b69aeff70fd2ead3`.

**Actual reading records:**

- **/root/p06_arithmetic**: Theorem 1 and surrounding statement, printed pp.129–130; specialization lemma and explanation in §1(c), p.135. Provenance: `records/p06_arithmetic_sources.md`.

**Proof-reading class:** cited classification statement; full classification proof not read.

**Use boundary:** The isogeny classification proof was not reread. The specialization statement includes the good-prime primary torsion when e<q−1; over Q this is used only at odd good q.

**Occurrences:** C46.

### Nekovar

Nekovář, J. (2007). The Euler system method for CM points on Shimura curves. In D. Burns, K. Buzzard, & J. Nekovář (Eds.), L-functions and Galois representations (pp.471–547). Cambridge University Press.

**Inspected version:** 53-page author version of the 2007 Cambridge chapter; author p.19 for Theorem3.2, §§3.1–3.6 pp.18–22, §7 pp.43–51.

**Primary source:** https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf

**DOI:** https://doi.org/10.1017/CBO9780511721267.014

**Source copy:** 475,343 bytes; SHA-256 `05c8debf4783f4604afe71a0b4367554ac62d52a6a462daa5e2e8c2ed6bfd26a`.

**Actual reading records:**

- **/root/p06_referee**: Introduction p.1; complete §§3.1–3.6 pp18–22, including Theorem3.2 p.19, full-prime finiteness criterion(3.5.1–2), and proof outline; complete §7 pp43–51, including both cases of the full proof of Theorem7.3 and its implication to Theorem3.2. Supporting Euler-system construction §§4–6 not fully reread; no whole-article read claimed. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.
- **/root**: Web PDF introduction and complete §§3.1–3.5, Theorem3.2, setup, nonCM reformulation and p-power support conditions. Provenance: `records/p06_root_source_verification.json`.
- **/root/p06_arithmetic**: Entire introduction p.1; §§3.1–3.5 author pp.18–20; §§7.3–7.4 p.45; openings of §§3.6/7.5 for context. No claim to have read the full supporting Euler-system proof. Provenance: `records/p06_arithmetic_sources.md, §5`.

**Proof-reading class:** statement, proof outline and full final Euler-system theorem proof; construction inputs partly read.

**Use boundary:** Theorem3.2 statement, setup, proof outline and full Theorem7.3 proof read by referee; supporting Euler-system construction §§4–6 not fully reread. Non-torsion CM component and condition (?) are essential. Analytic rank is supplied separately by auxiliary nonvanishing and Gross–Zagier, then descent/isogeny gives Q conclusions.

**Occurrences:** C44.

### Ogg

Ogg, A. P. (1974). Hyperelliptic modular curves. Bulletin de la Société Mathématique de France, 102, 449–462.

**Inspected version:** Original Numdam journal scan, BSMF102 (1974),449–462.

**Primary source:** https://www.numdam.org/article/BSMF_1974__102__449_0.pdf

**DOI:** https://doi.org/10.24033/bsmf.1789

**Source copy:** 1,358,295 bytes; SHA-256 `65054846e8df80fff503c5c1d7fde22ee35f6fc9899bd2d951249e0ed01ad5f6`.

**Actual reading records:**

- **/root/p06_referee**: Whole paper, printed pp.449–462, including Theorem2 p.451, Riemann–Hurwitz argument pp.452–453, fixed-point formula pp.454–455, and remaining proofs through p.462. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** whole paper, including cited proofs.

**Use boundary:** Whole paper read by referee, including complete Theorem2 and fixed-point calculation. The target p=2 exceptional discriminant is retained.

**Occurrences:** C01, C03, C21.

### Ozman

Ozman, E. (2012). Points on quadratic twists of X_0(N). Acta Arithmetica, 152(4), 323–348.

**Inspected version:** Published journal PDF; the earlier arXiv:0911.4537v2 was retrieved separately and is not the page-number source.

**Primary source:** https://www.impan.pl/shop/publication/transaction/download/product/83165

**DOI:** https://doi.org/10.4064/aa152-4-1

**Source copy:** 398,074 bytes; SHA-256 `6cdb403ba4fadd4b4942dc4457861a27486a0bd47d4a9a4e830f2c4272f6c0c3`.

**Actual reading records:**

- **/root/p06_arithmetic**: Theorem 1.1 with all surrounding hypotheses, pp.324–325; complete Example 6.4, pp.344–345. Provenance: `records/p06_arithmetic_sources.md`.

**Proof-reading class:** complete cited example; local theorem statement/hypotheses only.

**Use boundary:** Theorem 1.1 part (6) in simultaneous ramification is only necessary. The example uses a rank-two Jacobian and a Mordell–Weil sieve and establishes an earlier N=23,d=17 Hasse failure. It does not prove the new finite inventories. The whole proof of Theorem 1.1 and the example software were not rerun here.

**Occurrences:** C11.

### Schofer

Schofer, J. (2009). Borcherds forms and generalizations of singular moduli. Journal für die reine und angewandte Mathematik, 629, 1–36.

**Inspected version:** arXiv:math/0603714v1; cited Theorem3.4 and Corollary3.5 use preprint pagination, not journal pagination.

**Primary source:** https://arxiv.org/pdf/math/0603714v1

**Source copy:** 372,403 bytes; SHA-256 `8efda041ca1e96b7737e215c0873b79efccf945d301807d451cccaa17e7da35c`.

**Actual reading records:**

- **/root/p06_referee**: Preprint equation(11) pp.7–8 and Remark2.3 p.8; complete Theorem3.4 and proof pp.25–26; complete Corollary3.5 and proof pp.27–28. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.
- **/root**: Text470–615 complete Proposition2.6; continuous920–1625 including κ definition, Theorem2.18 and complete proof with2.19–2.21, contraction Proposition3.1, Theorem3.4 and its whole proof, Corollary3.5(i) and proof through(ii)'s start. Provenance: `records/p06_root_source_verification.json`.

**Proof-reading class:** complete local cited proofs.

**Use boundary:** Complete cited local proofs read. The raw pointwise regularized lift is finite on input support; the logarithm identity requires avoiding the individual divisors before taking the continuous limit after cancellation.

**Occurrences:** C29, C33.

### Stein

Stein, W. (2007). Modular forms, a computational approach. Graduate Studies in Mathematics, 79. American Mathematical Society.

**Inspected version:** Author Sphinx HTML v0.1, copyright 2009, corresponding to the modular-symbol chapter of the 2007 book.

**Primary source:** https://www.wstein.org/books/modform/modform/modular_symbols.html

**Copy limitation:** primary web/HTML reading; no downloaded PDF byte hash is claimed. The combined web receipt is identified in the JSON as a payload receipt, not a PDF, and is not bundled.

**Actual reading records:**

- **/root/p06_arithmetic**: Complete Manin-symbol generation/relations subsection and proof; Heilbronn/condition-C_n Hecke-action subsection; cuspidal-boundary definition. Entire Pairing Modular Symbols and Modular Forms subsection: Proposition 1.38 and weight-two proof, Mellin formula, complete Hecke-compatibility proof of Theorem 1.42, Theorems 1.39/1.44 and displayed proof references, and sign-convention Remark 1.43. Provenance: `records/p06_arithmetic_sources.md`.

**Proof-reading class:** complete cited local derivations and pairing proof; nondegeneracy proof references only.

**Use boundary:** No whole-chapter read or new proof of nondegeneracy is claimed. Its displayed proof refers to Shokurov/Merel; those underlying papers were not read. HTML theorem numbering and book chapter numbering are not conflated. The exact Manin/star conventions were compared.

**Occurrences:** C39.

### Stoll

Stoll, M. (2007). Finite descent obstructions and rational points on curves. Algebra & Number Theory, 1(4), 349–391. With errata dated 29 March 2017.

**Inspected version:** Published article plus the complete three-page 2017 errata.

**Primary source:** https://msp.org/ant/2007/1-4/ant-v1-n4-p01-p.pdf

**DOI:** https://doi.org/10.2140/ant.2007.1.349

**Source copy:** 1,223,952 bytes; SHA-256 `e132164ca56e2c1d77500856cd367f7a5b3af2b600c37f6ca0e4a188812b20ea`.

**Actual reading records:**

- **/root/p06_arithmetic**: Printed pp.374–376: Corollaries 6.2–6.3, Theorem 6.4 with proof, Corollary 6.6 with proof. Printed pp.384–385: Proposition 8.5 and Theorem 8.6 with proofs. All errata §§1–3 and typographical corrections. Provenance: `records/p06_arithmetic_sources.md`.

**Proof-reading class:** complete cited corollary/proof context plus complete errata.

**Use boundary:** Corollary 6.3 uses the rank-zero/full-Sha input; the errata do not retract it. Broader finite-descent machinery is not substituted for the manuscript torsion/gap argument.

**Occurrences:** C41.

**Errata copy:** https://msp.org/ant/2007/1-4/ant-v1-n4-x01-Errata-FiniteDescent.pdf; 178,263 bytes; SHA-256 `db2d027212299b0ead7e6412605b95913e05c957e203f1ab988d08dbcae5d94d`. All three pages were read.

### Tsukazaki

Tsukazaki, K. (2013). Explicit isogenies of elliptic curves [Doctoral thesis, University of Warwick].

**Inspected version:** Warwick PhD thesis (2013), printed Chapter5 pp.67–75 and AppendixA TablesA.1–A.13 pp.94–110 at the inspected scopes.

**Primary source:** https://wrap.warwick.ac.uk/id/eprint/57568/1/WRAP_THESIS_Tsukazaki_2013.pdf

**Source copy:** 802,874 bytes; SHA-256 `27ab8a69ed54ba44ffc226868530fb9a964c50a839d3069c80819532bafcf452`.

**Actual reading records:**

- **/root/p06_referee**: Complete §5.1 printed pp.67–70, including equations(5.1)–(5.3) and level11 example; §§5.2–5.3 through p.75; every page of AppendixA TablesA.1–A.10, pp.94–107. Complete Tables A.11–A.13, printed pp.108–110, including every rational point and birational formula. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** complete local model construction and all cited tables.

**Use boundary:** The inspected Chapter5 scope is §§5.1–5.3 through p.75, not a claim to have read every chapter section. Every TableA.1–A.13 page was read. Exact translations, including the four untwisted level17 points, were checked.

**Occurrences:** C08, C10, C19.

### Ye

Ye, D. (2019). Gross–Zagier type CM value formulas on X_0^*(p). Journal of Number Theory, 196, 14–34.

**Inspected version:** arXiv:1707.09712v2. All source-error assertions are confined to this exact version; JNT196 (2019),14–34 is publication metadata.

**Primary source:** https://arxiv.org/pdf/1707.09712v2

**DOI:** https://doi.org/10.1016/j.jnt.2018.09.003

**Source copy:** 232,189 bytes; SHA-256 `394e7044af92783f4b22b1d6b5a1670640b87c7fdebe17a61c9c1e90f9e6489f`.

**Actual reading records:**

- **/root/p06_referee**: Preprint pp.2–3 Theorem1.1 and minimal-class-polynomial assertion; complete §§2.1–2.2 pp.4–6, including Theorems2.4–2.5; all §3 pp.7–9, including Theorems3.2–3.3 and surrounding hypotheses; full §4.1 and Proposition4.3 proof pp.9–11; full §4.2 lattice calculation pp.11–12. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.
- **/root**: Introduction/class-field assertion and Theorem1.1; §§2–3 used definitions, Theorems2.5/3.2/3.3 and regularization; complete Proposition4.2/4.3 proofs and §4.2 projection/gluing calculation. Truncated §3 output was reread explicitly. Provenance: `records/p06_root_source_verification.json`.

**Proof-reading class:** complete local cited derivations; exact-version statements and source errors checked.

**Use boundary:** Complete cited lattice and Proposition4.3 local proofs read, with theorem statements/regularization in §§2–3. Extra square, ramified valuation, minimal polynomial, and off-divisor issues are pinned to v2. No unchecked error claim about the journal typesetting.

**Occurrences:** C14, C26, C28, C31.

### YeFricke

Ye, D. (with an appendix by C. Qin). (2023). On a conjecture of Chen and Yui: Fricke groups. Journal of Number Theory, 253, 17–68.

**Inspected version:** Author/publisher-format PDF of JNT253 (2023),17–68, with an appendix by C. Qin; cited page30 is the journal page.

**Primary source:** https://qinchaomath.com/pdf/On%20a%20conjecture%20of%20Chen%20and%20Yui-Fricke%20groups.pdf

**DOI:** https://doi.org/10.1016/j.jnt.2023.06.008

**Source copy:** 632,197 bytes; SHA-256 `42b1d394262a1fc374854c8aff927551809e31a31fad3de8c5af288e559ac615`.

**Actual reading records:**

- **/root/p06_referee**: Printed pp.17–25 (introduction/Theorems1.3,1.9/Remark1.5); complete §2.1 pp.27–30 including Lemmas2.1–2.2 and complete local proof; complete §2.6 proof of Theorem1.3 pp.43–45; Theorem3.11 statement and hypotheses pp.57–58. Provenance: `records/REFEREE_E_SO_OGG_SOURCES.json`.

**Proof-reading class:** complete local cited proofs; supporting sections not fully read.

**Use boundary:** Complete §2.1 local proof and §2.6 proof of Theorem1.3 read; §2.2–2.5 input proofs and Theorem3.11 proof not independently reviewed. Conductor-p ring-class cycles and coprime fundamental base hypotheses differ from the target horizontal cycles.

**Occurrences:** C13, C15.

## 4. Additional locators printed in bibliography entries

These are covered by actual reading even when they are not separately invoked by a body citation.

| Key | Additional locator | Actual scope |
|---|---|---|
| FisherQuartic | Lemma2.1, author pp.2–3 | Complete proof read; locally soluble quartic/2-Selmer interpretation; no Selmer/Sha order calculation. |
| Mazur | Specialization Lemma, §1(c), p.135 | Statement and explanation read; supports full torsion injection at odd good q, including q-primary torsion. |
| Ogg | Riemann–Hurwitz p.452 | Whole paper read; exact fixed-point/genus use covered. |
| Ozman | Theorem1.1 pp.324–325 | Statement and all hypotheses read; complete theorem proof not read. Part(6) remains only necessary in simultaneous ramification. |
| Stoll | Corollaries6.2–6.3, Theorem6.4, Corollary6.6, Theorem8.6; errata §§1–3 | All listed local proofs/contexts and the complete three-page errata read; only Corollary6.3 is used as the body rank-zero citation. |
| LauterViray | Lemma3.1 | Complete local proof read; main Theorems1.1/1.5 are contextual statement checks. |
| Nekovar | §7 of author version | Referee read all pp.43–51, including full Theorem7.3 proof and both character cases; §§4–6 supporting construction not fully reread. |
| Ye | Theorem3.2 | Read in exact v2 §3 with neighboring theorem hypotheses; complete paper not claimed read. |

## 5. Provenance and completion boundary

The complete JSON records every source copy hash and each source-journal hash. Fetch-only receipts retain their historical status; later explicit reading records establish inspection. No fetch-only record is promoted to a reading. The ledger contains metadata and the reviewers’ own checking narrative, with no external source PDFs or plain extractions.

This citation assignment is complete for the pinned draft. Final proof acceptance, the isolated main-proof comparison, PDF production and global literature integration remain separate root-owned gates; this ledger does not assert that those later gates have finished.

### Final source-journal metadata refresh

The final `REFEREE_E_SO_OGG_SOURCES.json` contains **26 source entries**, is **29,011 bytes**, and has SHA-256 `e712ab2596865ddeb32b5300be24ebc0b628ba7dd882d80593aa9af489223c27`. Its earlier 26,426-byte receipt (`c7248f918f24ea2d64070c1930856aada8734d3df49bcc3844f5b8bb4aa6da94`) is superseded for source-journal provenance. The eight other recorded source-journal metadata entries are unchanged.

This is a metadata refresh. **All 46 citation-occurrence records and their per-use scopes are unchanged**, as are the 32 source-use records. The additional final-journal readings support the existing scopes; the later González level-71 crop check does not alter the cited level-31 correction. The canonical JSON digest of the unchanged occurrence array is `76d33954f32af9308e9b9f7a507c8d9c4478ed8ffa136f6317e64211e0c01ed3`. No manuscript change or mathematical rerun was made.

The original integration receipts have been copied byte-for-byte to `records/p06_global_integration_first_receipt.json` and `records/p06_global_integration_idempotence_receipt.json`; their historical before/after hashes remain as originally recorded. The current citation-audit artifact hashes and final source-journal consistency check are in `records/p06_citation_handoff_receipt.json`.
