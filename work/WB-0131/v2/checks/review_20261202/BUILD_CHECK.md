# Build and PDF check

Date: 2 December 2026. Checker: GPT-6 Astra Pro, `/root/number_fields`; separate reasoning-effort setting not exposed.

## Result

`paper.pdf` compiled successfully: **27 A4 pages**, **647,032 bytes**. The final compiler log contains no errors, undefined references, undefined citations, package warnings, duplicate PDF destinations, overfull boxes or underfull boxes.

- Revised TeX SHA-256: `1a4a9eff9e5f2358cdb96580f555f72689fda04f697467370933a05cea8f19cb`.
- PDF SHA-256: `c129da3659088eb185816791ad35ce05c4cd03b29c6b6644b959128a6b045b39`.
- The numbered theorem-environment sequence and original label set are preserved; the integration script checks both.

## Command and environment

The engine was pdfTeX 3.141592653-2.6-1.40.26, TeX Live 2025/dev/Debian. From this directory:

```sh
TEXMFDBS=texmf pdflatex -interaction=nonstopmode -halt-on-error paper.tex
TEXMFDBS=texmf pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

The installed Latin Modern fonts were retained. This host's default TeX database search omitted its existing user database; the prefix fixes that configuration without changing a font or package. The initial unprefixed build failed at `ec-lmr10.tfm`. The environment diagnosis and the shared repair for both manuscripts are in `agent_nf/tex_dependency_record.md` in the enclosing revision package.

The first successful builds revealed inherited duplicate equation destinations after manually tagged displays, and a 1.68pt line overflow in Theorem 2.2. The source now gives hyperref unique internal destination names, preserving printed numbering, and displays the offending long formula. Two further passes resolved the resulting cross-reference updates and produced the final clean log.

## Visual inspection

Every page, **1 through 27**, was rendered with Poppler at 85 dpi and visually inspected. The cover and title footnote, all section transitions, mathematical displays, the numerical table, page numbers and references were checked for clipping, overlap and unreadable glyphs. The amended polynomial argument on page 10, endpoint criterion on page 14, mean-square proof on page 21, numerical-status notice on page 22 and bibliography ending on page 27 received additional individual-page inspection. No visual defect was found. The final references and their URLs are clear.

PDF text checks found no replacement characters, unresolved `??` markers, or text spans outside the page bounds. Internal named hyperlinks were checked for missing destinations. These are document-build and rendering checks; they are not independent mathematical proofs or reruns of the historical numerical illustrations. The original numerical values have not been changed or recomputed.
