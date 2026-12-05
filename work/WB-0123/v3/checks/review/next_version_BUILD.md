# Build — Paper I

Main file: `paper.tex`. Engine: pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian); recorded by the preserved final-pass log.

## Successful delivered build

The inherited final-pass log records a successful output at the delivered page count and byte size; the inherited BUILD records three passes. The current PDF hash matches that inherited record. Inherited 3 December 2026 edition evidence.

Record: [SER_CONNES_final_build.txt](../checks/SER_CONNES_final_build.txt).

Delivered PDF: `paper.pdf`; **50 pages**, 707,920 bytes.

SHA-256: `34de38b53f11b4de223c47f4f88e924a03a1f034c761923db22a334fd66b992f`.

## Command and environment

The following reproduction command is preserved from the inherited BUILD.md; run it three times from this directory. The precise historical process environment is not retained, so no environment or command-line flags are inferred from a successful PDF.

```sh
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

Use a standard TeX Live installation with the packages below. The historical environment is unspecified; no new build was run for this metadata sheet.

## Material warnings

- Underfull hbox (badness 1286), lines 2310–2325
- Underfull hbox (badness 4303), lines 3820–3823
- Underfull hbox (badness 1515), lines 3820–3823

No unresolved or multiply defined references and no overfull boxes are reported in the cited final pass.

## Exact local input closure

Use the following sole TeX file. Bibliography entries are embedded in this closure; there is no separate BibTeX step or local figure dependency.

```
paper.tex
```

System TeX packages: `fontenc`, `inputenc`, `lmodern`, `microtype`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `geometry`, `natbib`, `booktabs`, `longtable`, `array`, `enumitem`, `hyperref`.

Full file hashes and the metadata read/verification receipt are in [the 20-paper metadata manifest](../../../records/continuation_34/SER_CONNES_publication_metadata47.json). Input-closure SHA-256: `6312214aa9a37509a9c0e45b121330dc445bde82a2f29b2fc3728cbf0cb93b71`; convention: source traversal order, project-relative path, tab, file SHA-256, newline.
