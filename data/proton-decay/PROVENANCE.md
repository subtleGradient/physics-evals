# data/proton-decay

Numbers typed from K. Abe et al. (Super-Kamiokande Collaboration), arXiv:1610.03597v2, which is on this machine as
`~/Uploads/01c_arxiv-outsider-toes/gut-proton-decay/test__1610.03597.pdf` (12 pages; the abstract is on page 2 of
the PDF because the author list fills page 1).

- Typed by Claude (context th-qg) on 2026-12-15 from the text layer of the PDF (`pdftotext -layout`); the PDF is
  born-digital, so no OCR is involved.
- `python3 data/proton-decay/check_typed_numbers.py` finds each printed string on its stated page.
- Two of the typed values are words in the paper ("No candidates", "Two candidates"); the entries say so.
- The per-period efficiencies and backgrounds of the paper's Table I are not typed: the eval uses only the
  published limits.
- Used by `evals/particle/proton-lifetime`.
