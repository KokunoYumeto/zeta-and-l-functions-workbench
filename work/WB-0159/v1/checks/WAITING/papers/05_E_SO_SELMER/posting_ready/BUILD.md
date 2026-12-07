# Build and verification

Source: `AUDIT_WAITING_PAPERS_20261206_E_SO_SELMER.tex` (89,991 bytes), SHA-256 `211671d591fca84300b49c830256787c70e286dec3ce272ac6c291aed1dab1a1`.

PDF: `AUDIT_WAITING_PAPERS_20261206_E_SO_SELMER.pdf` (518,523 bytes, 24 pages), SHA-256 `65eef357895636c40f9c54b079ffd6ae52cb4a623ca1714d979af0b6af9639bc`.

The source is self-contained and uses pdfLaTeX with an inline bibliography. From the directory holding the TeX file, run this command three times:

```sh
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_WAITING_PAPERS_20261206_E_SO_SELMER.tex
```

The actual audited command, environment overrides and three exit codes are in `records/p05_final_build.json`; complete pass logs are `records/p05_final_build_pass1.log`, `p05_final_build_pass2.log` and `p05_final_build_pass3.log`. The execution environment used a private TeX cache through TEXMFVAR/TEXFORMATS/TEXFONTMAPS and the system texmf trees listed in that receipt. Those machine-specific cache paths are not necessary on a normal TeX installation. Final build: zero undefined references or citations, zero rerun warnings, zero overfull boxes of any width. Initial layout problems remain recorded separately and do not describe the released PDF.

The PDF has 19 formal assertions, 16 proof environments, 57 numbered displays and three main theorems. All three full main statements are in Section 1. The source abstract has 184 whitespace-delimited tokens. The author field is empty; both supplied repository addresses and CC0 are preserved. Twelve bibliography keys appear in 25 citation commands; exact printed locators are in the final citation audit.

Actual visual review covers every page. Root viewed candidate pages 1–12 and referee pages 13–24. After the last two edits, all 21 unchanged pages had byte-identical renders; root actually viewed final changed pages 6, 23 and 24, and referee reviewed its assigned changes. The final render manifest and the two visual reports preserve page-specific evidence. No clean compiler log is substituted for visual review.

The six programs in `code/E_SO_SELMER/` have exact commands and outputs in their README and clean_reruns.json. They were independently rerun in otherwise empty directories under Python 3.12.16; three use SymPy 1.14.0. No local Lean formalization was executed. Finite tests, complete mathematical proofs, exact external theorem inputs and the statement-led same-model reconstruction retain their distinct scopes in the check records.
