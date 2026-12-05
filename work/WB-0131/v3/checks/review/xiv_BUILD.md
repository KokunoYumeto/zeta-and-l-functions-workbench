# Build — Paper XIV

Main file: `SER_CONNES_exponential_packets.tex`. Engine: pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian); the installed pdfLaTeX engine used by these workflow records.

## Successful delivered build

The preserved workflow copied the delivered TeX sources into an initially empty temporary build directory and completed three pdfLaTeX passes, all with exit code 0. The installed PDF SHA-256 agrees with the successful build record. Successful build completed at 2026-12-04T20:10:06.325335+00:00.

Record: [SER_CONNES_XIV_editorial43_layout_build.json](../../records/continuation_34/SER_CONNES_XIV_editorial43_layout_build.json).

Delivered PDF: `SER_CONNES_exponential_packets.pdf`; **12 pages**, 405,850 bytes.

SHA-256: `7e31ef672fba82efaafbc9b1a162634d063a4c3e414057646bf29c5e8e5e7834`.

## Command and environment

Exact command for each of the three recorded passes, executed in that temporary source directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error SER_CONNES_exponential_packets.tex
```

Exact environment overrides in the recorded build workflow; other variables were inherited:

```sh
export TEXMF='{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
export TEXMFVAR='/tmp/SER_CONNES_tex34'
export TEXFORMATS='/tmp/SER_CONNES_tex34:'
export TEXFONTMAPS='/tmp/SER_CONNES_tex34:'
```

Preserved [build workflow](../../records/continuation_34/SER_CONNES_publication_metadata47_workflows/SER_CONNES_build_XIV_editorial43_layout.py); this is a document-build driver, not a mathematical control program.

## Material warnings

No warnings were reported in the cited final-build warning record.

No unresolved or multiply defined references and no overfull boxes are reported in the cited final pass.

## Exact local input closure

Copy the following 4 TeX files together, preserving the listed local paths. Bibliography entries are embedded in this closure; there is no separate BibTeX step or local figure dependency.

```
SER_CONNES_exponential_packets.tex
SER_CONNES_determinant_rate.tex
SER_CONNES_complete_splitting.tex
SER_CONNES_calibrated_taper.tex
```

System TeX packages: `fontenc`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `microtype`, `geometry`, `hyperref`.

Full file hashes and the metadata read/verification receipt are in [the 20-paper metadata manifest](../../records/continuation_34/SER_CONNES_publication_metadata47.json). Input-closure SHA-256: `81db31be438dfe28aa2a9e6636cd8f1c5290ea519a437741c923d9383220eea3`; convention: source traversal order, project-relative path, tab, file SHA-256, newline.
