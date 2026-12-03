# Build check — hexagon:2612.00153 revision

**Result:** successful pdfLaTeX build on 2 December 2026. `paper.pdf` has **46 pages**, **678,587 bytes**, SHA-256 `27adc1391b285cb57c5a25970cb6e4b7018d3599cf8eea7fc86e58871ae64c21`.

The compiled source SHA-256 is `f0621114fe693bc2a34cd39a985663f0c055517022a1938468f94a9e35b8fe0a`.

## Command and environment

From the paper directory, the build used three ordinary pdfLaTeX passes to settle cross-references:

```bash
TEXMFDBS=texmf pdflatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=/workspace/scratch/b95f6911e195/tmp/q_revision_build paper.tex
```

The initial build without the environment override failed at font initialization with `ec-lmr10.tfm` not found. The number-field instance diagnosed an incorrect TeX font-database search path: the Latin Modern font files were already installed. No manuscript font setup was changed and no new font dependency was downloaded for this fix.

## Final build observations

- All three repaired passes returned exit code 0.
- No undefined reference or citation remained.
- No cross-reference rerun warning remained.
- No overfull box was reported.
- Two underfull horizontal boxes, badness 4303 and 1515, were reported in the existing Lean FRO/Mathlib bibliography entry at source lines 3476–3479. These are spacing warnings.

The final auxiliary file confirms:

| Source label | Number | PDF page |
|---|---:|---:|
| `cor:main-adelic` | Corollary 1.2 | 4 |
| `thm:leakage` | Theorem 5.3 | 12 |
| `rem:moebius` | Remark 5.5 | 14 |
| `prop:theta-control` | Proposition 5.6 | 14 |
| `prop:gram-control` | Proposition 5.7 | 14 |
| `cor:gram-subpolynomial` | Corollary 5.8 | 16 |

## Records and limits

The reproducible build script and machine-readable record are `agent_gram/build_q.py` and `agent_gram/q_build_summary.json` in the enclosing revision package. The original failed log and all three successful-pass logs are retained there. Source integration checks and their script are `agent_gram/q_integration_checks.json` and `agent_gram/check_q_integration.py`.

All 46 pages were subsequently rendered and visually inspected through contact sheets; pages 1 and 14–17 were also checked separately at 150 dpi. No clipping, overlap, missing glyph, broken table or misplaced equation was found. The two underfull bibliography warnings remain legible. The detailed visual record and reproducible rendering script are `agent_gram/q_page_review.md` and `agent_gram/render_q_review.py`.

This record reports the actual build, source and visual checks. It is not a formal mathematical certificate and does not claim that the inherited numerical illustrations were rerun. The integrating root instance performs the separate final diff and sampled PDF review.
