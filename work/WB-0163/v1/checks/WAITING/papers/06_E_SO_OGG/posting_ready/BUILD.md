# Build and verification

Source: `AUDIT_WAITING_PAPERS_20261206_E_SO_OGG.tex`, 100,770 bytes, SHA-256 `4b470e73d965bba9ec65e81ebdfc6b4c4965f1ef4e323c11da2460c0a50d25ea`.

PDF: `AUDIT_WAITING_PAPERS_20261206_E_SO_OGG.pdf`, 588,200 bytes, 26 pages, SHA-256 `b4aa814e2e48676dcbef0b1c32b6e0c2294c6a51ecce05f3da2a806b84e3e358`.

The self-contained source uses pdfLaTeX with an inline bibliography. From the directory holding the TeX file, run this command three times:

```sh
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_WAITING_PAPERS_20261206_E_SO_OGG.tex
```

The audited engine was pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian). The exact command, private TeX cache overrides and three exit-zero passes are recorded in `records/p06_final_build.json`; full outputs are the corresponding pass1–pass3 logs. A standard TeX installation does not require the machine-specific cache paths. The final pass has zero undefined references or citations, zero rerun warnings, and zero overfull boxes.

The final text contains 21 formal statements and all 19 intake proof environments. The duplicate finite-difference theorem became the complete proof of Theorem 1.4; no distinct result was dropped. Four complete main theorems appear in Section 1, with every input to the finite CM formula defined there; the general fundamental-cycle theorem remains Theorem 6.1. Complete secondary classifications and proofs remain in appendices. There are 92 display blocks, 35 labels, 44 references, 32 bibliography keys and 46 citation commands, with no duplicate or unresolved labels and no missing or unused bibliography key. The abstract has 186 whitespace-delimited tokens. Authors are blank; original public-record URLs and CC0 remain.

Every final page appearance has actual visual coverage. Root viewed candidate pages 1–13, whose final renders are byte-identical. The nonediting referee viewed candidate pages 14–26 and independently rendered the final pages at 150 dpi: only page 23 changed, and that final page was actually viewed again. No clipping, overlap, missing glyph or unreadable formula/table remains. `records/p06_final_visual_acceptance.json` identifies both complete page-specific receipts.

All six detailed statement-packet targets have a complete frozen statement-led same-model reconstruction and a full authorized post-freeze comparison, accepted by root. The packet includes two formulations of the same finite-difference result. The general fundamental-cycle theorem has a general independent proof; the unrestricted auxiliary conductor and Hecke arguments were closed separately after freeze from the supplied manuscript and precisely scoped public-source imports. The nonediting whole-paper referee checked the complete intake, all later deltas, source scopes and final text without opening the independent reconstruction. These are AI checks, not human peer review or formal certification.

The complete executable material is in `code/E_SO_OGG/`: `cm/` (all15covers,42classpolynomials,1800eliminations,505differences), `arithmetic/` (conics, winding, analytic orders, local decisions, torsion and point certificates), `fresh/` (the independent nine-program certificate package), `fresh_exploratory/` (four separately rerun GP scripts), `fresh_comparison/` (two separately run comparison programs), and `referee/` (source-model translations, stabilizers, normalization controls and the level31 sign control). Their README files and receipts give exact commands, inputs, software versions, outputs and scope. Mathematical packages were rerun in otherwise empty directories using delivered files only. The arithmetic final clean run exited zero in506.71seconds and reproduced all27non-log outputs. SIGKILL and host-disconnection attempts remain recorded as failures. Exploratory rank bounds and limited saturation are not used in place of exact rank and finite halving proofs.

The computations establish the stated finite classifications. They do not compute orders of the finite Tate–Shafarevich groups or prove algebraic ranks for analytic-order-two factors. Full proof and source-reading boundaries, all75pre-freeze and20post-freeze exposure events, original immutable hashes, and the final exact-source referee approval remain in `records/`.
