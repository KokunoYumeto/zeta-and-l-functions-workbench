# Build — Paper II

Main file: `paper.tex`. Engine: pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian); recorded by the preserved final-pass log.

## Successful delivered build

The inherited final-pass log records a successful output at the delivered page count and byte size; the inherited BUILD records three passes. The current PDF hash matches that inherited record. Inherited 3 December 2026 edition evidence.

Record: [SER_CONNES_final_build.txt](../checks/SER_CONNES_final_build.txt).

Delivered PDF: `paper.pdf`; **34 pages**, 699,033 bytes.

SHA-256: `fb4625a6f07d2eee9e199834ad02b7ed879feb1c28c07cb62edfc4f64e2b241e`.

## Command and environment

The following reproduction command is preserved from the inherited BUILD.md; run it three times from this directory. The precise historical process environment is not retained, so no environment or command-line flags are inferred from a successful PDF.

```sh
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

Use a standard TeX Live installation with the packages below. The historical environment is unspecified; no new build was run for this metadata sheet.

## Material warnings

- Underfull hbox (badness 2547), lines 1430–1431
- Underfull hbox (badness 1983), lines 1430–1431
- Underfull hbox (badness 1796), lines 1430–1431
- Underfull hbox (badness 6658), lines 1430–1431

No unresolved or multiply defined references and no overfull boxes are reported in the cited final pass.

## Exact local input closure

Use the following sole TeX file. Bibliography entries are embedded in this closure; there is no separate BibTeX step or local figure dependency.

```
paper.tex
```

System TeX packages: `fontenc`, `inputenc`, `lmodern`, `microtype`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `geometry`, `natbib`, `booktabs`, `enumitem`, `hyperref`.

Full file hashes and the metadata read/verification receipt are in [the 20-paper metadata manifest](../../../records/continuation_34/SER_CONNES_publication_metadata47.json). Input-closure SHA-256: `3990041eff250927ef4365948157f997eee7e15970a47114b62dd2814f227a48`; convention: source traversal order, project-relative path, tab, file SHA-256, newline.
