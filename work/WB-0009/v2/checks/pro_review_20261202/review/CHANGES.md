# Hexagon version note

Version 2, reviewed 2 December 2026: the finite trace-defect and integer criteria and the heat/Jensen limit are stated unconditionally using the established Riemann hypothesis. The comparison with Alpöge–Furman's trace-moment method and an index range in the local heat expansion are corrected. Later multiplicity recovery by Suzuki and the companion norm/separation refinements are credited. Proposition 10 includes the existing certified lower bound 4.5·10^24. All six arithmetic certificate rows were replayed successfully; the certificate algorithm and numerical assertions are unchanged.

# Complete changes against the queued text

1. Correct both version-date occurrences from 4 December to 2 December 2026, keeping the first-version date and version number.
2. Restore the earlier reviewer's precise runtime identity from `pro_original/`; retain existing historical checks and add this review's identity, date and changes.
3. Remove redundant RH assumptions from Theorems 1–2 and Proposition 10, and explain the unconditional setting immediately before the main theorem. Keep T>0 and Xi(T)≠0 in Theorem 2.
4. Replace the incorrect exclusion of trace powers from Alpöge–Furman's method with an accurate description of their trace and Hilbert–Schmidt second moment and the present exact inverse-compression criterion.
5. Credit Suzuki's later local explicit formula and recovery of multiplicities via reciprocal kernel weights, with exact version, theorem, proposition and pages.
6. Cross-reference the supplied companion manuscript's Theorem B and §5 for norm approximation and packet separation; identify that source as a companion manuscript, not an independently verified public posting.
7. In Proposition 10, retain the bound from this paper's arithmetic certificate and add the stronger existing bound >4.5·10^24, with its short deduction from the already cited Platt–Trudgian certificate.
8. Restrict the local-form coefficient hypothesis to integers 0≤2r≤m and explain why larger indices cannot enter the leading scaled coefficient.
9. Qualify the historical “no numbered statement” sentence so it does not misdescribe this revision.
10. Pin the earlier Suzuki reference to arXiv:2610.32704v1.

The verified Chasse archive, title, CC0 dedication, record links and original bibliography entries are retained. The corrected source and PDF are `paper.tex` and `paper.pdf`; `against_ours.diff` is the complete source diff. Detailed change decisions, separate-instance proof checks, primary-source locators, replay programs and actual computation outputs are one directory above.
